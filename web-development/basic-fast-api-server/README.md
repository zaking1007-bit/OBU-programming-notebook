# basic-fast-api-server

Simplest possible FastAPI service with a default route and a timezone-aware time route.

## Setup

```bash
conda env create -f environment.yml
conda activate basic-fast-api-server
```

### Alternative: Python virtual environment

If Conda is unavailable, use Python 3.11 or later's built-in `venv` module:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install fastapi "uvicorn[standard]" pytest httpx
```

## Run

```bash
uvicorn app.main:app --reload
```

- `GET /` -> `{"message": "Hello, World!"}`
- `GET /time/{tz_name}` -> current time in the given IANA timezone, e.g. `/time/America/New_York`

Application logs are written to `app.log` in the project root via Python's standard `logging` module (level `INFO`).
The file is created when the application is imported or started. Uvicorn's access logs may still appear in the terminal.

## Test

```bash
pytest
```

## Diagrams

### Component overview

```mermaid
classDiagram
    class FastAPIApp {
        +read_root() dict
        +get_time(tz_name: str) dict
    }
    class ZoneInfo {
        +ZoneInfo(key: str)
    }
    class HTTPException {
        +status_code: int
        +detail: str
    }
    FastAPIApp ..> ZoneInfo : uses
    FastAPIApp ..> HTTPException : raises on invalid tz
```

### Request sequence for `GET /time/{tz_name}`

```mermaid
sequenceDiagram
    participant Client
    participant FastAPI as FastAPI App
    participant ZoneInfo

    Client->>FastAPI: GET /time/{tz_name}
    FastAPI->>ZoneInfo: ZoneInfo(tz_name)
    alt valid timezone
        ZoneInfo-->>FastAPI: tz object
        FastAPI-->>Client: 200 {timezone, time}
    else unknown timezone
        ZoneInfo-->>FastAPI: ZoneInfoNotFoundError
        FastAPI-->>Client: 404 {detail}
    end
```
