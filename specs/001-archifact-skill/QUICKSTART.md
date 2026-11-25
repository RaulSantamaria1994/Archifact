# Quickstart: test the Archifact skill

How to set up the environment and check that the skill works.
> These steps work once the tasks named in each section are done.

## Contents
1. [Requirements](#1-requirements)
2. [Set up the environment](#2-set-up-the-environment-after-t008)
3. [Validate the repository](#3-validate-the-repository-after-t014)
4. [Test the skill by hand](#4-test-the-skill-by-hand-after-t035)
5. [Run the evals](#5-run-the-evals-after-t029)
6. [Check the freshness of the cards](#6-check-the-freshness-of-the-cards-after-t048)

## 1. Requirements

| Tool | Version |
|---|---|
| Git | any recent version |
| Python | 3.12 or later |
| Claude Code | the latest version |

## 2. Set up the environment (after T008)

Clone the repository and enter it:

```bash
git clone https://github.com/RaulSantamaria1994/Archifact.git
```

```bash
cd Archifact
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r tools/requirements.txt
```

Exclude the generated files from git. The repository has no `.gitignore`, so the list is kept only in your local copy (`.git/info/exclude`):

```bash
printf '%s\n' 'skills/archifact-workspace/' '__pycache__/' '.venv/' '*.skill' '.ruff_cache/' '.pytest_cache/' >> .git/info/exclude
```

## 3. Validate the repository (after T014)

```bash
python tools/validate_references.py
```

```bash
ruff check .
```

```bash
ruff format --check .
```

```bash
pytest
```

**Expected result:** the 4 commands finish without errors.

## 4. Test the skill by hand (after T035)

Link the skill into your personal Claude Code skills folder:

```bash
mkdir -p ~/.claude/skills
```

```bash
ln -s "$PWD/skills/archifact" ~/.claude/skills/archifact
```

Open Claude Code and try these 3 scenarios:

| # | Type | Expected result |
|---|---|---|
| 1 | "I'm building an online shop for my family's hardware store. We are two developers, we know Django and some React. About 300 products. We want to launch in 3 months. How should I structure it?" | A report with the 14 mandatory sections that recommends a monolith with Django and React |
| 2 | "I want to build an app" | 5 questions or fewer, no report |
| 3 | "My company requires Angular and Spring Boot for an employee portal" | A report that uses Angular and Spring Boot, labeled `[IMPOSED]` |

## 5. Run the evals (after T029)

**Option A: with the `skill-creator` skill** (the one that `TASKS.md` uses). Ask Claude Code:

```text
Use skill-creator to run the evals of skills/archifact with and without the skill.
```

**Option B: with the Claude Code command line.** From `skills/archifact`:

```bash
claude plugin eval . --allow-tools Write,Edit,Bash
```

The results are saved in `skills/archifact-workspace/` (option A) or in `evals/results/` (option B).
Both options make real model runs and have a cost.

## 6. Check the freshness of the cards (after T048)

```bash
python tools/check_freshness.py
```

**Expected result:** the list of outdated cards, or no output if all of them are up to date.
