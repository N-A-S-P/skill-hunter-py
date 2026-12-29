# Skill Hunter - Architecture

## Overview

Skill Hunter is a RESTful API designed to organize and manage the job search process, professional experience, skills, technologies, and accomplishments.

The application is structured as a modular monolith, with an emphasis on simplicity, maintainability, and incremental development.

## Technology Stack

| Technology | Purpose                                       |
| ---------- | --------------------------------------------- |
| Python     | Application development                       |
| FastAPI    | REST API Framework                            |
| SQLAlchemy | Object-relational mapping and database access |
| PostgreSQL | Relational database                           |
| Alembic    | Database schema migrations                    |
| uv         | Dependency and environment management         |
| Ruff       | Linting and formatting                        |
| pytest     | Automated testing                             |


## Design Philosophy

Skill Hunter follows an evolutionary approach to software development, guided by three fundamental principles:

1. **DRY - Don't Repeat Yourself:** Extract reusable logic when common patterns emerge.
2. **KISS - Keep It Simple:** Prefer straightforward implementations over unnecessary architectural complexity.
3. **YAGNI - You Aren't Gonna Need It:** Introduce abstractions and functionality when a demonstrated need exists.

The architecture is intened to evolve alongside the application rather than impose unnecessary contraints on its development.

## Project Structure

| Component       | Responsibility |
| --------------- | -------------- |
| `models/`       | SQLAlchemy entities and database relationships    |
| `routers/`      | API endpoints and resource-specific operations    |
| `schemas/`      | Pydantic request, response and query models       |
| `static/`       | Static application assets                         |
| `validators/`   | Business rules and relationship validation        |
| `config.py`     | Application configuration                         |
| `enums.py`      | Shared domain enumerations                        |
| `main.py`       | Application initialization and router registration |
| `repository.py` | Database engine configuration, database session and reusable persistence operations |

## Application Architecutre

The application separates HTTP handling, data validation, persistence operations, and database entities into distinct components.

Routers coordinate resource-specific operations using validated request schemas and the application database session. SQLAlchemy entities are serialized into API responses using Pydantic.

Dedicated service and mapping layers are not required for straightforward CRUD operations. Additional layers may be introduced when business logic becomes sufficiently complex to justify them.

## Persistence

### SkillHunterSession

`SkillHunterSession` extends SQLAlchemy's `Session` to provide entity-specific access through `DbSet` instances and reusable query execution methods.

Transaction management remains the responsibility of the caller, allowing multiple database operations to participate in a single transaction.

### DbSet
`DbSet` provides generic persistence operations for entities derived from `BaseEntity`.

Its reponsibilities include:

* Building queries that exclude soft-deleted entities.
* Retrieving entities by their primary key.
* Retrieving filtered and paginated collections.
* Counting matching entities.
* Adding entities to the associated session.

`DbSet` does not automatically commit changes.

### Entity Lifecycle

Persistent domain entities inherit from `BaseEntity`, which provides common identity and lifecycle fields:

* `id`
* `created_at`
* `modified_at`
* `deleted_at`

Domain entities support soft deletion through the `deleted_at` timestamp. Standard `DbSet` queries exclude soft-deleted records.

Direct SQLAlchemy queries and relationship loading must account for soft deletion where applicable.

## API Design

### Resource Organization

API endpoints are organized into resource-specific routers.

Nested endpoints are used when a resource belongs to a parent entity, such as addresses belonging to a company.

Domain-specific operations may be represented by dedicated endpoints when standard CRUD operations do not adequately express the intended behavior.

### Request and Response Schemas

Request and response schemas are separate form persistence models.

List-item responses provide lightweight representations of entities, while detail responses may include associated entities and additional information.

### Naming Conventions

Python attributes follow `snake_case` naming conventions. API request and response properties use `camelCase` through the shared `BaseSchema` configuration.

### Enumerations

Domain enumerations provide consistent representations of categorical values throughout the application.

Enum member names are used as API values, while human-readable labels are exposed through lookup endpoints.

### Filtering and Pagination

Collection endpoints support reusable pagination and resource-specific filtering through query parameter schemas.

Paginated responses contain the matching rows, current page number, page size, total matching rows, and total number of pages.

## Configuration

Application configuration is managed through environment variables.

Database connection information is supplied through configuration rather than hardcoded into application components.

## Database Migrations

Database schema changes are managed through Alembic.

Migration scripts are version-controlled alongside the application source code and reviewed before execution, particularly when modifying PostgreSQL enumeration types.

## Architectural Evolution

The architecture evolves alongside the application, with structural decisions driven by practical needs discovered during development.

New components and abstractions should be introduced in response to demonstrated requirements rather than anticipated complexity.


## Application Flow Diagram
``` mermaid
flowchart TD
    Client[API Client]
    Router[FastAPI Routers]
    Schema[Pydantic Schemas]
    Session[SkillHunterSession]
    DbSet[DbSet]
    ORM[SQLAlchemy Models]
    DB[(PostgreSQL)]

    Client <-->|HTTP / JSON | Router
    Router<-->|Validation / Serialization | Schema
    Router --> Session
    Session --> DbSet
    DbSet -->|Build queries| ORM
    DbSet --> |Execute queries| Session
    Session <--> |Persistence| DB
    ORM -.->|Table mappings| DB
```

## Additional Documentation

* [Domain](./Domain.md)
* [Development](./Development.md)