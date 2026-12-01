---
id: hosting-deploy
name: Hosting and deploy
last_reviewed: 2026-12-01
sources:
  - https://docs.djangoproject.com/en/6.1/howto/deployment/
  - https://fastapi.tiangolo.com/deployment/
  - https://gunicorn.org/asgi/
  - https://nextjs.org/docs/app/getting-started/deploying
  - https://docs.docker.com/get-started/introduction/
---

# Hosting and deploy

## Types

| Type | When to use it | Examples |
|---|---|---|
| PaaS | A team of 1–3 that wants one command to ship | Render, Fly.io, Railway |
| Containers | You need the same image in every environment | Docker, a container host |
| Serverless / edge | Short HTTP handlers and static pages | Vercel, AWS Lambda |
| Virtual machine | You already run a Linux host and a reverse proxy | A VPS with Nginx and Gunicorn |

**PaaS** (platform as a service) runs the app and the database for a monthly fee.

## How to choose

- If D08 = less than €50, use 1 PaaS instance. Do not start with Kubernetes.
- If D05 = more than 10,000, run 2 or more instances behind a load balancer.
- If D03 = 1–3, pick a host with a managed PostgreSQL. Do not operate the database yourself.
- If the stack is Next.js, use Vercel or a Node host. Do not put Next.js behind Gunicorn.
- Never use `runserver`, `uvicorn --reload` or `nest start --watch` in production.

## Options per stack

| Stack | Recommended library or client |
|---|---|
| `django` | Gunicorn as a WSGI or ASGI server, behind Nginx |
| `fastapi` | Gunicorn with `--worker-class asgi`, or Uvicorn workers |
| `spring-boot` | An executable JAR (`java -jar`) or a Docker image |
| `nestjs` | `node dist/main.js` in a Docker image |
| `nextjs` | Vercel, or `next start` in a Node host |
| `react`, `angular` | A static CDN or the backend that serves `dist/` |
| `vue-nuxt` | Not covered yet. Use a Node host like `nextjs` |

## Common mistakes

- Shipping with `DEBUG = True` or a development server.
- Putting `SECRET_KEY` and database passwords in Git.
- Running a single instance with no health check when D05 = more than 10,000.
- Building the image on the laptop and never pinning the base image tag.
