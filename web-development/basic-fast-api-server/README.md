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
- `GET /obu/location` -> `{"location": "Shawnee, OK"}`
- `GET /obu/mascot` -> `{"mascot": "Bison"}`
- `GET /get-student-roster` -> the list of students in the roster
- `GET /get-student-major/{student_name}` -> the major for the named student
- `POST /add-student` -> adds a student from a JSON body with `name` and `major`

The student roster is kept in memory, so added students are lost when the server restarts (including `--reload` restarts).

Application logs are written to `app.log` in the project root via Python's standard `logging` module (level `INFO`).
The file is created when the application is imported or started. Uvicorn's access logs may still appear in the terminal.

## Calling the service with curl

With the server running, use these commands from a second terminal. The server listens on `http://127.0.0.1:8000` by default.

### GET routes

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/time/America/Chicago
curl http://127.0.0.1:8000/obu/location
curl http://127.0.0.1:8000/obu/mascot
curl http://127.0.0.1:8000/get-student-roster
curl http://127.0.0.1:8000/get-student-major/Joe
```

### POST a JSON body

To send JSON, use `-X POST` for the method, set the `Content-Type` header to `application/json`, and pass the body with `-d`:

```bash
curl -X POST http://127.0.0.1:8000/add-student \
  -H "Content-Type: application/json" \
  -d '{"name": "Sally", "major": "Computer Science"}'
```

Response (status `201`):

```json
{"status":201,"added":{"name":"Sally","major":"Computer Science"},"roster_size":3}
```

If `name` or `major` is missing, the route returns status `400`:

```json
{"detail":"Body must include 'name' and 'major'"}
```

Add `-i` to any command to see the HTTP status code and response headers, e.g. `curl -i http://127.0.0.1:8000/`.

On Windows PowerShell, `curl` may be an alias for `Invoke-WebRequest`. Use `curl.exe` instead, and put the JSON body in double quotes with the inner quotes escaped:

```powershell
curl.exe -X POST http://127.0.0.1:8000/add-student -H "Content-Type: application/json" -d "{\"name\": \"Sally\", \"major\": \"Computer Science\"}"
```

FastAPI also generates interactive docs at `http://127.0.0.1:8000/docs`, where you can try each route in the browser.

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
