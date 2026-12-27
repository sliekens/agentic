# STE Writing for Documentation

ASD-STE100 Simplified Technical English (Issue 9) applied to repository documentation. This reference governs words, verbs, sentences, nouns, punctuation, and document structure for docs only.

## Scope

| Text | Mode |
| --- | --- |
| Reference docs, feature docs, domain docs, ADRs, READMEs, release notes, tool descriptions | STE-flavored (default) |
| Runbooks, procedures, safety text, error messages | Strict |
| Code, identifiers, command syntax, log output | Out of scope |
| Chat replies, commit messages, PR descriptions, blog posts, marketing copy | Out of scope |

## Word rules

Numbers in parentheses refer to ASD-STE100 Issue 9 rules.

### Words

- Use one name for one thing (1.11, 9.4). Do not rotate check, verify, validate, and confirm for the same action. Pick one word and reuse it. Certified STE uses "make sure" or "examine".
- Use the short common word: start (not begin, commence, or initiate), use (not utilize or leverage), help (not facilitate), make sure (not ensure or verify), do (not perform or conduct), give or supply (not provide), before (not prior to), after (not subsequent to), about (not regarding or concerning), get (not obtain or acquire), show (not demonstrate), also (not additionally, furthermore, or moreover).
- Give each word one meaning (1.3). "fall" means to move down, not to decrease.
- Do not use marketing adjectives: seamless, robust, powerful, cutting-edge, effortless, world-class, next-generation, revolutionary.
- Use American spelling (1.14).

### Verbs

- Use active voice. Write "the parser reads the file", not "the file is read by the parser". Use active voice in all procedures. In descriptive text, use passive voice only when the actor is unknown or irrelevant (3.6).
- A past participle used as an adjective is not passive and is valid (3.3): "the valve is closed", "the field is required".
- Use only simple tenses (3.2): infinitive, imperative, simple present, simple past, simple future. Avoid present perfect: write "we received the report", not "we have received the report".
- Avoid stacked auxiliaries (3.4). Do not write "it is important to note that this may help to improve". Write "this improves X".
- Use a verb for an action (3.7): write "analyze the log", not "perform an analysis of the log".
- Avoid "-ing" main verbs where a simple tense works (3.5).
- Avoid phrasal verbs (9.3): spin up, dive into, kick off, roll out.

### Sentences

- Put one instruction in each sentence, unless two actions happen at the same time (5.2). Keep procedural instructions at 20 words or fewer (5.1) and descriptive sentences at 25 words or fewer (6.3).
- When a condition comes before its command, divide them with a comma (5.4): "If the test fails, read the log."
- Do not drop words to compress (4.2): write "Remove the bolts from the panel", not "Remove bolts from panel". Do not use contractions.
- Use an article (a, an, the) or demonstrative adjective (this, these) before a noun when applicable (4.5). Omit articles on general statements or abstract concepts ("Solvents can cause damage to paint"). In a series of items, one article before the first noun is enough.
- Connect related sentences with plain connectors such as then, but, thus, or as a result (4.4).

### Nouns

- Keep multi-word nouns at three words or fewer (2.1). Unpack "the agent task queue priority handler" into "the handler that sets task-queue priority", or hyphenate.
- Define an abbreviation at first use, then use the abbreviation.

### Punctuation

- Do not use semicolons (8.1). Write two sentences.

### Structure

- Keep one topic per paragraph (6.5), with six sentences or fewer (6.6).
- Use a numbered vertical list for steps, one action per item, in imperative form. Put a condition before its command.
- Keep list labels in short form ("Frontend receives session JWT"). Do not expand a label into a sentence only to add an article.
- For safety text in strict mode: WARNING means risk of injury, CAUTION means risk of damage, NOTE means information only and never an instruction (7.1, 5.5). Start with the command or condition, then state the risk (7.2, 7.3). Place it directly before the step it protects.

## Word modes

- **Strict** (runbooks, procedures, safety text, error messages): apply every rule and both length caps, plus the strict word set: but (not however), because (not since, for causes), can (not may), must (not should or shall), use or with (not using), obey (not follow, for instructions), push (not press, for physical controls). Consult [ste_recurring_errors.md](ste_recurring_errors.md) for the 39 most frequent writer errors.
- **STE-flavored** (default for general docs): apply sentence length, paragraph cap, simple tenses, active voice, noun-cluster limits, and no-phrasal-verb rules. Relax the 875-word dictionary lockdown and strict word set so documentation reads naturally.

## Three ways to apply

- **Write** — produce new documentation text in STE.
- **Rewrite** — convert existing documentation text to STE while keeping every fact.
- **Review** — do not edit files. Output a table (`Rule | Original | Simplified`), one row per violation, followed by one line stating anything left unchanged and why.

## Guards

- Never drop a fact, number, condition, or scope qualifier to satisfy a length cap. Keep the longer sentence and note it if needed.
- Preserve code identifiers, part numbers, units, error strings, and safety wording exactly.
- Change the smallest span that fixes a violation. Do not restyle compliant text.
- If the input already complies, leave it unchanged and state that fact.

## Manual verification checklist

Check edited documentation prose with two passes before finishing:

1. Split any instruction over 20 words or descriptive sentence over 25 words.
2. Replace every semicolon with a period.
3. Expand every contraction.
4. Replace present perfect ("has received") and modal stacks with simple tenses.
5. Convert passive voice with a known actor to active voice.
6. Replace "-ing" main verbs, nominalizations ("perform an analysis"), and phrasal verbs ("spin up") with plain verbs.
7. Unpack multi-word nouns of four or more words.
8. Restore dropped articles in full sentences while keeping short list labels terse.
9. Reuse one consistent term for the same concept or action.

## Attribution and trademark notice

Adapted from upstream `asd-ste100` (MIT license); see [ste_upstream.md](ste_upstream.md) and [ste_license](ste_license).

ASD-STE100 is a registered EU trademark (No. 017966390) of ASD. This reference is unofficial and not affiliated with ASD. The full standard is free at https://asd-ste100.org (do not paste it in full; it is copyrighted).
