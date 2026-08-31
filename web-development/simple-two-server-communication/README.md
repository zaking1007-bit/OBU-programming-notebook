# Simple Two-Server Communication: Pizza Shop 🍕

This project demonstrates basic client-server communication using **two separate servers**
that talk to each other over REST APIs.

## The scenario

Imagine a pizza shop:

- **Front Counter** (Node.js/Express, port `3000`) — where customers place orders.
  This is the server an outside client (you, via browser/curl/Postman) talks to.
- **Kitchen** (Python/FastAPI, port `8000`) — where pizzas actually get made.
  The Front Counter calls the Kitchen's REST API to get the order prepared.

This mirrors a very common real-world pattern: one backend service (like an API gateway
or a "backend for frontend") receiving a request and calling *another* backend service
to get work done, then returning a combined response to the original caller.

## Architecture

### Components

```mermaid
graph LR
    Customer["Outside client<br/>(browser / curl / Postman)"]
    FrontCounter["Front Counter<br/>Node.js + Express<br/>:3000"]
    Kitchen["Kitchen<br/>Python + FastAPI<br/>:8000"]

    Customer -- "1: POST /order<br/>{pizza, size}" --> FrontCounter
    FrontCounter -- "2: POST /prepare<br/>{pizza, size}" --> Kitchen
    Kitchen -- "3: 200 OK / 400 error<br/>{status, prepTimeMinutes, ...}" --> FrontCounter
    FrontCounter -- "4: 200 OK / 4xx-5xx error<br/>{message, order}" --> Customer
```

Each box is its **own independent server process**, running its own runtime
(Node.js vs. Python), listening on its own port, with no shared memory or
database. The *only* way they communicate is over the network, using plain
HTTP + JSON — exactly like real microservices do.

- The **Front Counter** is the only service the outside world ever talks to.
  It plays the role of a "backend for frontend" / API gateway.
- The **Kitchen** is an *internal* service. It doesn't know or care who the
  original customer was — it just receives a REST request and responds.
- The Front Counter acts as both a **server** (to the customer) and a
  **client** (to the Kitchen) at the same time. This dual role is a key
  concept for students to notice.

### Sequence diagram (happy path + error path)

```mermaid
sequenceDiagram
    actor Customer
    participant FC as Front Counter (Node.js :3000)
    participant K as Kitchen (FastAPI :8000)

    Customer->>FC: POST /order {pizza: "pepperoni", size: "large"}
    FC->>K: POST /prepare {pizza: "pepperoni", size: "large"}
    alt pizza & size are valid
        K-->>FC: 200 OK {status: "in the oven", prepTimeMinutes: 12, ...}
        FC-->>Customer: 200 OK {message: "Order confirmed!", order: {...}}
    else pizza or size is invalid
        K-->>FC: 400 Bad Request {detail: "We don't make ... pizza here."}
        FC-->>Customer: 400 Bad Request {error: "We don't make ... pizza here."}
    else Kitchen is unreachable
        FC--xK: connection refused
        FC-->>Customer: 502 Bad Gateway {error: "Sorry, the kitchen is closed..."}
    end
```

This highlights another real-world lesson: the Front Counter must handle
*three* possible outcomes from its call to the Kitchen — success, a rejected
request, and a network failure — and translate each into a sensible response
for its own caller.

### Request/response contract

| Call | Method & path | Request body | Success response | Error response |
|---|---|---|---|---|
| Customer → Front Counter | `POST /order` | `{ "pizza": string, "size": string }` | `200 { message, order }` | `400` (missing fields), `502` (kitchen unreachable) |
| Front Counter → Kitchen | `POST /prepare` | `{ "pizza": string, "size": string }` | `200 { pizza, size, status, prepTimeMinutes, preparedBy }` | `400 { detail }` (unknown pizza/size) |

