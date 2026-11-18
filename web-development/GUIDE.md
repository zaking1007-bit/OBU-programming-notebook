# Web Development Class Guide

A single starting point for the concepts, tools, and workflows covered in the
web-development course materials in this folder. Use the table of contents to
jump to a topic; the linked tutorials below each section have the full
walkthroughs and project-specific details.

> **Scope:** This guide summarizes the materials currently in this
> `web-development` folder. As the class adds topics, this guide can grow too.

## Table of contents

- [1. The big picture](#1-the-big-picture)
- [2. Terminal basics](#2-terminal-basics)
- [3. Conda and project environments](#3-conda-and-project-environments)
- [4. How the web works](#4-how-the-web-works)
- [5. HTML, CSS, JavaScript, and the DOM](#5-html-css-javascript-and-the-dom)
- [6. JSON and data in Python and JavaScript](#6-json-and-data-in-python-and-javascript)
- [7. HTTP, APIs, routes, and status codes](#7-http-apis-routes-and-status-codes)
- [8. FastAPI and Node.js servers](#8-fastapi-and-nodejs-servers)
- [9. Calling APIs from the browser](#9-calling-apis-from-the-browser)
- [10. Promises, async, and await](#10-promises-async-and-await)
- [11. CORS and browser origins](#11-cors-and-browser-origins)
- [12. State, storage, and testing](#12-state-storage-and-testing)
- [13. Authentication and authorization](#13-authentication-and-authorization)
- [14. How the course's servers fit together](#14-how-the-courses-servers-fit-together)
- [15. Docker and containers](#15-docker-and-containers)
- [16. Practical security and reliability habits](#16-practical-security-and-reliability-habits)
- [17. Terminal command reference](#17-terminal-command-reference)
- [18. Debugging checklist](#18-debugging-checklist)
- [19. Quick vocabulary](#19-quick-vocabulary)
- [20. More class materials](#20-more-class-materials)

---

## 1. The big picture

A web application is a set of programs that exchange requests and responses.
The browser is usually the **client**: it displays the page, collects user
input, and sends requests. A **server** listens for requests, performs work,
and returns a response. An API is the set of requests a server knows how to
handle.

The class builds up this picture in stages:

1. Use HTML, CSS, and JavaScript to make a page interactive.
2. Organize data as objects/dictionaries and lists/arrays; use JSON to exchange
   it.
3. Write API routes in FastAPI or Node.js.
4. Call routes from `curl`, tests, or browser JavaScript using `fetch()`.
5. Add authentication, authorization, and communication between services.
6. Package servers in Docker containers as a step toward cloud deployment.

Keep asking: **Who sends this request? Which server receives it? What method,
path, headers, and body are sent? What status and response body come back?**

## 2. Terminal basics

The terminal runs commands in a current working directory. Many commands depend
on that directory, so check it before running a project command:

```bash
pwd                         # print the current directory
ls                          # list files here (Windows cmd: dir)
cd path/to/project          # enter a directory
cd ..                       # go up one directory
```

Useful habits:

- Open a terminal in the project folder you intend to work in.
- Use a **second terminal** for `curl`, tests, or another server while the first
  terminal runs a server.
- Stop a server started in the foreground with **Ctrl+C**.
- Read the full error, including the file, line, route, or port it names.
- In shell commands, a trailing `\` continues the command on the next line.
- On Windows PowerShell, use `curl.exe` if `curl` is an alias; JSON quote
  escaping differs from Bash.

## 3. Conda and project environments

An environment is an isolated set of language runtimes and packages for one
project. It helps keep projects from requiring conflicting versions. A
project's `environment.yml` describes the environment: its name, package
channels, language version, and dependencies.

### Typical Conda workflow

Run these commands from the project directory containing `environment.yml`:

```bash
conda env create -f environment.yml   # create the environment from the file
conda env list                        # see available environments
conda activate basic-fast-api-server  # use the project's environment
python --version                      # confirm the active Python
python -m pip install package-name    # install a Python package in this env
conda deactivate                      # leave the environment
```

Use the environment name specified in that project's `environment.yml`; names
vary. If the file changes later:

```bash
conda env update -f environment.yml --prune
```

`--prune` removes packages from the environment that are no longer listed in
the file. To remove an environment entirely, first deactivate it, then use
`conda env remove -n ENVIRONMENT_NAME`.

### If Conda is unavailable: Python `venv`

From the Python project folder on macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install fastapi "uvicorn[standard]" pytest httpx
```

In Windows PowerShell, activate with:

```powershell
.\.venv\Scripts\Activate.ps1
```

The terminal prompt usually shows the active environment. Use `python -m pip`
instead of a bare `pip` to make clear which Python receives the package.

### Node.js projects

Some Node course projects install Node through Conda; activate the named
environment before using `node` or `npm`. In a project with `package.json`:

```bash
npm install             # install dependencies and update the lockfile as needed
npm start               # run the server (project-defined script)
npm test                # run the project's test script
```

`package.json` describes scripts and dependencies. `package-lock.json` records
the exact dependency tree so installs can be repeatable.

## 4. How the web works

The browser and server exchange **HTTP** messages:

- A **request** has a method, URL/path, headers, and sometimes a body.
- A **response** has a status code, headers, and usually a body.
- A **port** is a numbered endpoint where a server listens. Course examples
  commonly use FastAPI on `8000` and Node.js on `3000`.
- `localhost` means this computer. `http://localhost:8000/` means HTTP to this
  computer, port 8000, path `/`.
- A **route/endpoint** is one method-and-path combination handled by a server.

The browser is not the only client. `curl`, tests, and another server can also
send HTTP requests.

## 5. HTML, CSS, JavaScript, and the DOM

- **HTML** describes page structure and elements.
- **CSS** controls how elements look and are laid out.
- **JavaScript** responds to events, manipulates page elements, manages
  application state, and can call APIs.
- The browser turns HTML into a tree of objects called the **DOM** (Document
  Object Model). JavaScript can find, read, create, and update those objects.

Typical browser work:

1. Find an element with `document.querySelector(...)` or
   `document.getElementById(...)`.
2. Read or change its text, attributes, or classes.
3. Create new elements with `document.createElement(...)` and add them with
   `append(...)` or `appendChild(...)`.
4. Attach an event handler, such as a `click` or `submit` listener.

An event's `target` is where it originated; `currentTarget` is the element
whose handler is currently running. **Bubbling** means an event can travel from
the originating element through its ancestors. This makes event delegation
useful when rows or buttons are rebuilt dynamically.

For data-driven pages, keep the canonical data in **state** (for example, an
array), update state when an action occurs, and render the view from that
state. Filtering is generally a derived view of the same data, not a second
independent copy.

The course planner practices DOM navigation, element creation, events,
filtering, application state, and browser storage. See
[Dynamic HTML Tutorial](./dynamic-html-tutorial/README.md).

## 6. JSON and data in Python and JavaScript

**JSON** (JavaScript Object Notation) is a text format for structured data.
It is language-independent and commonly used for HTTP request and response
bodies.

| JSON | Python | JavaScript |
|---|---|---|
| object `{}` | dictionary `dict` | object |
| array `[]` | list | array |
| string | `str` | string |
| number | `int` or `float` | number |
| `true` / `false` | `True` / `False` | `true` / `false` |
| `null` | `None` | `null` |

JSON uses double-quoted property names and lowercase `true`, `false`, and
`null`. In browser JavaScript, `JSON.stringify(value)` turns an object into
JSON text; `response.json()` parses a JSON response body into a JavaScript
value. FastAPI automatically serializes Python dictionaries and lists it
returns.

When working with nested data, follow the type at each step:

```python
school["students"][0]["name"]
```

Here `school` is a dictionary, `"students"` points to a list, `[0]` selects its
first element (a dictionary), and `"name"` selects that value. Dictionary
keys and list indexes are different: use `.get("key")` when a dictionary key
may be absent, and check indexes before accessing a list element.

For search and report routes, a useful pattern is **filter and collect**:
loop through source data, select matching records, and append only the
requested output fields to a new result list. Do not return private or
unnecessary fields just because they are present in the source data.

## 7. HTTP, APIs, routes, and status codes

### Methods and URL inputs

| Method | Common use |
|---|---|
| `GET` | Read data; inputs commonly appear in the path or query string |
| `POST` | Create something or submit structured data |
| `PUT` | Replace a resource or submit an update, depending on the API contract |
| `PATCH` | Partially update a resource |
| `DELETE` | Remove a resource |

Use:

- **Path parameters** for a specific resource, such as
  `/students/S101` or `/students/{student_id}`.
- **Query parameters** for filters or options, such as
  `/students?major=CIS&limit=5`.
- **JSON request bodies** for structured input, commonly on `POST`, `PUT`, or
  `PATCH`.

The HTTP method and path form the route. Use resource-oriented names such as
`GET /students` and `POST /students`; the method already describes the action.

### Status codes

| Code | Meaning | Typical source |
|---|---|---|
| `200 OK` | Request succeeded | Route returns normally |
| `201 Created` | A new resource was created | Route declares `status_code=201` |
| `400 Bad Request` | Request data is readable but violates a rule | Route raises an error |
| `401 Unauthorized` | Credentials/token are missing or invalid | Authentication check |
| `403 Forbidden` | Identity is known but the action is not allowed | Authorization check |
| `404 Not Found` | Route or requested resource does not exist | Framework or route |
| `405 Method Not Allowed` | Path exists, but not for that method | Framework |
| `409 Conflict` | Request conflicts with existing data, such as a duplicate | Route |
| `422 Unprocessable Entity` | Request doesn't match the declared input shape | FastAPI validation |
| `500 Internal Server Error` | Server failed while handling the request | Framework/server |

Important details:

- Returning a dictionary that says `"status": 404` does **not** make the HTTP
  response a 404. Set the actual status in the route or raise an
  `HTTPException`.
- In FastAPI, raise `HTTPException(status_code=404, detail="...")` for an
  error. A normal return means success.
- Validate all inputs and check the requested resource before changing state.
  A rejected request should not partially modify data.
- Browser `response.ok` is true for all `2xx` responses, including `201`, and
  false for `4xx` and `5xx`.

## 8. FastAPI and Node.js servers

### FastAPI

FastAPI connects Python functions to HTTP methods and paths:

```python
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/students/{student_id}")
def get_student(student_id: str):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    return students[student_id]
```

FastAPI uses the route declaration and parameter names to get values from the
path, query string, or body. For an explicit JSON object body, course routes
often use `request: dict = Body(...)`. FastAPI provides interactive API docs
at `/docs`, useful for trying routes without building a web page.

Start a typical app with Uvicorn:

```bash
uvicorn app.main:app --reload
```

`app.main:app` means the `app` object in `app/main.py`; `--reload` restarts the
development server when code changes. For a container, the server must listen
on `0.0.0.0` inside the container (see [Docker](#15-docker-and-containers)).

### Node.js

Node.js runs JavaScript outside the browser. The basic server example uses
Node's built-in `node:http`; the game backend uses Express, which offers
convenient route and middleware patterns.

In Express, a route reads request data from fields such as `req.params`,
`req.query`, `req.body`, and `req.headers`. It sends a response with methods
such as `res.status(201).json(...)`. Middleware runs before routes and can
handle shared behavior, such as parsing JSON or configuring CORS.

The course has both a
[basic Node server](./basic-nodejs-server/README.md) and a
[basic FastAPI server](./basic-fast-api-server/README.md) for comparing the
server models.

## 9. Calling APIs from the browser

The browser's `fetch()` sends an HTTP request and returns a promise for a
`Response`. A typical JSON request has these steps:

```js
const response = await fetch(`${API_BASE}/api/items`);
const data = await response.json();

if (!response.ok) {
  throw new Error(data.detail ?? `Request failed: ${response.status}`);
}
```

For a JSON `POST`, include a method, content type, and stringified body:

```js
const response = await fetch(`${API_BASE}/api/map/move/${encodeURIComponent(username)}`, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ destinationNode: "raley_chapel" }),
});
const data = await response.json();
```

`encodeURIComponent` makes a value safe to include in a URL component.
`Content-Type: application/json` tells the server how to interpret the body.
The response body is separate from the HTTP status; always check
`response.ok` before treating an error response as a success.

Use browser DevTools:

- **Console**: JavaScript errors and messages.
- **Network**: request URL, method, headers, request body, status, and response.
- **Elements**: inspect the live DOM.
- **Application/Storage**: inspect local and session storage.

The course's
[UI integration guide](./requirements/text-adventure-game-ui/ui/README.md)
shows the `fetch()` workflow and a shared `request()` helper.

## 10. Promises, async, and await

A **promise** is a placeholder for a value that will arrive later. It is
`pending`, then becomes `fulfilled` with a value or `rejected` with an error.
`fetch()` returns a promise so the browser can keep handling input and
rendering the page while the request is in flight.

- `async` lets a function use `await` and means the function itself returns a
  promise.
- `await` pauses only the current async function until a promise settles. It
  does not freeze the whole page.
- `await fetch(...)` waits for the response status and headers.
- `await response.json()` is a separate wait to read and parse the body.
- If an awaited promise is rejected, `await` throws and `try`/`catch` can
  handle the error.

Distinguish two kinds of failure:

1. **No readable response** (server stopped, wrong address/port, or browser
   CORS block): `fetch()` rejects; handle it with `try`/`catch`.
2. **An HTTP error response** (such as 404): `fetch()` fulfills with a
   `Response`; inspect `response.ok` and `response.status`.

Forgetting the second `await` leaves `data` as a promise, not parsed JSON.
Forgetting to await an async function's result means the caller receives a
promise rather than the eventual value.

See the [Promises study guide](./oral-exams/ORAL_EXAM_001_STUDY_PROMISES.md).

## 11. CORS and browser origins

An **origin** is the combination of scheme, host, and port. For example,
`http://localhost:5500` and `http://localhost:8000` are different origins
because the ports differ. The path does not determine the origin.

Browsers restrict a page from reading responses from another origin unless
the server grants permission with **CORS** (Cross-Origin Resource Sharing)
response headers. The key distinction is:

> **The server decides; the browser enforces.**

CORS is a browser rule, not API authentication. `curl` and server-side Python
clients do not enforce it. A simple cross-origin GET can reach and run on the
server even if the browser later blocks the page from reading its response.
Some requests, such as JSON POST requests with non-simple headers, first cause
the browser to send an `OPTIONS` **preflight**. If the preflight is rejected,
the browser does not send the actual request.

When CORS blocks a response, browser JavaScript gets no readable `Response`,
so `fetch()` rejects. That differs from an HTTP 404, where a response exists
and `response.ok` is false. In a real deployment, allow only the origins the
app needs instead of using a permissive wildcard.

See the [CORS study guide](./oral-exams/ORAL_EXAM_001_STUDY_CORS.md).

## 12. State, storage, and testing

### State and persistence

- **In-memory state** lives in a running process. Restarting the process
  clears it.
- **File state** (such as JSON files) survives a process restart, but it is
  not a substitute for a database in a concurrent production system.
- **Browser `localStorage`** persists across tabs and browser restarts until
  cleared.
- **Browser `sessionStorage`** is scoped to the tab/session and is cleared
  when that tab's session ends.
- **Docker container files** normally disappear when the container is
  deleted; a Docker **volume** stores data outside the container.

Be careful with shared references in Python and JavaScript. Assigning a list
or object to another variable usually gives another reference to the same
mutable object, not an independent copy. If each player needs separate game
state, create a separate state object instead of mutating shared starting
data.

### Tests

- Python projects use `pytest`. FastAPI's `TestClient` can call the app
  directly in-process; Uvicorn does not need to be running for those tests.
- Node projects use the scripts in `package.json`, for example `npm test`.
- **Unit tests** isolate a component (often mocking a dependency).
- **Integration tests** check components working together, sometimes by
  sending real HTTP requests to another running service.
- Run the focused test first, then the whole project suite when appropriate.
  Keep tests deterministic by resetting mutable state between tests.

Useful pytest forms:

```bash
pytest                     # all tests in the current project
pytest -q                  # quieter output
pytest -v                  # verbose test names
pytest -k test_name        # tests whose names match an expression
pytest path/to/test_file.py
```

## 13. Authentication and authorization

- **Authentication** answers: *Who are you?* A username/password login is one
  way to establish identity.
- **Authorization** answers: *Are you allowed to do this?* A server must
  check that a user is allowed to access the particular resource requested.

### Passwords

Do not store plaintext passwords. The course's Node backend stores passwords
using **bcrypt**, which uses a random **salt** and a deliberately expensive
cost factor. A login compares the entered password with the stored hash; the
server does not decrypt or recover the original password. A regular fast hash
such as SHA-256 by itself is not a suitable password-storage method.

Login errors should not reveal whether the username or password was the
incorrect part. Registration should also avoid returning password data.

### Tokens and JWTs

After a successful login, the server issues a **token**. The client sends it
on later protected requests, usually in:

```text
Authorization: Bearer <token>
```

A **JWT** has three dot-separated pieces: header, payload, and signature. Its
payload can contain claims such as a username and expiry. The header and
payload are Base64URL-encoded, **not encrypted**; anyone who has the token can
read them. The signature lets a server detect changes and verify that the
token was signed with the expected secret. Never put passwords or other
secrets in a JWT payload.

Authentication is not sufficient by itself. A protected route should check
both that the token is genuine and unexpired and that the identity in the
token matches the resource being accessed. Do not trust a username from the
URL or body as proof of identity.

In this course's game:

1. Node handles account registration and login and issues the JWT.
2. Node checks tokens on saved-game routes.
3. FastAPI independently checks the same JWT on player-specific game routes.
4. Both services need the same `JWT_SECRET` to verify the shared HS256 token.
   The secret belongs in each service's untracked `.env`, never in source
   control, an image, or a public message. Commit a placeholder `.env.example`
   instead.
5. In the game UI, the browser stores the token and username in
   `sessionStorage` for the current tab session and sends the token with
   protected requests. Logging out clears the browser's copy; a stateless JWT
   otherwise remains valid until expiry.

Status codes can vary by design: `401` commonly means missing/invalid
credentials; `403` means authenticated but not allowed. The class project
sometimes uses `401` for both cases to keep the example simple.

### Limits to remember

The tutorials are learning examples, not a complete production auth design.
Tokens in browser storage can be read by scripts running on the page; bearer
tokens must be kept private. Plain HTTP does not encrypt credentials or
tokens, so production uses HTTPS. A shared signing secret must be protected
because any service holding it can sign tokens too. The tutorials discuss
these limitations and alternatives in more detail.

See [Authentication Tutorial](./authentication/AUTHENTICATION.md) and
[FastAPI Authorization Tutorial](./authentication/FASTAPI_AUTHORIZATION.md).

## 14. How the course's servers fit together

There are **two different multi-server examples** in the class materials:

### Pizza-shop exercise: one server calls another

The outside client calls the Node.js **Front Counter** on port 3000. Node
calls the FastAPI **Kitchen** on port 8000, then translates the Kitchen's
response for the client. Node is both a server (to the customer) and a client
(to FastAPI). It must handle a successful reply, an error response, and an
unreachable Kitchen. See
[Simple Two-Server Communication](./simple-two-server-communication/README.md).

### Text-adventure game: browser calls both servers

The browser calls Node on port **3000** for registration, login, and saved-game
snapshots; it calls FastAPI on port **8000** for the live game. The browser—not
Node—is the client to both services. They do not call each other in this
design. Node issues a JWT; FastAPI checks it using the shared `JWT_SECRET`.
Both services must have the same secret in their untracked `.env` files.

In server mode, the UI stores the logged-in username and token in
`sessionStorage` and sends `Authorization: Bearer <token>` with FastAPI
player-specific requests and Node saved-game requests. An authorization `401`
returns the player to the login screen; a login `401` instead means the
credentials were rejected. Mock mode skips login and Node requests.

The UI saves a snapshot to Node after a successful move to another room and
after a fight ends. It reads the live state from FastAPI, converts it to the
Node save format, and sends it to Node. **Those Node snapshots are not restored
into the live game:** login resumes the FastAPI session. FastAPI keeps game
state in memory, so restarting it can reset gameplay even though Node's saved
game file persists. See the [M8 UI and Node.js changes checklist](./requirements/text-adventure-game-ui/M8_UI_AND_NODE_CHANGES.md)
for the exact behavior and test steps.

This distinction matters: do not assume that one service calls another just
because a project contains two backends. Follow the actual request arrows in
the architecture diagram.

## 15. Docker and containers

Docker packages an application and the runtime/dependencies it needs:

- An **image** is a built, mostly read-only package.
- A **container** is a running instance of an image.
- A **Dockerfile** describes how to build the image.
- A **`.dockerignore`** file keeps files such as `.env`, tests, caches, and
  local dependency folders out of the build context/image.
- **Docker Compose** describes and starts multiple services together.
- A **volume** stores data outside a container so it can survive container
  replacement.

Common Dockerfile instructions:

| Instruction | Purpose |
|---|---|
| `FROM` | Choose a base image/runtime |
| `WORKDIR` | Set the working directory inside the image |
| `COPY` | Copy project files into the image |
| `RUN` | Run a command while building, such as installing dependencies |
| `ENV` | Set an environment variable |
| `USER` | Select the user the process runs as |
| `EXPOSE` | Document the container's listening port |
| `CMD` | Default command when a container starts |

Important container behaviors:

- `-p HOST_PORT:CONTAINER_PORT` publishes a container port on the host.
- `EXPOSE` documents a port; it does not publish it.
- A server inside a container generally needs to bind to `0.0.0.0`, not only
  `127.0.0.1`, so port forwarding can reach it.
- Pass secrets at runtime with `--env-file` or Compose `env_file`; do not bake
  `.env` into an image.
- Copy dependency manifests before application code when practical. Docker can
  then reuse the slower dependency-install layer when only code changes.
- Containers are replaceable. Persist important data in a volume or external
  storage, not only in the container's writable filesystem.
- `docker compose down` removes the containers but normally preserves named
  volumes. `docker compose down -v` also removes the volumes and their data.

The Docker lesson packages the FastAPI and Node backends locally and starts
them with Compose. This is a step toward cloud deployment; running Docker
locally is not itself an AWS deployment. See
[Containers Tutorial](./cloud/CONTAINERS.md).

## 16. Practical security and reliability habits

- Validate every request body, path value, and query parameter before using it.
- Return the right HTTP status and a useful, consistent error shape.
- Check all relevant conditions before mutating data; rejected operations
  should not leave partial changes.
- Do not return passwords, password hashes, secrets, or irrelevant private
  fields in API responses.
- Keep secrets out of Git and Docker images. Check `git status` before
  committing; `.env` should not appear.
- A JWT is readable, not encrypted. Never put private data in its payload.
- Check token identity against the requested resource on every protected
  operation.
- Treat browser storage as accessible to page JavaScript. Keep tokens out of
  logs, screenshots, shared terminals, and URLs.
- CORS is not authentication and does not stop `curl` or other non-browser
  clients from calling a server.
- Make dependencies and data persistence explicit. An in-memory variable,
  JSON file, container filesystem, and Docker volume have different lifetimes.

## 17. Terminal command reference

Commands below assume you have changed into the indicated project folder.
Substitute the environment name, paths, usernames, and ports for your project.

### Environment setup

```bash
conda env create -f environment.yml
conda activate ENVIRONMENT_NAME
conda env list
conda env update -f environment.yml --prune
conda deactivate

# Alternative Python venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install fastapi "uvicorn[standard]" pytest httpx
```

### Run and test servers

```bash
# FastAPI app with app/main.py
uvicorn app.main:app --reload

# Game FastAPI app when main.py is in the current directory
uvicorn main:app --reload

# Try FastAPI's interactive docs
open http://127.0.0.1:8000/docs

# Python tests
pytest
pytest -v
pytest -k test_name

# Node project
npm install
npm start
npm test
```

`open` is a macOS command. Otherwise, paste the URL into a browser.

### Inspect an HTTP response with curl

```bash
curl http://localhost:8000/
curl -i http://localhost:8000/                    # include status and headers
curl -v http://localhost:3000/                    # show request/response details

# POST a JSON body
curl -X POST http://localhost:8000/add-student \
  -H "Content-Type: application/json" \
  -d '{"name":"Sally","major":"Computer Science"}'
```

For PowerShell, use `curl.exe` if needed and escape the inner JSON quotes:

```powershell
curl.exe -X POST http://localhost:8000/add-student -H "Content-Type: application/json" -d "{\"name\":\"Sally\",\"major\":\"Computer Science\"}"
```

### Authentication requests

Example request shapes (use only your own local class server and test
accounts):

```bash
# Register, then log in; the login response contains a token
curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"YOUR_USERNAME","password":"YOUR_TEST_PASSWORD","email":"you@example.test"}'

curl -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"YOUR_USERNAME","password":"YOUR_TEST_PASSWORD"}'

# Replace the placeholder with the token from your own login response
TOKEN="paste-your-own-local-test-token"

# Example protected request
curl http://localhost:3000/api/sessions/YOUR_USERNAME \
  -H "Authorization: Bearer $TOKEN"

# FastAPI player request: use the same token from the Node login
curl -i http://localhost:8000/api/game/session/YOUR_USERNAME \
  -H "Authorization: Bearer $TOKEN"
```

Never save the token in a committed file or share it. A shell variable lasts
only in that terminal session.

For the text-adventure game, a `401` from either protected service usually
means the token is missing, expired, or belongs to a different username than
the one in the URL. If `curl` reports that it could not connect (often shown
as status `000` by tools that display HTTP status codes), that service did not
return an HTTP response; check that it is running on the expected port before
debugging the token.

### Docker

Run these from the project folder that contains `compose.yaml`, unless noted:

```bash
docker --version
docker version
docker run --rm hello-world
docker pull python:3.12-slim
docker pull node:24-slim

# Build an image from the current folder (the final dot is important)
docker build -t IMAGE_NAME .

# Run a single container; host port is on the left
docker run --rm -p 8000:8000 --env-file .env --name fastapi IMAGE_NAME

# Start both Compose services and rebuild changed images
docker compose up --build

# Stop Compose with Ctrl+C, then remove its containers
docker compose down
```

Inspection and lifecycle commands:

```bash
docker ps                    # running containers
docker ps -a                 # all containers
docker images                # images
docker logs CONTAINER_NAME   # container output
docker stop CONTAINER_NAME   # stop one running container
docker volume ls             # volumes
docker compose logs node     # logs for one Compose service
```

### Git safety check

```bash
git status
git diff
```

Before committing, confirm that only intended files are staged and that no
`.env` or other secret file is included.

## 18. Debugging checklist

When something fails, check in this order:

1. **Directory and environment:** Are you in the right project folder? Is its
   Conda environment or `.venv` active? Do `python`, `node`, `uvicorn`, and
   `pytest` resolve from that environment?
2. **Process and port:** Is the correct server running? Is it listening on the
   port in the URL? Did the other server stop with an error? Is a port already
   in use?
3. **Request:** Is the method and path correct? Do path parameter names and
   body field names match what the route expects? Is JSON valid?
4. **Status and body:** Use `curl -i`, `/docs`, or the browser Network tab.
   Distinguish a 4xx/5xx response from no response at all.
5. **Browser-only issue:** Check the Console for CORS messages; check the
   Network tab for `OPTIONS` preflights, request headers, payload, status, and
   response.
6. **Async code:** Did you await both `fetch()` and `response.json()`? Did you
   check `response.ok` after parsing the response?
7. **Authentication:** Is the header exactly `Authorization: Bearer <token>`?
   Is the token unexpired? Does its username match the username in the path?
   Do the services have the exact same `JWT_SECRET`?
8. **Docker:** Is Docker Desktop running? Are host ports free? Is `.env`
   passed at runtime? Is FastAPI listening on `0.0.0.0` in the container?
   Does Compose need `--build` after a code change?
9. **Persistence:** Is the data in memory, a file, or a volume? Was the
   process/container restarted or replaced?

## 19. Quick vocabulary

| Term | Short definition |
|---|---|
| API | The interface of requests a server accepts |
| Client / server | A requester / a program that handles requests |
| DOM | The browser's object tree representation of the page |
| Endpoint / route | A method-and-path combination handled by a server |
| HTTP | The request/response protocol used by clients and servers |
| JSON | A text format for exchanging structured data |
| Middleware | Shared code that runs around requests before/after route logic |
| Origin | Scheme + host + port of a web page |
| Promise | A future value that becomes fulfilled or rejected |
| JWT | A signed token with encoded header and payload plus a signature |
| Authentication | Proving identity |
| Authorization | Checking what an identity may access |
| CORS | Server-granted permission for browser pages to read cross-origin responses |
| Image / container | A package to run / a running instance of that package |
| Volume | Docker-managed storage that survives container replacement |
| Environment variable | A setting supplied to a process from outside its source code |

## 20. More class materials

Use these for detailed explanations, examples, and exercises:

- [General JSON and API Routes Guide](./route-and-json-guide.md)
- [In-Class JSON Routes Lab](./json-routes-lab/README.md)
- [Basic FastAPI Server](./basic-fast-api-server/README.md)
- [Basic Node.js Server](./basic-nodejs-server/README.md)
- [Dynamic HTML Tutorial](./dynamic-html-tutorial/README.md)
- [Fetch Integration Tutorial](./requirements/text-adventure-game-ui/integration-tutorial/README.md)
- [Game UI and API Integration Guide](./requirements/text-adventure-game-ui/ui/README.md)
- [Simple Two-Server Communication](./simple-two-server-communication/README.md)
- [Authentication Tutorial](./authentication/AUTHENTICATION.md)
- [FastAPI Authorization Tutorial](./authentication/FASTAPI_AUTHORIZATION.md)
- [M8 UI and Node.js Changes Checklist](./requirements/text-adventure-game-ui/M8_UI_AND_NODE_CHANGES.md)
- [Docker Containers Tutorial](./cloud/CONTAINERS.md)
- [Oral Exam Concept Questions](./oral-exams/ORAL_EXAM_001_CONCEPT_QUESTIONS.md)
- [Status Codes Study Guide](./oral-exams/ORAL_EXAM_001_STUDY_STATUS_CODES.md)
- [Promises Study Guide](./oral-exams/ORAL_EXAM_001_STUDY_PROMISES.md)
- [CORS Study Guide](./oral-exams/ORAL_EXAM_001_STUDY_CORS.md)
- [Course project requirements and architecture](./requirements/text-adventure-game-ui/PRD.md)
