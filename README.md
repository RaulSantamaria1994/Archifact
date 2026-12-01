# Archifact

Archifact is an [Agent Skills](https://agentskills.io) skill.
It recommends a software architecture and adapts it to the stack.
It covers React, Next.js, Angular, Vue, Django, FastAPI, Spring Boot and NestJS.
Describe the product.
The skill returns one architecture per layer, the folder tree, technologies and when to evolve.
It respects the technologies and architectures you impose.

The skill is ready to install.
The current release is [1.0.0](https://github.com/RaulSantamaria1994/Archifact/releases/tag/v1.0.0).

## Contents
- [Install](#install)
  - [Cursor](#cursor)
  - [Claude Code](#claude-code)
  - [claude.ai](#claudeai)
  - [GitHub Copilot](#github-copilot)
  - [Gemini CLI](#gemini-cli)
- [Try it](#try-it)
- [Example report](#example-report)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

## Install

Clone the repository first when the host needs a folder:

```bash
git clone https://github.com/RaulSantamaria1994/Archifact.git
cd Archifact
```

The skill folder is `skills/archifact/` (`SKILL.md`, `references/`, `assets/`).
Do not copy `evals/` or `skills/archifact-workspace/`.

### Cursor

Cursor loads Agent Skills from these folders ([docs](https://cursor.com/docs/skills)):

| Scope | Path |
|---|---|
| Project | `.agents/skills/` or `.cursor/skills/` |
| User | `~/.agents/skills/` or `~/.cursor/skills/` |

`~/.agents/skills/` is the folder both Cursor surfaces read.

```bash
mkdir -p ~/.agents/skills
cp -R skills/archifact ~/.agents/skills/archifact
```

Open **Customize → Skills** and confirm `archifact` is listed.
Ask for an architecture in Agent chat, or type `/archifact`.

### Claude Code

This repository is one Claude Code marketplace.
The plugin is one install path, not the only host.

From the shell (Claude Code v2.1.292 or later):

```bash
claude plugin install archifact --marketplace RaulSantamaria1994/Archifact
```

In a session (v2.1.275 or later):

```text
/plugin install archifact --marketplace RaulSantamaria1994/Archifact
```

Confirm with `claude plugin details archifact`.
The inventory must list skill `archifact`.
Run it as `/archifact:archifact`.

To load the skill folder without the plugin ([QUICKSTART](specs/001-archifact-skill/QUICKSTART.md)):

```bash
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/archifact" ~/.claude/skills/archifact
```

### claude.ai

Custom skills need a Pro, Max, Ultra, Team or Enterprise plan.
Turn on **Code execution and file creation** under **Settings → Capabilities**
([help](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)).

1. Download [`archifact.skill`](https://github.com/RaulSantamaria1994/Archifact/releases/download/v1.0.0/archifact.skill) from the [1.0.0 release](https://github.com/RaulSantamaria1994/Archifact/releases/tag/v1.0.0).
2. Open **Settings → Capabilities → Skills** (or **Customize → Skills**).
3. Upload `archifact.skill`.
4. Enable the skill.

To package from a clone instead, zip `skills/archifact` so the archive root is `archifact/SKILL.md`.

Skills uploaded to claude.ai do not sync to Claude Code or the API.

### GitHub Copilot

Copilot loads Agent Skills in cloud agent, code review, Copilot CLI, the Copilot app and VS Code agent mode
([docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)).

| Scope | Path |
|---|---|
| Project | `.github/skills/`, `.claude/skills/` or `.agents/skills/` |
| User | `~/.copilot/skills/` or `~/.agents/skills/` |

```bash
mkdir -p .github/skills
cp -R skills/archifact .github/skills/archifact
```

With GitHub CLI 2.90.0 or later:

```bash
gh skill preview RaulSantamaria1994/Archifact archifact
gh skill install RaulSantamaria1994/Archifact archifact
```

Default `--agent` is `github-copilot`.
Default `--scope` is `project`.

### Gemini CLI

Gemini CLI discovers skills in `~/.gemini/skills/`, `~/.agents/skills/`, `.gemini/skills/` and `.agents/skills/`
([docs](https://geminicli.com/docs/cli/tutorials/skills-getting-started/)).

Install from GitHub into the user profile:

```bash
gemini skills install https://github.com/RaulSantamaria1994/Archifact
```

Add `--scope workspace` for the current project only.

To develop against this clone:

```bash
gemini skills link ./skills/archifact
```

In a session, run `/skills reload`, then `/skills list`.
Approve the skill when Gemini asks to activate it.

## Try it

Ask:

```text
I need an internal dashboard for the 20 employees of our company. It manages
customers and orders: create, list, edit and delete, with no complex business
rules. I'm the only developer and I know Django. I need the first version in 6
weeks. What architecture should I use?
```

Expect a 14-section report.
A vague prompt such as "I want to build an app" must get questions, not a report.

## Example report

This is a real `with_skill` run of the `internal-crud-dashboard` eval (T056, 7/7 graders).

```markdown
## Recommendation

Deployment: layered monolith. Code: layered. Frontend: server-side rendering with Django templates (rendering strategies).
Stack: Django [SUGGESTED], because you already know it and one framework delivers the dashboard in six weeks.

## Project profile

| Driver | Value | Origin |
|---|---|---|
| D01 Product type | web | user |
| D02 Domain complexity | low (mostly create, read, update and delete) | user |
| D03 Team size | 1–3 | user |
| D04 Known stack | Django | user |
| D05 Scale | fewer than 100 | user |
| D06 Deadline | less than 3 months | user |
| D07 Expected lifetime | 1–5 years | assumed |
| D08 Infrastructure budget | less than €50 | assumed |
| D09 Consistency | yes (strong) | assumed |
| D10 Real time | no | assumed |
| D11 Offline | no | assumed |
| D12 Regulation | none | assumed |
| D13 Integrations | 0–2 | assumed |
| D14 Data volume | less than 10 GB | assumed |

## Assumptions

- D07 Expected lifetime: the dashboard stays in use 1–5 years.
- D08 Infrastructure budget: hosting stays under €50 per month.
- D09 Consistency: customer and order data must be consistent right after each save.
- D10 Real time: users do not need live updates without refreshing the page.
- D11 Offline: the dashboard is used only with internet access.
- D12 Regulation: no legal or audit regime beyond normal internal access control.
- D13 Integrations: no external systems in version one, or at most one later.
- D14 Data volume: under 10 GB in the first year with 20 internal users.

## Architecture per layer

- **Deployment, layered monolith (complexity 1):** D02 low CRUD, D06 six-week deadline, D03 solo developer.
- **Code, layered (complexity 1):** D02 low rules, D06 short deadline, D03 one person maintains all layers.
- **Frontend, rendering strategies — SSR with Django templates (complexity 2):** D01 web, D03 small team, D05 under 100 users.

## Scores

| Layer | 1st | 2nd | 3rd |
|---|---|---|---|
| Deployment | layered-monolith 44 | modular-monolith 41 | serverless 37 |
| Code | layered 42 | vertical-slice 40 | mvc-mvvm-family 40 |
| Frontend | rendering-strategies 38 | state-management 38 | feature-sliced-design 34 |

## Discarded alternatives

- **Modular monolith (deployment, score 41):** It tied layered monolith within 10%. It has higher complexity (2 vs 1) for little gain on simple CRUD.
- **Microservices (deployment):** Fit 0 for one developer and a six-week deadline. Operations cost exceeds your team size.
- **Hexagonal / clean / DDD (code):** Poor fit for low domain complexity. They add ports and adapters you do not need yet.
- **Django REST framework + SPA (frontend/code split):** Two surfaces to build and deploy. Slower than server-rendered forms for internal CRUD.
- **Feature-sliced design (frontend, score 34):** Better for large SPA teams. Django templates already organize pages by app.

## Folder structure

config/                      Project settings, root URLs, WSGI/ASGI
├── settings.py              One settings module for dev and prod
└── urls.py                  Includes each app's URLconf
apps/
├── accounts/                Login and staff-only access
│   ├── views.py             Login, logout (presentation)
│   ├── urls.py
│   └── templates/accounts/
├── customers/               Customer CRUD
│   ├── views.py             List, create, edit, delete (presentation)
│   ├── services.py          Use cases called from views (domain)
│   ├── models.py            Customer ORM models (data)
│   ├── forms.py             ModelForms for create and edit
│   ├── urls.py
│   └── templates/customers/
└── orders/                    Order CRUD linked to customers
    ├── views.py
    ├── services.py
    ├── models.py
    ├── forms.py
    ├── urls.py
    └── templates/orders/
manage.py
tests/                       tests/customers/, tests/orders/

## Technologies

| Need | Technology | Label | Alternative |
|---|---|---|---|
| Web framework | Django | [SUGGESTED] | FastAPI |
| UI | Django templates + ModelForms | [SUGGESTED] | Django REST framework + React |
| Database | PostgreSQL | [SUGGESTED] | SQLite (dev only) |
| Auth | django.contrib.auth (staff users) | [SUGGESTED] | django-allauth |
| ORM | Django ORM | [SUGGESTED] | Raw SQL |
| Migrations | Django migrations | [SUGGESTED] | Manual schema scripts |
| Tests | Django TestCase | [SUGGESTED] | pytest-django |
| Production server | Gunicorn + reverse proxy | [SUGGESTED] | uWSGI |

## Enforcing the architecture

Tool: **import-linter** with a `layers` contract inside each app: `views` and `forms` → `services` → `models`.
Example rule: `apps.orders.views` may not import `apps.orders.models` directly; it calls `services.py` only.

## Performance

- Paginate customer and order lists: 20 rows per page (Django `Paginator` or `paginate_by` on class-based views).
- Use `select_related` on order lists that show the customer foreign key.
- Add database indexes on fields used in `filter()` and `order_by()` (e.g. order date, customer name).
- Keep business rules in `services.py`, not in model `save()` hooks shared across apps.
- Run Gunicorn behind nginx or the host's reverse proxy; do not expose `runserver` in production.

## Evolution

| Measurable signal | Next architecture |
|---|---|
| A third bounded area (e.g. inventory) with its own rules and releases | Deployment: `modular-monolith` with one Django app per area and import-linter `independence` between apps |
| Domain tests need a database in more than half of cases | Code: `hexagonal` with repositories behind `services.py` |
| You split the UI into a separate React app with a public API | Frontend: add `feature-sliced-design`; backend: Django REST framework |
| More than 10,000 concurrent users (not expected with 20 staff) | Deployment: scale out WSGI workers; then consider `microservices` only if one module dominates load |

## Risks and warnings

- **Stack vs layered deployment:** The Django stack card often illustrates a modular layout. Here you start with a **layered monolith**: few apps, strict layers inside each app, no cross-app imports yet.
- **Six-week scope:** Ship customers and orders CRUD, staff login, and deployment first. Defer reporting, exports, and integrations unless they fit the deadline.
- **Strong consistency:** One PostgreSQL database and synchronous requests match D09; do not add async replicas in v1.

## Diagram

flowchart LR
  employee[Employee browser] --> proxy[Reverse proxy]
  proxy --> django[Django layered monolith]
  django --> db[(PostgreSQL)]

## Terms used

- **Layered monolith:** One deployable application split into technical layers, not separate services.
- **Layered (code):** Presentation (views, templates), domain (`services.py`), and data (`models.py`).
- **Rendering strategies:** Choice of where HTML is built; here, server-side rendering on each request.
- **SSR:** Server-side rendering; the server returns HTML for each page request.
- **CRUD:** Create, read, update, and delete operations on records.
- **ORM:** Object-relational mapping; Django maps Python classes to database tables.
- **ModelForm:** A Django form generated from a model for create and edit screens.
- **WSGI:** Standard interface between the web server and the Django application.
```

## Documentation

The project follows open standards for AI-assisted development:

- [Spec-Driven Development](https://github.com/github/spec-kit) for the specification, the plan and the tasks.
- [AGENTS.md](https://agents.md) for the instructions to AI agents.
- [Agent Skills](https://agentskills.io) for the structure of the skill.

| File | Contents |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Instructions for AI agents: reading order and protocol |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Branch workflow, pull requests and maintenance recipes |
| [`.specify/memory/CONSTITUTION.md`](.specify/memory/CONSTITUTION.md) | Non-negotiable rules |
| [`SPEC.md`](specs/001-archifact-skill/SPEC.md) | What the skill does and why |
| [`PLAN.md`](specs/001-archifact-skill/PLAN.md) | How it is built |
| [`DATA-MODEL.md`](specs/001-archifact-skill/DATA-MODEL.md) | Entities and validation rules |
| [`contracts/`](specs/001-archifact-skill/contracts/) | Exact format of each file type |
| [`RESEARCH.md`](specs/001-archifact-skill/RESEARCH.md) | Decisions taken and their reasons |
| [`TASKS.md`](specs/001-archifact-skill/TASKS.md) | Tasks in order |
| [`QUICKSTART.md`](specs/001-archifact-skill/QUICKSTART.md) | How to test it |
| [`docs/GLOSSARY.md`](docs/GLOSSARY.md) | Definitions of terms |

Every change goes in a new branch.
It enters `main` through a pull request.
A person merges it.
The procedure is in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Contributing

| If you are… | Start with |
|---|---|
| An AI agent | [`AGENTS.md`](AGENTS.md) §1: mandatory reading order |
| A person | This README → [constitution](.specify/memory/CONSTITUTION.md) → [`SPEC.md`](specs/001-archifact-skill/SPEC.md) → [`CONTRIBUTING.md`](CONTRIBUTING.md) |

## License

MIT. See [`LICENSE`](LICENSE).
