---
id: auth
name: Auth
last_reviewed: 2026-12-01
sources:
  - https://docs.djangoproject.com/en/6.1/topics/auth/
  - https://fastapi.tiangolo.com/tutorial/security/
  - https://docs.spring.io/spring-security/reference/servlet/authentication/index.html
  - https://docs.nestjs.com/security/authentication
  - https://www.better-auth.com/docs/integrations/next
---

# Auth

**Authentication** checks who the user is. **Authorization** checks what that user may do.

## Types

| Type | When to use it | Examples |
|---|---|---|
| Session cookie | A browser app on the same site (D01 = web) | Django `django.contrib.auth`, Spring form login |
| Bearer JWT | An API called by a SPA or a mobile client (D01 = API) | FastAPI `OAuth2PasswordBearer`, `@nestjs/jwt` |
| OAuth2 / OIDC (OpenID Connect) | Sign-in with Google, GitHub or a company identity provider | Spring Security OAuth 2.0 Login, Better Auth |
| API key | Machine-to-machine calls with 1 secret per client | FastAPI `APIKeyHeader`, Spring `httpBasic` |

JWT (JSON Web Token) is a signed string that a client sends on each request.

## How to choose

- If D01 = web, use session cookies. Set `SESSION_COOKIE_SECURE` once HTTPS is on.
- If D01 = API or web + API, use bearer tokens. FastAPI documents `OAuth2PasswordBearer`.
- If D12 = audit or strict, use OIDC with an identity provider. Do not invent your own SSO.
- Hash passwords with the stack default (Django PBKDF2 or Argon2, Spring `PasswordEncoder`).
- Put authorization next to the use case. Do not hide it only in the HTTP layer.

## Options per stack

| Stack | Recommended library or client |
|---|---|
| `django` | `django.contrib.auth` (included) |
| `fastapi` | `fastapi.security.OAuth2PasswordBearer` and PyJWT |
| `spring-boot` | Spring Security |
| `nestjs` | `@nestjs/jwt` with `@nestjs/passport` |
| `nextjs` | Better Auth (`better-auth/next-js`) |
| `react`, `angular` | Not applicable: frontend only. Call the backend auth API |
| `vue-nuxt` | Not covered yet. Use the row of the backend stack |

## Common mistakes

- Storing passwords in plain text or as reversible encryption.
- Putting secrets in the repository or in client-side JavaScript.
- Using JWT as a session store with no expiry and no revocation list.
- Mixing cookie auth and bearer auth on the same path without a documented rule.
