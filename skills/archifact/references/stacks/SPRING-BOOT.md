---
id: spring-boot
name: Spring Boot
language: java
kind: backend
versions: "4.2.0 (requires Java 17 or later)"
last_reviewed: 2026-12-01
idiomatic_architectures: [modular-monolith, hexagonal, layered-monolith, layered]
sources:
  - https://docs.spring.io/spring-boot/system-requirements.html
  - https://docs.spring.io/spring-modulith/reference/fundamentals.html
  - https://docs.spring.io/spring-data/jpa/reference/
  - https://docs.spring.io/spring-security/reference/index.html
---

# Spring Boot

## What the framework imposes

- **Decides:** a stand-alone JAR, auto-configuration, dependency injection with Spring, and starters for web, data and security.
- **Leaves open:** the package layout, whether modules use Spring Modulith, and the database.
- Spring Boot 4.2.0 needs Java 17 or later and Spring Framework 7.1.0 or later. Direct sub-packages of the main package are the default modules.

## Which architecture to use

| D02 (domain) | D03 (team) | Architecture |
|---|---|---|
| low | 1–3 | `layered-monolith` with `layered` code |
| medium | 1–3 or 4–10 | `modular-monolith` with `layered` code in each module |
| high | 4–10 or 11–30 | `modular-monolith` with `hexagonal` code in each module |

## Folder structure

**Modular monolith (Spring Modulith)**

```text
com.example.app/
├── Application.java           @SpringBootApplication; module detection starts here
├── bookings/                  One package per business module
│   ├── BookingController.java HTTP adapter of the module
│   ├── BookingService.java    Use cases: the public Spring beans of the module
│   ├── Booking.java           JPA entity of the module only
│   └── internal/              Package-private types; other modules must not import these
└── catalog/                   Another module, with the same files
```

## Equivalences

| Concept | In Spring Boot |
|---|---|
| Use case | A `@Service` in the module package that the controller calls |
| Repository | A Spring Data JPA repository interface in the same module |
| Dependency injection | Constructor injection. Example: `BookingService(BookingRepository bookings)` |
| Module interface | Public types in the module root package; types under `internal/` stay hidden |

## Libraries per need

| Need | Recommended | Alternative |
|---|---|---|
| ORM | Spring Data JPA (included in the Data JPA starter) | — |
| Migrations | Flyway 12.11.0 | Liquibase (managed by Spring Boot) |
| Auth | Spring Security 7.2.0 | — |
| Modules | Spring Modulith 2.2.0 | — |
| Tests | `spring-boot-starter-test` (included) | — |

## Performance and optimization

- Use `@EntityGraph` or `JOIN FETCH` for associations that the use case always needs. Avoid N+1 selects.
- Paginate every list with `Pageable`. Return 20 rows per page.
- Index the columns used in `WHERE` and `ORDER BY`.
- Keep each module's persistence inside that module. Do not let one module read another module's tables.
- Run `ApplicationModules.of(Application.class).verify()` in CI so a hidden `internal` type cannot leak.

## Enforcing the boundaries

Tool: Spring Modulith 2.2.0 (uses ArchUnit 1.5.1). Rule: modules do not access another module's `internal` package.

```java
class ModularityTest {
  @Test
  void modulesAreIndependent() {
    ApplicationModules.of(Application.class).verify();
  }
}
```

## Common mistakes

- Business rules written inside controllers instead of in a `@Service`.
- A shared `domain` or `util` package that every module imports.
- Public types under a module that other modules then use as a back door past `internal/`.
- One `repository` package at the root that holds the entities of every module.
