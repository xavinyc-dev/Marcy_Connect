# AI Validation

> **DELETE THIS BOX:** How you proved the AI's work was right. Interviewers ask "What did the AI get wrong, and how did you catch it?" and "How do you know it works?" This page answers both.
>
> There are two kinds of checks. You need **both**:
> - **Deterministic tests:** code that runs the same way every time and gives a clear pass or fail (a `pytest` test, a data check). Anyone can rerun them with `pytest`. Use these for anything that could break again: functions, calculations, data cleaning, edge cases.
> - **Inspection:** checks you did by reading or comparing by hand (reading every line of a function, comparing output to the raw file, trying the app as a user). Use these when a test is hard to write, and say exactly what you compared.
>
> **AI can help write your tests, but you must understand each one.** For every test, you should be able to say what it checks, why that matters, and what would make it fail. A good habit: break the code on purpose and confirm the test fails.
>
> **Ideas by track**
> - **SWE:** normal input, empty input, bad input, duplicates, very large input, an API that's down, a missing file.
> - **DA:** row counts before and after cleaning, no unexpected missing values, values in a valid range, no duplicate IDs, totals that match the source, one calculation checked by hand, a chart that matches the table behind it.

## What the AI got wrong

> **DELETE THIS BOX:** List real mistakes, even small ones. This is one of the strongest things you can show an interviewer.

| What the AI produced | What was wrong or risky | How I caught it | What I changed |
|---|---|---|---|
| [e.g., A function to count errors by type] | [e.g., Counted the same error twice when timestamps differed] | [e.g., Compared to the raw log for one day by hand] | [e.g., Grouped by error ID; added `test_no_double_count`] |
| [...] | [...] | [...] | [...] |

## Deterministic tests

> **DELETE THIS BOX:** One row per important test. "In my words" is required, even if AI drafted the test.

| Test (file::name) | Who wrote it | In my words: what it checks and why | Did it ever fail? |
|---|---|---|---|
| [e.g., `tests/test_app.py::test_empty_input`] | [Me / AI draft, I edited / AI] | [e.g., A blank form returns an error message instead of crashing, because users will submit blanks] | [e.g., Yes, before I added the check] |
| [e.g., `tests/test_data.py::test_no_duplicate_ids`] | [...] | [e.g., Each fellow appears once after cleaning, so totals don't double-count people] | [...] |

**How to run them:** `pytest` from the repo root.

## Inspection checks

| What I inspected | What I compared it to | What I found |
|---|---|---|
| [e.g., Every function the AI wrote] | [My spec] | [e.g., It added a feature I didn't ask for; I removed it] |
| [e.g., Summary totals] | [The raw CSV, filtered by hand in a spreadsheet] | [e.g., Matched for 3 sample days] |

## What I haven't verified yet

[Be honest. e.g., "I haven't tested with more than 100 rows, so I don't know how it performs at full size. I'd test that next."]
