# basic-nodejs-server

The simplest possible Node.js HTTP service, built with only the built-in `node:http` module (no
framework dependencies). It exposes:

- `GET /` — a default route returning a welcome message.
- `GET /time/:timeZone` — returns the current date/time formatted for the given
  [IANA time zone](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) (e.g.
  `/time/America/New_York`, `/time/Europe/London`, `/time/Asia/Tokyo`).

## Requirements

- [conda](https://docs.conda.io/) (Miniconda or Anaconda) for environment/toolchain management.

## Setup (conda)

```sh
conda env create -f environment.yml
conda activate basic-nodejs-server
```

This installs Node.js into an isolated conda environment — no system-wide Node install required.

## Run the server

```sh
npm start
```

The server listens on `http://localhost:3000` by default (override with the `PORT` env var).

```sh
curl http://localhost:3000/
curl http://localhost:3000/time/America/New_York
```

## Logging

Every request is logged to stdout as `[timestamp] METHOD path status`, e.g.:

```
[2026-08-26T12:00:00.000Z] GET /time/America/New_York 200
```

Logging is automatically silenced when `NODE_ENV=test` (set by the test harness) to keep test
output clean.

## Run the tests

```sh
npm test
```

Tests use Node's built-in test runner (`node --test`) and the global `fetch` API — no extra test
dependencies needed.

## Diagrams

### Component diagram

```mermaid
graph TD
    Client[HTTP Client]
    Server[server.js\nhttp.Server]
    Formatter[formatTimeInZone\nIntl.DateTimeFormat]

    Client -- "HTTP request" --> Server
    Server -- "uses" --> Formatter
    Server -- "HTTP response" --> Client
```

### Sequence diagram — GET /

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server (http.Server)
    participant L as Logger

    C->>S: GET /
    S-->>C: 200 OK { message }
    S->>L: log(GET, /, 200)
```

### Sequence diagram — GET /time/:timeZone

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server (http.Server)
    participant F as formatTimeInZone()

    C->>S: GET /time/:timeZone
    S->>F: format(timeZone)
    alt valid time zone
        F-->>S: formatted time string
        S-->>C: 200 OK { timeZone, time }
    else invalid time zone
        F-->>S: RangeError
        S-->>C: 400 Bad Request { error }
    end
```

### State diagram — request routing

```mermaid
stateDiagram-v2
    [*] --> ParseURL
    ParseURL --> DefaultRoute: pathname == "/"
    ParseURL --> TimeRoute: pathname starts with "/time/"
    ParseURL --> NotFound: otherwise

    DefaultRoute --> [*]: 200 OK
    TimeRoute --> [*]: 200 OK / 400 Bad Request
    NotFound --> [*]: 404 Not Found
```
