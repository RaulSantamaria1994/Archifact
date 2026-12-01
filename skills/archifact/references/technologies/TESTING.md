---
id: testing
name: Testing
last_reviewed: 2026-12-01
sources:
  - https://docs.djangoproject.com/en/6.1/topics/testing/overview/
  - https://fastapi.tiangolo.com/tutorial/testing/
  - https://docs.spring.io/spring-boot/how-to/testing.html
  - https://docs.nestjs.com/fundamentals/testing
  - https://docs.pytest.org/en/stable/
---

# Testing

## Types

| Type | When to use it | Examples |
|---|---|---|
| Unit | One function with no network | A domain function, a Pydantic parser |
| HTTP | One endpoint through the test client | FastAPI `TestClient`, Django `Client` |
| Integration | The app plus a real test database | Django `TestCase`, `@SpringBootTest` |
| End-to-end | A browser clicks the real UI | Playwright |

An **HTTP test** sends a request to the app in process. It does not start a public server.

## How to choose

- Give every public endpoint at least 1 HTTP test that asserts the status code.
- If D02 = medium or high, add tests for each state transition (book, cancel, confirm).
- If D12 = audit or strict, add a test that a forbidden user receives 403.
- If D03 = 1–3, skip a separate end-to-end suite until 10 HTTP tests pass.
- Run the suite in CI on every pull request. Do not merge on a red run.

## Options per stack

| Stack | Recommended library or client |
|---|---|
| `django` | `django.test.TestCase` (included) |
| `fastapi` | pytest with `fastapi.testclient.TestClient` (needs httpx) |
| `spring-boot` | `spring-boot-starter-test` (JUnit) |
| `nestjs` | `@nestjs/testing` with Vitest |
| `nextjs` | Vitest |
| `react` | Vitest |
| `angular` | The Angular test harness in the official testing guide |
| `vue-nuxt` | Not covered yet. Use Vitest like `nextjs` |

## Common mistakes

- Hitting the production database from tests.
- Asserting only that the status is 200, never the body.
- Skipping the test that covers the cancel or refund path.
- Mixing unit tests that need the network with tests that must stay offline.
