# AI Workflow

> **DELETE THIS BOX:** Show how you actually worked with AI on this project, step by step, including where **you** made the decision and where you checked the AI's work. Interviewers ask "Walk me through how you used AI to build this." This page is that answer.
>
> 1. Show your workflow in **one** of the three formats under "My workflow" below (an image, a diagram written in Markdown, or a numbered list). Keep the one you choose and delete the other two.
> 2. Fill in the steps table with what you really did, not an ideal process.
> 3. Keep 2–4 real prompts in the prompt examples section. Short is fine.

## My workflow

> **DELETE THIS BOX: Pick one format, delete the other two**
>
> - **Option A, an image:** draw it in any tool (Excalidraw, draw.io, Figma, FigJam, even a photo of paper), export PNG or SVG into [`images/`](images/), and change the link below to `![AI workflow diagram](images/[your-file].png)`. The diagram shown now is an **example**: delete `images/workflow-example.svg` once yours is in.
> - **Option B, a diagram in Markdown:** edit the Mermaid code block. GitHub draws it as a flowchart automatically. Preview it in the GitHub editor or at mermaid.live.
> - **Option C, a numbered list:** write your steps in the order they actually happened.

**Option A: image**

![AI workflow diagram](images/workflow-example.svg)

**Option B: diagram in Markdown (Mermaid)**

```mermaid
flowchart LR
    A[Define: talk to users, write the problem] --> B[Plan: short spec, ask AI for a plan]
    B --> C[Prompt: one small step with the right files]
    C --> D[Review: read every line, can I explain it?]
    D --> E[Test: run tests, compare to known answers]
    E -->|Wrong or failing| C
    E -->|Passes| F[Commit and note it in validation.md]
```

**Option C: numbered list**

1. [Define: e.g., talked to 4 fellows from two cohorts; wrote the problem in one sentence]
2. [Plan: e.g., wrote a one-page spec; asked Claude for a build plan and cut two extra features]
3. [Prompt: e.g., asked for one function at a time, giving only the files it needed]
4. [Review: e.g., read every line; rewrote the part I couldn't explain]
5. [Test: e.g., ran pytest; compared totals to the raw file by hand]
6. [Revise and commit: e.g., fixed the double-count bug, added a test, committed]

## Steps

| Step | What I did | What the AI did | How I checked it |
|---|---|---|---|
| 1. Define the problem | [e.g., Talked to users; wrote the problem in one sentence] | [e.g., Nothing yet] | — |
| 2. Plan | [e.g., Wrote a short spec with the goal, inputs, outputs and limits] | [e.g., Proposed a file structure and build order] | [e.g., Cut two features it added that I didn't ask for] |
| 3. Build in small steps | [e.g., Asked for one function at a time, with the spec and the relevant files as context] | [e.g., Wrote the first draft of each function] | [e.g., Read every line before running it] |
| 4. Test | [e.g., Decided what needed a test] | [e.g., Drafted tests] | [e.g., Ran them, broke the code on purpose to make sure each test fails when it should] |
| 5. Review and revise | [e.g., Fixed the duplicate-count bug] | [e.g., Suggested a fix I didn't use] | [e.g., Compared output to the raw data by hand] |
| [Add or remove steps] | | | |

## Context I gave the AI

> **DELETE THIS BOX:** What did you give the AI so it could do good work? Examples: a spec or README, the specific files it should change, sample data, an error message, rules like "don't add new libraries" or "one function at a time."

- [e.g., A one-page spec: the goal, the user, inputs, outputs, what's out of scope]
- [e.g., Only the two files it needed, not the whole repo]
- [e.g., A rule: "Ask before adding any new library"]

## Prompt examples

> **DELETE THIS BOX:** Paste 2–4 real prompts, shortened if needed, with one line on what happened. Pick at least one where the AI got it wrong. Never paste API keys or private data.

**Prompt 1:** "[e.g., Here's my spec and `src/matcher.py`. Write a function that matches a question to fellows who finished that module. Don't change other files.]"
**What happened:** [e.g., Worked, but it matched people to themselves. I added a check and a test.]

**Prompt 2:** "[...]"
**What happened:** [...]

## Where a person stayed in charge

> **DELETE THIS BOX:** Which decisions did you keep for yourself, and why? For example: what problem to solve, what to cut, anything touching private data, or approving any action the tool takes.

- [e.g., I chose the problem from user conversations, not from AI suggestions]
- [e.g., I reviewed every database change before running it]
