# Architecture cards

| id | Name | Description |
|---|---|---|
| [layered-monolith](deployment/LAYERED-MONOLITH.md) | Layered monolith | One deployable application split into presentation, business and data layers |
| [modular-monolith](deployment/MODULAR-MONOLITH.md) | Modular monolith | One deployable application split into business modules with clear boundaries |
| [pipes-and-filters](deployment/PIPES-AND-FILTERS.md) | Pipes and filters | A chain of independent steps that transform data |
| [serverless](deployment/SERVERLESS.md) | Serverless | Functions that a cloud provider runs and scales on demand |
| [microkernel](deployment/MICROKERNEL.md) | Microkernel | A minimal core extended with independent plug-ins |
| [event-driven](deployment/EVENT-DRIVEN.md) | Event-driven | Components that communicate by publishing and consuming events |
| [microservices](deployment/MICROSERVICES.md) | Microservices | Small services that are deployed and scaled separately |
| [layered](code/LAYERED.md) | Layered | Code split into presentation, domain and data layers |
| [mvc-mvvm-family](code/MVC-MVVM-FAMILY.md) | MVC, MVP and MVVM | Patterns that separate the user interface from the domain |
| [vertical-slice](code/VERTICAL-SLICE.md) | Vertical slice | Code grouped by request or feature instead of by layer |
| [hexagonal](code/HEXAGONAL.md) | Hexagonal (ports and adapters) | Business logic at the center, connected to the outside through ports and adapters |
| [clean-onion](code/CLEAN-ONION.md) | Clean and onion architecture | Concentric layers where dependencies point only inwards |
| [ddd](code/DDD.md) | Domain-driven design | A business model split into bounded contexts with their own language |
| [cqrs](code/CQRS.md) | CQRS | Separate models for the operations that write and the ones that read |
| [event-sourcing](code/EVENT-SOURCING.md) | Event sourcing | State stored as an append-only list of events |
| [rendering-strategies](frontend/RENDERING-STRATEGIES.md) | Rendering strategies | Where and when each page is built: server, build time or browser |
| [feature-sliced-design](frontend/FEATURE-SLICED-DESIGN.md) | Feature-sliced design | Frontend code in standard layers, split into slices by business area |
| [state-management](frontend/STATE-MANAGEMENT.md) | State management | Where each piece of frontend data lives: server cache, component, global store or URL |
| [bff](frontend/BFF.md) | Backend for frontend (BFF) | One small backend per client type that shapes the data for that client |
| [micro-frontends](frontend/MICRO-FRONTENDS.md) | Micro-frontends | A frontend split into applications that separate teams deploy on their own |
