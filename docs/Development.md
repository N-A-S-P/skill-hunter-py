# Skill Hunter - Development

## Prerequisites

The following tools are required for local development:

* Python 3.14 or later
* uv
* Docker with Docker Compose
* Git

Visual Studio Code is the preferred development environment but is not required.

## Getting Started

### Install Dependencies

From the project root, run:

``` bash
uv sync
```

uv manages the project's virtual environment and dependencies using `pyproject.toml` and `uv.lock`.

### Environment Configuration

Crate a `.env` file in the projct root containing the database connection settings.

```
DB_DRIVER=postgresql+psycopg
DB_USER=postgres
DB_PASS=your_password
DB_PORT=5433
DB_Name=skill_hunter
```

The database configuration must correspond to the PostgreSQL instance defined in Docker Compose.

Environment files containing credentials must not be committed to source control.

### Start PostgreSQL

``` bash
docker compose up -d
```

PostgreSQL runs in a Docker container with a persistent volume for database storage.

### Initialize the Database

Apply all existing database migrations:

```
uv run alembic upgrade head
```

### Start the API

```
uv run fastapi dev
```

The development server supports automatic reloading when application source files change.

## API Documentation

The following resources are available while the API is running:

| Resource   | Endpoint        |
| ---------- | --------------- |
| Swagger UI | `/docs`         |
| ReDoc      | `/redoc`        |
| OAPI Spec  | `/openapi.json` |

## Dependency Management

Dependencies are managed through uv.

### Add a Runtime Dependency

```
uv add package-name
```

### Add a Development Dependency

```
uv add --dev package-name
```

### Remove a Dependency

```
uv remove package-name
```

### Synchronize Dependencies

```
uv sync
```

Both `project.toml` and `uv.lock` should be committed when dependencies change.

## Database Migrations

Database schema changes are managed through Alembic.

### Generate a Migration

After modifying SQLAlchemy models, generate a migration:

```
uv run alembic revision --autogenerate -m "Description of changes"
```

Generated migrations should be reviewed before execution.

### Apply Migrations

```
uv run alembic upgrade head
```

### Revert the Most Recent Migration

```
uv run alembic downgrade -1
```

Downgrading a migration my result in data loss depending on the operations performed.

### Inspect Migration State

```
uv run alembic current
uv run alembic history
uv run alembic heads
```

### PostgreSQL Enumerations

PostgreSQL enumeration types exist independently of the columns that reference them.

Alembics automatic migration generation my not fully account for changes involving enumeration types, including:

* Creating enumeration types for new columns.
* Renaming existing enumeration types.
* Adding enumeration values.
* Removing enumeration values.

When introducting a new enumeration type, explicitly create the type before adding a column that references it.

```py
from sqlalchemy.dialects import postgresql

example_type = postgresql.ENUM(
    "FIRST",
    "SECOND",
    name="exampletype",
    create_type=False
)
```

Within the upgrade function:

```py
example_type.create(op.get_bind(), checkfirst=True)
```

Withinthe downgrade function, the referencing column must be removed before dropping the enumeration type.

```py
example_type.drop(op.get_bind(), checkfirst=True)
```

Shared enumeration types must not be dropped while other columns reference them.

## Code Quality

### Linting

```
uv run ruff check .
```

Apply supported automatic fixes:

```
uv run ruff check . --fix
```

### Formatting

```
uv run ruff format .
```

Check formatting without modifying files:

```
uv run ruff format --check .
```

## Testing
pytest and pytest-cov are configured for automated testing. The test suite has not yet been implemented.

Automated tests are executed using pytest.

```
uv run pytest
```

Generate a coverage report:

```
uv run pytest --cov=skill_hunter_py --cov-report=term-missing
```

Generate an HTML coverage report:

```
uv run pytest --cov=skill_hunter_py --cov-report=html
```

## Troubleshooting

### Database Connection Failures

Verify that:

* The PostgreSQL container is running.
* The configured database port matches the exposed Docker port.
* The database credentials match the container configuration.
* No other application is occupying the configured port.

Inspect the running containers and PostgreSQL logs:

```
docker compose ps
docker compose logs
```

### SQLAlchemy Relationship Configuration

SQLAlchemy relationship configuration errors may not become apparent until the first database operation.

Mapper configuration can be validated independently of starting the API:

```
uv run python -c "import skill_hunter_py.models; from sqlalchemy.orm import configure_mappers; configure_mappers()"
```

Verify that relationship names, foreign keys, and corresponding `back_populates` declarations are consistent.

## Additional Documentation

* [Architecture](./Architecture.md)
* [Domain](./Domain.md)