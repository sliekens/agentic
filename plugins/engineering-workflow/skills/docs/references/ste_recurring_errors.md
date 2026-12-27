# The 39 recurring errors

ASD-STE100 Issue 9 closes its dictionary introduction with the errors that writers make most often and the approved replacement for each. This file stores that list as a quick reference. The full standard is free at https://asd-ste100.org.

Approved replacements appear in UPPERCASE, matching the dictionary. Some replacements change the part of speech (for example, check as a verb becomes CHECK the noun: "do a check") and need a rewritten sentence rather than a word-for-word swap.

| Do not write | Write |
| --- | --- |
| acceptable (adj) | PERMITTED |
| alternate (adj) | ALTERNATIVE |
| any (adj) | none, or a different sentence construction |
| avoid (v) | PREVENT |
| both (adj) | THE TWO |
| check (v) | CHECK (n) — "do a check" |
| cover (v) | COVER (n) |
| complete (adj) | COMPLETED |
| damage (v) | DAMAGE (n) |
| ensure (v) | MAKE SURE |
| fit (v) | INSTALL |
| follow (v) | OBEY |
| further (adj) | MORE |
| further (adv) | MORE |
| have to (v) | an action verb in the imperative form |
| however (adv) | BUT |
| insert (v) | PUT |
| main (adj) | PRIMARY |
| may (v) | CAN |
| need (v) | NECESSARY (adj) |
| now (adv) | AT THIS TIME |
| old (adj) | REMAINING, USED, EXPIRED |
| over (prep) | ABOVE, ON, ALONG |
| people (n) | PERSON, PERSONNEL |
| perform (v) | DO |
| portion (n) | PART |
| press (v) | PUSH |
| reach (v) | GET |
| repeat (v) | DO ... AGAIN |
| required (v) | NECESSARY (adj) |
| rotate (v) | TURN |
| secure (v) | ATTACH, SAFETY |
| shall (v) | MUST |
| should (v) | MUST |
| since (conj) | BECAUSE |
| test (v) | TEST (n) |
| therefore (adv) | THUS, AS A RESULT |
| under (prep) | BELOW, IN, LESS THAN |
| using (v) | USE, WITH |

## Common entries in software documentation

Ten entries appear frequently in engineering documentation and are worth applying even in STE-flavored mode:

- **ensure -> make sure** — the most frequent replacement in READMEs and reference docs.
- **however -> but** and **therefore -> thus / as a result** — shorter connectors with the same logic.
- **since -> because** — "since" is ambiguous between time and cause ("since the server restarted").
- **may -> can** and **should / shall -> must** — keep permission ("can") and obligation ("must") distinct.
- **perform -> do** — removes nominalization ("analyze the log", not "perform an analysis").
- **using -> use / with** — keeps the actor visible ("Run the check with the CLI").
- **check / test as verbs** — in strict STE, use them as nouns ("do a check"). In STE-flavored software docs, "check" as a verb is acceptable if you keep one consistent verb instead of rotating synonyms.
