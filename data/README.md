# Data

> **DELETE THIS BOX:** For **Data Analytics** projects (and any SWE project that uses a data file). SWE projects with no data can delete the whole `data/` folder.
>
> - Put the original, untouched files in `raw/`. Never edit them by hand.
> - Put cleaned or transformed files in `processed/`, created by your code so anyone can recreate them.
> - Don't commit private or personal data. If the real data is private, commit a small fake sample and say so below.
> - Large files (over ~50 MB) don't belong in Git. Link to where to download them instead.
> - Delete `raw/sample_data.csv` (the example) once you add your own data.

## Source

**Where it came from:** [e.g., City open data portal, link; or "a survey of 20 fellows"; or "fake sample data generated for this repo"]
**Date pulled:** [YYYY-MM-DD]
**Size:** [rows × columns]

## Data dictionary

| Column | Type | Meaning | Example |
|---|---|---|---|
| [id] | [integer] | [Unique ID for each row] | [1] |
| [cohort] | [text] | [The fellow's cohort] | [F25] |
| [amount] | [money as text] | [Amount in dollars; can be blank] | ["$1,250.50"] |

## Cleaning steps

1. [e.g., Removed 3 duplicate rows by `id`]
2. [e.g., Converted `amount` from text to a number; blanks became 0]
3. [Each step should match code in `analysis/` or `src/` and a check in `tests/`]
