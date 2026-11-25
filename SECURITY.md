# Security policy

## Supported versions

| Version | Supported |
|---|---|
| `main` branch | Yes |

There is no published release yet. Until `v1.0.0` exists, only the `main` branch receives security fixes.

## Scope

Report a problem if it affects one of these parts:

| Part | Example of a problem |
|---|---|
| The skill (`skills/archifact/`) | A card or instruction that makes the skill run commands or read files that the user did not ask for |
| The Python tools (`tools/`) | A tool that runs code from the files it validates |
| The GitHub workflows (`.github/workflows/`) | A workflow that exposes secrets or runs code from a pull request without review |

## How to report a vulnerability

Use GitHub private vulnerability reporting. Only the maintainer sees the report.

1. Open the [Security tab](https://github.com/RaulSantamaria1994/Archifact/security) of the repository.
2. Click **Report a vulnerability**.
3. Fill in the form with:
   - the affected file or part;
   - the steps to reproduce the problem;
   - the impact you expect.

**Do not open a public issue** for a security problem.

## Response time

| Step | Time |
|---|---|
| First answer to your report | 7 days at most |

After the first answer, the maintainer tells you whether the report is accepted.
Accepted problems are fixed in a pull request and published as a GitHub security advisory.
