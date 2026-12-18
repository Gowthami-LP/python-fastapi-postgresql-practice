# Python + FastAPI + PostgreSQL SQL Practice

A Docker-free learning project for practising PostgreSQL SQL through:
1. Standalone Python scripts using Psycopg 3.
2. FastAPI endpoints using a repository/service structure.
3. Pytest API and database checks.

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` with your local PostgreSQL credentials. Create the database once using pgAdmin or an administrative psql session:

```sql
CREATE DATABASE python_fastapi_practice;
```

## Run

```powershell
python -m database.setup
python -m scripts.ddl.01_create_tables
python -m scripts.dml.01_seed_data
uvicorn app.main:app --reload
```

Swagger: http://127.0.0.1:8000/docs

Run tests:
```powershell
pytest -v
```

## Learning folders

- `scripts/ddl`: table and schema changes
- `scripts/dml`: insert, update, delete, upsert
- `scripts/dql`: select, filters, aggregates
- `scripts/joins`: join examples
- `scripts/advanced_sql`: subqueries, CTEs, set operations, window functions
- `scripts/constraints`, `indexes`, `views`, `functions`, `triggers`, `dcl`, `tcl`
- `app`: FastAPI schemas, routes, services and repositories

## Safety

Use this only with a local practice database. Scripts named `drop`, `truncate`, `reset` or similar can destroy data. Run DCL scripts with a PostgreSQL administrator only. SQL values use Psycopg parameters (`%s`) rather than string interpolation.
