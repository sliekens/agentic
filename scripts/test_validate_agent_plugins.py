#!/usr/bin/env python3
"""Regression tests for opaque Markdown table-header detection."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parent / "validate-agent-plugins.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
SPEC = importlib.util.spec_from_file_location("validate_agent_plugins", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class OpaqueTableHeaderTests(unittest.TestCase):
    def test_hash_data_row_is_not_a_header(self) -> None:
        text = (FIXTURES / "table-header-data-row.md").read_text(encoding="utf-8")
        findings = validator.opaque_skill_id_findings(text)
        header_findings = [item for item in findings if item[1] == "opaque ID or # table header"]
        self.assertEqual(header_findings, [])

    def test_pipeless_id_header_is_rejected(self) -> None:
        text = (FIXTURES / "table-header-pipeless-id.md").read_text(encoding="utf-8")
        findings = validator.opaque_skill_id_findings(text)
        header_findings = [item for item in findings if item[1] == "opaque ID or # table header"]
        self.assertEqual(header_findings, [(5, "opaque ID or # table header", "ID")])

    def test_outer_piped_hash_header_is_rejected(self) -> None:
        text = "| # | Case |\n| --- | --- |\n| Age below minimum | reject |\n"
        findings = validator.opaque_skill_id_findings(text)
        header_findings = [item for item in findings if item[1] == "opaque ID or # table header"]
        self.assertEqual(header_findings, [(1, "opaque ID or # table header", "#")])


if __name__ == "__main__":
    unittest.main()
