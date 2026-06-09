# Contracts

> Owned by the **architect**. The source of truth the developer implements against and the reviewer
> checks against. Nothing downstream should be built until the relevant contract exists here.

Put the precise, machine-or-human-readable interface specs here, for example:

- **API**: OpenAPI/Swagger, GraphQL SDL, gRPC/protobuf `.proto`.
- **Data models**: JSON Schema, SQL DDL / migrations, type definitions.
- **Internal interfaces**: module/service boundary specs, event/message schemas.

Rules:
- Only the architect edits these files. If a contract is wrong or insufficient, downstream agents
  **escalate** — they do not edit it.
- Each task in `epcc/tasks.md` should name the contract(s) it satisfies.
- Version or note breaking changes so the reviewer can catch deviations.