Notice the Front Counter doesn't invent this contract on its own — it's
defined by the Kitchen's API (its FastAPI route + Pydantic model). This is
why in real projects, teams write API contracts/specs *before* wiring two
services together.

## Requirements

- Node.js 18+ (has built-in `fetch`)
- [Conda](https://docs.conda.io/) (Miniconda or Anaconda) for the FastAPI server's environment

## Setup & Run

### 1. Start the Kitchen (FastAPI server)

```bash
cd fastapi-server
conda env create -f environment.yml
conda activate pizza-kitchen
uvicorn main:app --reload --port 8000
```

If you update `environment.yml` later, apply the changes with:

```bash
conda env update -f environment.yml --prune
```

### 2. Start the Front Counter (Node.js server)

In a **new terminal**:

```bash
cd node-server
npm install
npm start
```

### 3. Place an order!

In a **third terminal**, act as the outside customer:

```bash
curl -X POST http://localhost:3000/order \
  -H "Content-Type: application/json" \
  -d '{"pizza": "pepperoni", "size": "large"}'
```

You should see a JSON response like:

```json
{
  "message": "Order confirmed! Your large pepperoni pizza will be ready soon.",
  "order": {
    "pizza": "pepperoni",
    "size": "large",
    "status": "in the oven",
    "prepTimeMinutes": 12,
    "preparedBy": "kitchen-service"
  }
}
```

## What's happening under the hood

1. You send a request to the **Node.js** server at `POST /order`.
2. The Node.js server does **not** make the pizza itself — it forwards the order
   to the **FastAPI** server at `POST /prepare` using `fetch()`.
3. FastAPI decides how long the pizza takes to cook and sends back a response.
4. Node.js takes that response, adds a friendly message, and sends the final
   result back to you.

This is exactly what happens in real web apps: a frontend-facing server often
depends on other internal services (databases, microservices, third-party APIs)
to fulfill a request.

## Testing

Each server has its own test suite, which is another important concept for
students: **each service is tested independently**, the same way each service
is deployed and run independently.

### Kitchen (FastAPI) tests — unit + regression

```bash
cd fastapi-server
conda activate pizza-kitchen
pytest -q
```

`test_main.py` uses FastAPI's `TestClient` to call the app directly in
memory — no server process needs to be running. It covers:

- **Unit tests**: valid orders, case-insensitive input, missing fields (422),
  and rejection of unknown pizzas/sizes (400).
- **A regression test** (`test_prep_time_matches_known_values_for_each_size`):
  pins down the exact prep time for every size, so if someone changes
  `PREP_TIME_BY_SIZE` by accident, the test suite catches it immediately.

### Front Counter (Node.js) tests — unit + integration

```bash
cd node-server
npm test
```

`__tests__/server.test.js` contains **unit tests** that mock out `fetch`, so
the Kitchen service's behavior is faked and the Front Counter's own logic
(validation, forwarding, error handling) is tested in isolation and doesn't
need the Kitchen server running.

`__tests__/server.integration.test.js` contains **integration/regression
tests** that call the *real* Kitchen service over real HTTP — the same way
the two servers talk in production. These are skipped by default. To run
them, start the Kitchen server first, then run:

```bash
RUN_INTEGRATION_TESTS=1 npm test
```

This distinction — fast isolated unit tests vs. slower integration tests that
need real dependencies running — is a pattern used throughout real-world
multi-service systems.

## Things to try (exercises for students)

- Add a new pizza topping validation: reject orders where `pizza` isn't in an
  allowed list (in either server).
- Add a new endpoint on the Kitchen server, e.g. `GET /menu`, and have the
  Front Counter expose `GET /menu` too, forwarding the request.
- What happens if the Kitchen server isn't running? Try it and look at the
  error the Front Counter returns. Add a `try/catch` with a friendly error
  message like "Sorry, the kitchen is closed right now."
- Change the `prepTimeMinutes` calculation to depend on `size` (e.g., large
  pizzas take longer).
