# Metadata Service

A lightweight metadata service for modeling, storing, and querying dataset metadata with lineage support, similar to systems used in modern data governance platforms.

The service supports:

- Dataset registration
- Dataset-to-dataset lineage tracking
- Priority-based search across dataset attributes

---

## Overview

A **dataset** represents a table or file in a data system and is uniquely identified by a Fully Qualified Name (FQN):

```
connection.database.schema.table
```

### Example

```
snowflake_prod.sales.public.orders
```

Each dataset includes:

- FQN (Primary Key)
- Source system type (MySQL / MSSQL / PostgreSQL)
- Columns (name + type)
- Lineage relationships (upstream / downstream)

Lineage forms a **Directed Acyclic Graph (DAG)**.

---

## Technology Stack

| Area              | Technology        |
|-------------------|------------------|
| Framework         | FastAPI          |
| Database          | MySQL            |
| ORM               | SQLAlchemy       |
| Migrations        | Alembic          |
| Containerization  | Docker Compose   |
| Configuration     | `.env`           |
| Code Quality      | Pre-commit (formatter + linter ready) |

---

## Project Structure

The project follows a layered architecture:

```
app/
 ├── api/          # HTTP route layer
 ├── services/     # Business logic
 ├── models/       # SQLAlchemy ORM models
 ├── schemas/      # Pydantic schemas
 ├── core/         # Database configuration
 └── utils/        # Utility functions
alembic/           # Database migrations
docker-compose.yml
Dockerfile
.env
```

This separation ensures maintainability, clarity, and testability.

---

# Running the Service

## Option 1 — Run with Docker (Recommended)

### 1. Clone the repository

```bash
git clone <repository-url>
cd metadata-service
```

### 2. Start services

```bash
docker-compose up --build
```

This will:

- Start a MySQL container
- Apply Alembic migrations
- Start the FastAPI application

### 3. Access the API

```
http://localhost:8000/docs
```

---

## Option 2 — Run Locally (Without Docker)

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure `.env`

```
DATABASE_URL=mysql+pymysql://metadata_user:metadata_pass@localhost:3306/metadata_db
```

Ensure MySQL is running locally before proceeding.

### 3. Apply migrations

```bash
alembic upgrade head
```

### 4. Start the server

```bash
uvicorn app.main:app --reload
```

---

# Core Capabilities

## 1. Add Dataset Metadata

- Stores dataset metadata
- Uses FQN as primary key
- Persists associated columns
- Stores source system type

---

## 2. Lineage Tracking

- Defines upstream and downstream relationships
- Maintains dataset-level lineage
- Prevents invalid graph relationships (cycles)

Lineage is enforced as a **Directed Acyclic Graph (DAG)**.

If a lineage creation request introduces a cycle, the service:

- Detects the cycle using DFS
- Rejects the request
- Returns a meaningful HTTP error response

---

## 3. Priority-Based Search

Search supports matching by:

| Match Type     | Priority |
|---------------|----------|
| Table name     | 1        |
| Column name    | 2        |
| Schema name    | 3        |
| Database name  | 4        |

Search results:

- Are sorted by priority
- Include dataset metadata
- Include lineage information

Example:

Searching for `"order"` matches:

- `snowflake.sales.public.orders`
- Datasets containing column `order_id`

---

# Lineage Validation

Lineage must form a valid directed graph.

### Invalid Example

```
A → B → C
```

If a user attempts:

```
C → A
```

The request is rejected because it introduces a cycle.

The implementation uses a depth-first traversal to ensure graph validity.

---

# Architectural Decisions

## FQN as Primary Key

The Fully Qualified Name (FQN) is used as the natural primary key.

Rationale:

- Represents real-world dataset identity
- Avoids unnecessary surrogate keys
- Simplifies joins and lookups

---

## Layered Architecture

The system is divided into:

- API Layer → HTTP interface
- Service Layer → Business rules and validation
- Model Layer → Database persistence
- Schema Layer → Input/output validation

This ensures clean separation of concerns and long-term maintainability.

---

## Migration Strategy

Alembic is used for:

- Version-controlled schema management
- Repeatable deployments
- Environment consistency

---

## Containerization

Docker Compose:

- Runs API and MySQL together
- Ensures consistent setup
- Eliminates manual database configuration
- Simplifies evaluator execution

---

# Requirement Compliance

- FastAPI framework
- MySQL database
- SQLAlchemy ORM
- Alembic migrations
- Docker-compose setup
- `.env` configuration
- FQN as primary key
- Dataset-level lineage
- Cycle prevention
- Priority-based search
- Search returns metadata + lineage

---

# Notes

The implementation prioritizes:

- Clarity
- Correctness
- Practical engineering maturity
- Avoidance of unnecessary over-engineering

The solution is extensible for future enhancements such as:

- Column-level lineage
- Pagination
- Authentication
- Caching
- Index optimization

---

## Author

Teja Sree Somireddy
