# C4 diagrams

<!-- Templates for section 13 "Diagram" of the report (references/workflow/3-REPORT.md).
     They use the C4 syntax of Mermaid (https://mermaid.js.org/syntax/c4.html).
     Replace every <placeholder>. Keep the aliases (user, system, web, api, db, external):
     Mermaid does not accept <...> inside an alias. Add or remove elements to match the project. -->

## Context diagram

<!-- Level 1: the system as one box, the people who use it and the external systems it talks to. -->

```mermaid
C4Context
  title <System name>: context

  Person(user, "<User role>", "<What this person does with the system>")
  System(system, "<System name>", "<What the system does, in 1 sentence>")
  System_Ext(external, "<External system>", "<What it provides>")

  Rel(user, system, "<Uses>")
  Rel(system, external, "<What it asks for>", "<Protocol, for example HTTPS>")
```

## Container diagram

<!-- Level 2: the parts that are deployed separately (web app, API, database) inside the system. -->

```mermaid
C4Container
  title <System name>: containers

  Person(user, "<User role>", "<What this person does with the system>")
  System_Ext(external, "<External system>", "<What it provides>")

  Container_Boundary(system, "<System name>") {
    Container(web, "<Web app>", "<Frontend stack>", "<What it shows>")
    Container(api, "<API>", "<Backend stack>", "<What it does>")
    ContainerDb(db, "<Database>", "<Database technology>", "<What it stores>")
  }

  Rel(user, web, "<Uses>", "HTTPS")
  Rel(web, api, "<Calls>", "<JSON over HTTPS>")
  Rel(api, db, "<Reads and writes>", "<Protocol>")
  Rel(api, external, "<What it asks for>", "<Protocol>")
```
