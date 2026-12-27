#!/usr/bin/env python3
"""Validate this repository's Agent Plugins v1 packages and compatibility files."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None


ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
MAX_SKILL_DESCRIPTION_LENGTH = 1024
ALLOWED_FIELDS = {
    "$schema",
    "name",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "extensions",
}
NAME_PATTERN = re.compile(r"^[a-z0-9](?:[a-z0-9.-]{0,62}[a-z0-9])?$")
SEQUENTIAL_FEATURE_ID = re.compile(r"(?<!\w)F-(?:\d{3,}|N{3,}|#{3,})(?!\w)")
OPAQUE_SKILL_ID_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"(?<![\w-])[CEI]\d+(?![\w-])"), "opaque letter-number identifier"),
    (re.compile(r"\bRule\s+(?:[Nn]|\d+)\b(?!\.\d)"), "opaque rule identifier"),
    (re.compile(r"\bScenario\s+\d+\b"), "opaque scenario identifier"),
    (re.compile(r"\bSc\.\d+\b"), "opaque scenario identifier"),
    (re.compile(r"\bItem\s+\d+\b"), "opaque item identifier"),
    (re.compile(r"\bDesign\s+[A-Z]\b"), "opaque design identifier"),
    (re.compile(r"\bRegion\s+[A-Z]\b"), "opaque region identifier"),
)
TABLE_DELIMITER_CELL = re.compile(r"^:?-+:?$")
OPAQUE_TABLE_HEADER_CELL = re.compile(r"^(?:ID|#)$", re.IGNORECASE)
SKIP_SCAN_DIRS = {".git", ".venv", "node_modules", "__pycache__", ".mypy_cache"}
BLOCK_SCALAR_PATTERN = re.compile(
    r"^(?P<style>[>|])(?:(?P<indent1>[1-9])(?P<chomp1>[-+]?)|(?P<chomp2>[-+]?)(?P<indent2>[1-9]?))(?:\s+#.*)?$"
)
TOP_LEVEL_KEY_PATTERN = re.compile(r"^([A-Za-z0-9_.-]+):(?:[ \t]+(.*)|[ \t]*)$")
DOUBLE_QUOTED_ESCAPES = {
    "0": "\0",
    "a": "\a",
    "b": "\b",
    "t": "\t",
    "\t": "\t",
    "n": "\n",
    "v": "\v",
    "f": "\f",
    "r": "\r",
    "e": "\x1b",
    " ": " ",
    '"': '"',
    "/": "/",
    "\\": "\\",
}


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError("must contain a JSON object")
    return value


def extract_frontmatter_block(text: str) -> str:
    lines = text.splitlines()
    if not lines or lines[0].rstrip(" \t") != "---":
        raise ValueError("missing opening '---' delimiter")
    for idx in range(1, len(lines)):
        if lines[idx].rstrip(" \t") == "---":
            return "\n".join(lines[1:idx]) + ("\n" if idx > 1 else "")
    raise ValueError("missing closing '---' delimiter")


def _fold_block_lines(lines: list[str]) -> str:
    out: list[str] = []
    idx = 0
    count = len(lines)
    while idx < count:
        line = lines[idx]
        if line == "":
            blank_count = 0
            while idx < count and lines[idx] == "":
                blank_count += 1
                idx += 1
            if out:
                out.append("\n" * blank_count)
            continue

        is_more_indented = line[0] in (" ", "\t")
        if out and not out[-1].endswith("\n"):
            if is_more_indented or out[-1].startswith((" ", "\t")):
                out.append("\n")
            else:
                out.append(" ")
        out.append(line)
        idx += 1
    return "".join(out)


def _parse_block_scalar(header: str, lines: list[str], start: int) -> tuple[str, int]:
    match = BLOCK_SCALAR_PATTERN.fullmatch(header.strip())
    assert match is not None
    style = match.group("style")
    chomp = match.group("chomp1") or match.group("chomp2") or ""
    explicit_indent_str = match.group("indent1") or match.group("indent2")
    explicit_indent = int(explicit_indent_str) if explicit_indent_str else None

    raw_lines: list[str] = []
    idx = start
    while idx < len(lines):
        line = lines[idx]
        if line.strip() == "":
            raw_lines.append("")
            idx += 1
            continue
        if line[0] not in (" ", "\t"):
            break
        raw_lines.append(line)
        idx += 1

    indent = explicit_indent
    if indent is None:
        for line in raw_lines:
            if line != "":
                indent = len(line) - len(line.lstrip(" "))
                break
    if indent is None:
        indent = 0

    stripped: list[str] = []
    for line in raw_lines:
        if line == "":
            stripped.append("")
        elif len(line) >= indent and line[:indent] == " " * indent:
            stripped.append(line[indent:])
        else:
            raise ValueError("inconsistent indentation in block scalar")

    trailing_blanks = 0
    while stripped and stripped[-1] == "":
        stripped.pop()
        trailing_blanks += 1

    if not stripped:
        if chomp == "+":
            return ("\n" * trailing_blanks, idx)
        return ("", idx)

    body = "\n".join(stripped) if style == "|" else _fold_block_lines(stripped)
    if chomp == "-":
        return (body, idx)
    if chomp == "+":
        return (body + "\n" * (1 + trailing_blanks), idx)
    return (body + "\n", idx)


def _unescape_double_quoted(raw: str) -> str:
    chars: list[str] = []
    idx = 0
    while idx < len(raw):
        ch = raw[idx]
        if ch != "\\":
            chars.append(ch)
            idx += 1
            continue
        idx += 1
        if idx >= len(raw):
            raise ValueError("unterminated escape sequence in double-quoted string")
        esc = raw[idx]
        if esc in DOUBLE_QUOTED_ESCAPES:
            chars.append(DOUBLE_QUOTED_ESCAPES[esc])
            idx += 1
        elif esc == "x" and idx + 2 < len(raw):
            chars.append(chr(int(raw[idx + 1 : idx + 3], 16)))
            idx += 3
        elif esc == "u" and idx + 4 < len(raw):
            chars.append(chr(int(raw[idx + 1 : idx + 5], 16)))
            idx += 5
        elif esc == "U" and idx + 8 < len(raw):
            chars.append(chr(int(raw[idx + 1 : idx + 9], 16)))
            idx += 9
        else:
            raise ValueError(f"unsupported escape sequence \\{esc} in double-quoted string")
    return "".join(chars)


def _parse_double_quoted(first: str, lines: list[str], start: int) -> tuple[str, int]:
    parts: list[str] = []
    current = first[1:]
    idx = start
    while True:
        pos = 0
        escaped = False
        while pos < len(current):
            ch = current[pos]
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                trailing = current[pos + 1 :].strip()
                if trailing and not trailing.startswith("#"):
                    raise ValueError("unexpected trailing characters after double-quoted string")
                parts.append(current[:pos])
                joined = " ".join(part.strip() for part in parts if part.strip() != "")
                if len(parts) == 1:
                    joined = parts[0]
                return (_unescape_double_quoted(joined), idx)
            pos += 1
        parts.append(current)
        if idx >= len(lines):
            raise ValueError("unterminated double-quoted string")
        current = lines[idx]
        idx += 1


def _parse_single_quoted(first: str, lines: list[str], start: int) -> tuple[str, int]:
    parts: list[str] = []
    current = first[1:]
    idx = start
    while True:
        pos = 0
        while pos < len(current):
            if current[pos] == "'":
                if pos + 1 < len(current) and current[pos + 1] == "'":
                    pos += 2
                    continue
                trailing = current[pos + 1 :].strip()
                if trailing and not trailing.startswith("#"):
                    raise ValueError("unexpected trailing characters after single-quoted string")
                parts.append(current[:pos])
                joined = " ".join(part.strip() for part in parts if part.strip() != "")
                if len(parts) == 1:
                    joined = parts[0]
                return (joined.replace("''", "'"), idx)
            pos += 1
        parts.append(current)
        if idx >= len(lines):
            raise ValueError("unterminated single-quoted string")
        current = lines[idx]
        idx += 1


def _parse_frontmatter_stdlib(block: str) -> dict[str, object]:
    lines = block.splitlines()
    data: dict[str, object] = {}
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        if not line.strip() or line.lstrip().startswith("#"):
            idx += 1
            continue
        match = TOP_LEVEL_KEY_PATTERN.fullmatch(line)
        if not match:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key = match.group(1)
        raw = (match.group(2) or "").strip()
        idx += 1

        if raw == "":
            nested: list[str] = []
            while idx < len(lines):
                nxt = lines[idx]
                if nxt.strip() == "":
                    idx += 1
                    continue
                if nxt[0] in (" ", "\t"):
                    nested.append(nxt)
                    idx += 1
                    continue
                break
            data[key] = nested if nested else None
        elif BLOCK_SCALAR_PATTERN.fullmatch(raw):
            value, idx = _parse_block_scalar(raw, lines, idx)
            data[key] = value
        elif raw.startswith('"'):
            value, idx = _parse_double_quoted(raw, lines, idx)
            data[key] = value
        elif raw.startswith("'"):
            value, idx = _parse_single_quoted(raw, lines, idx)
            data[key] = value
        else:
            scalar_lines = [raw]
            while idx < len(lines):
                nxt = lines[idx]
                if nxt.strip() == "":
                    lookahead = idx + 1
                    while lookahead < len(lines) and lines[lookahead].strip() == "":
                        lookahead += 1
                    if lookahead < len(lines) and lines[lookahead][0] in (" ", "\t"):
                        scalar_lines.append("")
                        idx += 1
                        continue
                    break
                if nxt[0] in (" ", "\t"):
                    scalar_lines.append(nxt.strip())
                    idx += 1
                    continue
                break
            for scalar_line in scalar_lines:
                cleaned = re.sub(r"[ \t]+#.*$", "", scalar_line)
                if re.search(r":(?:[ \t]|$)", cleaned):
                    raise ValueError(f"unquoted colon in plain scalar for {key!r}")
            cleaned_lines = [re.sub(r"[ \t]+#.*$", "", s) for s in scalar_lines]
            value = _fold_block_lines(cleaned_lines).strip()
            data[key] = value
    return data


def parse_frontmatter(text: str) -> dict[str, object]:
    block = extract_frontmatter_block(text)
    if yaml is not None:
        try:
            data = yaml.safe_load(block)
        except yaml.YAMLError as error:
            raise ValueError(f"invalid YAML: {error}") from error
        if not isinstance(data, dict):
            raise ValueError("frontmatter must be a YAML mapping")
        return data
    return _parse_frontmatter_stdlib(block)


def validate_skill(skill_root: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_root / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_root.relative_to(ROOT)}: missing regular SKILL.md"]

    rel_skill = skill_file.relative_to(ROOT)
    text = skill_file.read_text(encoding="utf-8")
    try:
        frontmatter = parse_frontmatter(text)
    except ValueError as error:
        return [f"{rel_skill}: invalid frontmatter: {error}"]

    skill_name = frontmatter.get("name")
    if not isinstance(skill_name, str) or skill_name != skill_root.name:
        errors.append(f"{rel_skill}: name {skill_name!r} does not match directory")

    description = frontmatter.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{rel_skill}: missing description")
    elif len(description) > MAX_SKILL_DESCRIPTION_LENGTH:
        errors.append(
            f"{rel_skill}: description exceeds {MAX_SKILL_DESCRIPTION_LENGTH} characters ({len(description)})"
        )
    return errors


def is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve(strict=True).relative_to(root.resolve(strict=True))
    except (OSError, ValueError):
        return False
    return True


def validate_plugin(plugin_root: Path) -> list[str]:
    errors: list[str] = []
    relative_root = plugin_root.relative_to(ROOT)
    manifest_path = plugin_root / "plugin.json"
    if not manifest_path.is_file():
        return [f"{relative_root}: missing regular root plugin.json"]

    try:
        manifest = load_json(manifest_path)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        return [f"{manifest_path.relative_to(ROOT)}: {error}"]

    unknown = set(manifest) - ALLOWED_FIELDS
    if unknown:
        errors.append(f"{relative_root}: unsupported manifest fields {sorted(unknown)}")
    if manifest.get("$schema") != SCHEMA:
        errors.append(f"{relative_root}: incorrect Agent Plugins schema")

    name = manifest.get("name")
    if not isinstance(name, str) or not NAME_PATTERN.fullmatch(name) or "--" in name or ".." in name:
        errors.append(f"{relative_root}: invalid plugin name {name!r}")
    elif name != plugin_root.name:
        errors.append(f"{relative_root}: manifest name does not match directory")

    for field in ("version", "description", "license"):
        if field in manifest and not isinstance(manifest[field], str):
            errors.append(f"{relative_root}: {field} must be a string")
    if not isinstance(manifest.get("description"), str) or not manifest["description"].strip():
        errors.append(f"{relative_root}: description is required by repository policy")
    if "keywords" in manifest and (
        not isinstance(manifest["keywords"], list)
        or not all(isinstance(value, str) for value in manifest["keywords"])
    ):
        errors.append(f"{relative_root}: keywords must be an array of strings")
    if "author" in manifest:
        author = manifest["author"]
        if not isinstance(author, dict) or set(author) - {"name", "email", "url"} or not all(
            isinstance(value, str) for value in author.values()
        ):
            errors.append(f"{relative_root}: author does not match the v1 schema")
    extensions = manifest.get("extensions", {})
    if not isinstance(extensions, dict) or not all(
        re.fullmatch(r"[a-z0-9]+(?:\.[a-z0-9-]+)+", key) and isinstance(value, dict)
        for key, value in extensions.items()
    ):
        errors.append(f"{relative_root}: invalid client extension map")

    skills_root = plugin_root / "skills"
    if not skills_root.is_dir():
        errors.append(f"{relative_root}: missing skills directory")
    else:
        for skill_root in sorted(path for path in skills_root.iterdir() if path.is_dir()):
            errors.extend(validate_skill(skill_root))

    for path in plugin_root.rglob("*"):
        if not is_within(path, plugin_root):
            errors.append(f"{path.relative_to(ROOT)}: resolves outside the plugin package")

    if (plugin_root / ".plugin" / "plugin.json").exists():
        errors.append(f"{relative_root}: obsolete .plugin/plugin.json remains")
    if not (plugin_root / ".claude-plugin" / "plugin.json").is_file():
        errors.append(f"{relative_root}: missing Claude Code adapter")
    if (plugin_root / ".codex-plugin").exists():
        errors.append(f"{relative_root}: obsolete Codex adapter remains")
    return errors


def gitignored_paths() -> set[str]:
    """Return untracked ignored paths relative to the repo, directories with a trailing slash."""
    completed = subprocess.run(
        [
            "git",
            "ls-files",
            "--others",
            "--ignored",
            "--exclude-standard",
            "--directory",
            "-z",
        ],
        cwd=ROOT,
        capture_output=True,
        check=False,
    )
    if completed.returncode == 0:
        ignored: set[str] = set()
        for raw in completed.stdout.split(b"\0"):
            if raw:
                ignored.add(raw.decode("utf-8", "surrogateescape"))
        return ignored
    # Git is unavailable. Keep literal .gitignore paths out of the scan.
    fallback: set[str] = set()
    gitignore = ROOT / ".gitignore"
    try:
        lines = gitignore.read_text(encoding="utf-8").splitlines()
    except OSError:
        return fallback
    for line in lines:
        pattern = line.strip()
        if not pattern or pattern.startswith("#") or pattern.startswith("!"):
            continue
        if any(char in pattern for char in "*?["):
            continue
        fallback.add(pattern.lstrip("/"))
    return fallback


def is_gitignored(relative: str, ignored: set[str]) -> bool:
    candidate = relative.strip("/")
    if not candidate or candidate == ".":
        return False
    if candidate in ignored or f"{candidate}/" in ignored:
        return True
    parent = candidate
    while "/" in parent:
        parent = parent.rsplit("/", 1)[0]
        if parent in ignored or f"{parent}/" in ignored:
            return True
    return False


def relative_posix(directory: Path, name: str) -> str:
    if directory == ROOT:
        return name
    return f"{directory.relative_to(ROOT).as_posix()}/{name}"


def iter_scannable_text_files() -> tuple[list[tuple[Path, str]], list[str]]:
    """Yield regular UTF-8 text files, skipping gitignored paths, symlinks, and binaries."""
    files: list[tuple[Path, str]] = []
    errors: list[str] = []
    ignored = gitignored_paths()
    for dirpath, dirnames, filenames in os.walk(ROOT, followlinks=False):
        directory = Path(dirpath)
        dirnames[:] = [
            name
            for name in dirnames
            if name not in SKIP_SCAN_DIRS
            and not (directory / name).is_symlink()
            and not is_gitignored(relative_posix(directory, name), ignored)
        ]
        for filename in filenames:
            path = directory / filename
            if is_gitignored(relative_posix(directory, filename), ignored):
                continue
            if path.is_symlink():
                continue
            try:
                if not path.is_file():
                    continue
                data = path.read_bytes()
            except OSError as error:
                errors.append(f"{path.relative_to(ROOT)}: {error}")
                continue
            if b"\0" in data:
                continue
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                continue
            files.append((path, text))
    return files, errors


def is_vendored_skill_path(path: Path) -> bool:
    """Vendored skills keep upstream wording, including numbered table headers."""
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        return False
    parts = relative.parts
    skill_root: Path | None = None
    if len(parts) >= 4 and parts[0] == "plugins" and parts[2] == "skills":
        skill_root = ROOT.joinpath(*parts[:4])
    elif len(parts) >= 3 and parts[0] == ".agents" and parts[1] == "skills":
        skill_root = ROOT.joinpath(*parts[:3])
    return bool(skill_root and (skill_root / "UPSTREAM.md").is_file())


def is_skill_template_path(path: Path) -> bool:
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        return False
    parts = relative.parts
    if len(parts) >= 4 and parts[0] == "plugins" and parts[2] == "skills":
        return True
    return len(parts) >= 3 and parts[0] == ".agents" and parts[1] == "skills"


def reject_sequential_feature_ids() -> list[str]:
    """Reject leftover sequential feature identifiers in regular text files.

    Skip gitignored paths, symlinks, and non-regular files. Product maps use
    descriptive reference paths. See
    plugins/engineering-workflow/skills/docs/references/product_map.md.
    """
    files, errors = iter_scannable_text_files()
    for path, text in files:
        for lineno, line in enumerate(text.splitlines(), 1):
            for match in SEQUENTIAL_FEATURE_ID.finditer(line):
                errors.append(
                    f"{path.relative_to(ROOT)}:{lineno}: sequential feature identifier "
                    f"{match.group(0)!r}. Use a descriptive reference path such as "
                    "features/search_notes.md"
                )
    return errors


def split_markdown_table_cells(line: str) -> list[str] | None:
    """Split a Markdown table row into cells, with or without outer pipes."""
    stripped = line.strip()
    if "|" not in stripped:
        return None
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def is_markdown_table_delimiter_row(line: str) -> bool:
    cells = split_markdown_table_cells(line)
    return bool(cells) and all(TABLE_DELIMITER_CELL.fullmatch(cell) for cell in cells)


def opaque_markdown_table_header_cells(header_line: str, next_line: str) -> list[str]:
    """Return opaque header cells when next_line is a Markdown table delimiter."""
    header_cells = split_markdown_table_cells(header_line)
    delimiter_cells = split_markdown_table_cells(next_line)
    if (
        not header_cells
        or not delimiter_cells
        or len(header_cells) != len(delimiter_cells)
        or not is_markdown_table_delimiter_row(next_line)
    ):
        return []
    return [cell for cell in header_cells if OPAQUE_TABLE_HEADER_CELL.fullmatch(cell)]


def opaque_skill_id_findings(text: str) -> list[tuple[int, str, str]]:
    """Return (lineno, label, match) findings for opaque IDs in skill text."""
    findings: list[tuple[int, str, str]] = []
    lines = text.splitlines()
    for index, line in enumerate(lines):
        lineno = index + 1
        for pattern, label in OPAQUE_SKILL_ID_PATTERNS:
            for match in pattern.finditer(line):
                findings.append((lineno, label, match.group(0)))
        next_line = lines[index + 1] if index + 1 < len(lines) else ""
        for cell in opaque_markdown_table_header_cells(line, next_line):
            findings.append((lineno, "opaque ID or # table header", cell))
    return findings


def reject_opaque_skill_ids() -> list[str]:
    """Reject opaque numbered or lettered IDs in authored skill templates and examples.

    Scan skill files only, and skip vendored skills that keep upstream tables.
    Table headers count only when the next line is a Markdown delimiter row,
    including headers written without outer pipes. Mermaid node tokens are
    allowed when they are not the letter-number IDs this check names. STE rule
    citations such as Rule 4.5 are not matched.
    """
    files, errors = iter_scannable_text_files()
    for path, text in files:
        if not is_skill_template_path(path) or is_vendored_skill_path(path):
            continue
        for lineno, label, match in opaque_skill_id_findings(text):
            errors.append(
                f"{path.relative_to(ROOT)}:{lineno}: {label} {match!r}. "
                "Name the row with a short semantic phrase instead of a numbered "
                "or lettered identifier"
            )
    return errors


def main() -> int:
    errors = []
    for script in ("sync-plugin-metadata.py", "sync-readme-structure.py"):
        sync = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / script), "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        if sync.returncode:
            errors.append(sync.stdout.strip() or sync.stderr.strip() or f"{script} --check failed")

    plugin_roots = sorted(
        path for path in PLUGINS.iterdir() if path.is_dir() and (path / "plugin.json").exists()
    )
    catalog_names = {
        entry["name"] for entry in load_json(ROOT / ".github" / "plugin" / "marketplace.json")["plugins"]
    }
    if catalog_names != {path.name for path in plugin_roots}:
        errors.append("GitHub marketplace entries do not match portable plugin packages")

    for plugin_root in plugin_roots:
        errors.extend(validate_plugin(plugin_root))

    repo_skills_root = ROOT / ".agents" / "skills"
    if repo_skills_root.is_dir():
        for skill_root in sorted(path for path in repo_skills_root.iterdir() if path.is_dir()):
            errors.extend(validate_skill(skill_root))

    errors.extend(reject_sequential_feature_ids())
    errors.extend(reject_opaque_skill_ids())

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    skill_count = sum(
        1 for plugin_root in plugin_roots for path in (plugin_root / "skills").iterdir() if path.is_dir()
    )
    print(
        f"Validated {len(plugin_roots)} Agent Plugins v1 packages and {skill_count} independently discoverable skills."
    )
    print(
        "Validated package containment, skill frontmatter and description lengths, Claude adapters, marketplace synchronization, descriptive feature references, and semantic skill identifiers."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
