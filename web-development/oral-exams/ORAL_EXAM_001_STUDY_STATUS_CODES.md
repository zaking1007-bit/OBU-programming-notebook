# CIS 2623 Oral Exam 001 Study Guide: HTTP Status Codes

This guide explains the status codes that come up in the concept questions: **200, 201, 400, 404, 405, 422 and 500**. It's the background for **B2**, **B4**, **B9** and **B12** on the back end, and **F2**, **F5**, **F8** and **F12** on the front end. Every response body shown here was checked by running it against FastAPI.

By the end you should be able to say, for each code:

1. what it **means**;
2. **who sends it**: your route code, or FastAPI on its own;
3. **what the body looks like**;
4. what **`response.ok`** is for it in the browser;

and, for a given request, **work out which code comes back**.

---

## 1. What a status code is

Every HTTP response starts with a **status line**: a three-digit number and a short phrase.

```
HTTP/1.1 404 Not Found
content-type: application/json

{"detail":"Landmark gym not found"}
```

The status code is the server's one-number summary of what happened. A client can tell success from failure **from the status alone**, without reading the body. That's the whole point of status codes, and it's why sending the right one matters.

The first digit tells you the family:

| Family | Meaning | Codes in this course |
| --- | --- | --- |
| **2xx** | **Success**: the request worked | 200, 201 |
| **4xx** | **Client error**: the request was wrong, and sending it again unchanged won't help | 400, 404, 405, 422 |
| **5xx** | **Server error**: the request may have been fine, but the server broke | 500 |

A simple way to remember 4xx vs. 5xx: **4xx means "the problem is with the request." 5xx means "the problem is on the server."** A 4xx doesn't always mean the user did something wrong (a player can ask for a room that was just removed), and a 5xx isn't always a code bug (a real server can be overloaded, or a service it depends on can be down). In this course's servers, though, a 500 almost always means your code crashed.

### Seeing the status code

The status isn't part of the JSON body, so you have to look for it:

- **`curl -i`**: the `-i` prints the status line and headers before the body. Plain `curl` shows only the body.
- **`/docs`**: after **Execute**, the "Server response" section shows **Code**.
- **The uvicorn terminal**: every request gets a line ending in the status, for example
  `INFO:     127.0.0.1:52144 - "POST /api/points/freshman HTTP/1.1" 200 OK`
- **The browser's Network tab**: the **Status** column, and **Headers → Status Code**.
- **In JavaScript**: `response.status` (the number) and `response.ok` (Section 10).

### A trap: a `"status"` field in the body is not the status code

The Basic FastAPI Server's early routes return bodies like this:

```python
return {"status": 200, "message": "Could not find the student"}
```

That `"status": 200` is **just a piece of data in the body**. It has no effect on the real status code. FastAPI sends 200 here because the function *returned normally*. If the body said `"status": 404`, the real status would *still* be 200. The real status code is set only by the decorator's `status_code=`, by `raise HTTPException(...)`, or by FastAPI itself.

---

## 2. The codes at a glance

| Code | Name | Means | Usually sent by | Body (FastAPI) | `response.ok` |
| --- | --- | --- | --- | --- | --- |
| **200** | OK | It worked | **FastAPI**, whenever your route returns normally | whatever your route returned, as JSON | `true` |
| **201** | Created | It worked, and something new was created | **Your route**, with `status_code=201` in the decorator | whatever your route returned | `true` |
| **400** | Bad Request | I understood the request, but I refuse it: the data breaks a rule | **Your route**: `raise HTTPException(status_code=400, ...)` | `{"detail": "your message"}` | `false` |
| **404** | Not Found | The thing you asked for doesn't exist | **Your route** (`HTTPException`) for a missing player, landmark, etc. **FastAPI** when no route matches the URL | `{"detail": "your message"}` or `{"detail": "Not Found"}` | `false` |
| **405** | Method Not Allowed | That URL exists, but not with that method | **FastAPI** | `{"detail": "Method Not Allowed"}` | `false` |
| **422** | Unprocessable Entity | FastAPI couldn't read the request in the shape the route declared | **FastAPI**, *before* your function runs | `{"detail": [ ...a list of problems... ]}` | `false` |
| **500** | Internal Server Error | The server crashed while handling the request | **FastAPI/uvicorn**, when your code raises an exception nobody catches | plain text `Internal Server Error` (not JSON) | `false` |

The sections below go through each one.

---

## 3. 200 OK

**Means:** the request worked.

**Who sends it:** FastAPI, automatically. **Any time your route function returns normally**, the status is 200 (unless the decorator says otherwise). You don't write anything to get it.

```python
@app.get("/api/players/{username}")
def get_player(username: str):
    return player_info(username)       # returns normally → 200
```

**The B2 follow-up trap.** Because a normal return always means 200, this route sends **200** for a missing student:

```python
@app.get("/students/{name}")
def get_student(name: str):
    for student in roster:
        if student["name"] == name:
            return student
    return {"message": "Could not find the student"}   # still a normal return → 200
```

The message *says* "not found," but the **status** says "success." A front end checking `response.ok` would think it got a student and try to show `data.major`, which is `undefined`. The right status is **404**, sent by raising:

```python
    raise HTTPException(status_code=404, detail=f"No student named '{name}'")
```

> **Rule:** returning **always** means success. To send an error status, **raise** `HTTPException`.

---

## 4. 201 Created

**Means:** the request worked **and created something new**: a new student, a new player, a new record.

**Who sends it:** your route, by **declaring it in the decorator**. From the Basic FastAPI Server:

```python
@app.post("/add-student", status_code=201)
def add_student(student: dict):
    ...
    return {"added": student, "roster_size": len(student_roster["student_list"])}
```

When `add_student` returns normally, FastAPI sends **201** instead of 200. Errors raised inside the route (such as its 400) still use their own status.

Things to know:

- 201 is still a **success**: `response.ok` is `true`. A front end that checks `response.status === 200` treats it as a failure (Section 10). This is concept question F5.
- `status_code=201` goes in the **decorator**, not in the returned dictionary and not in an `HTTPException`.
- Use 201 for "created something new." A route that changes something that already exists (moving a player, adding points) sends a plain 200.

---

## 5. 400 Bad Request

**Means:** the server **understood** the request, but the request **breaks a rule**, so the server refuses it. The data was readable; it just wasn't acceptable.

**Who sends it:** **your code**. FastAPI never decides on its own that a move is illegal or a count is the wrong type; only your route knows the rules.

```python
raise HTTPException(status_code=400, detail="'count' must be a whole number")
```

The client receives:

```
HTTP/1.1 400 Bad Request
content-type: application/json

{"detail":"'count' must be a whole number"}
```

Examples from the course:

| Request | Why 400 |
| --- | --- |
| `{"count": "2"}` to the badge route (B9) | `"2"` is a string, not a whole number |
| A body missing `destinationNode` (B12, through `require_string`) | a required field is missing |
| A move to a room that isn't adjacent (B12) | the move breaks the game's rules |
| A move while in combat (B12) | the move breaks the game's rules |
| Collecting an item that isn't in the room (B11) | the request asks for something impossible |
| `{"name": "Sam"}` with no `"major"` to `add_student` | a required field is missing |

**What happens to the data:** a well-written route checks *everything* first and raises **before** it changes anything, so a 400 means **nothing changed**. That's the point of B11's two loops: check all items, *then* collect.

---

## 6. 404 Not Found

**Means:** the thing the request names **doesn't exist**.

**Who sends it: two different senders**, and you should be able to tell them apart.

**(a) Your code**, when the URL is fine but the *thing* it names doesn't exist: an unknown player, landmark or student.

```python
if destination_id not in landmarks_data:
    raise HTTPException(status_code=404, detail=f"Landmark {destination_id} not found")
```

Body: **`{"detail": "Landmark gym not found"}`**, your own message.

**(b) FastAPI itself**, when **no route matches the URL at all**, such as a typo in the path or a missing path segment. Your function never runs.

Body: **`{"detail": "Not Found"}`**, FastAPI's generic message.

So the body tells you which happened: a **specific message** means your route ran and raised; the bare **`"Not Found"`** means no route matched.

### A path trap (B1 follow-up)

```python
@app.get("/time/{tz_name}")
```

A plain `{tz_name}` matches **one path segment**, so it can't contain a `/`. `GET /time/America/New_York` has an extra segment, so no route matches, and FastAPI sends **404 `{"detail": "Not Found"}`** without running the function. Declaring `{tz_name:path}` lets the parameter include slashes. The same thing happens when a username containing `/` goes into a URL without `encodeURIComponent()` (F6).

---

## 7. 405 Method Not Allowed

**Means:** the URL matches a route, but **not with this method**. For example, a page sends a GET to a route declared with `@app.post`.

**Who sends it:** FastAPI. Your function never runs.

Body: **`{"detail": "Method Not Allowed"}`**. The response also includes an `allow` header listing the methods that *would* work, such as `allow: POST`.

When you'll see it:

- `fetch(url)` with **no options sends a GET**. If the route is a POST, you get 405. You forgot `method: "POST"` (F3, F8).
- A typo in the decorator, such as `@app.get` where you meant `@app.put`.

Compare with 404: **404** means "nothing lives at this URL." **405** means "something lives at this URL, but it doesn't answer this method."

---

## 8. 422 Unprocessable Entity

**Means:** FastAPI **couldn't turn the request into the arguments your function declared**. The request doesn't fit the route's *shape*.

**Who sends it:** **FastAPI, before your function runs.** Your code never sees the request. That's the key difference from 400.

FastAPI reads every parameter of your function from the path, the query string or the body (B6). If any one can't be filled in correctly, it answers 422. Common causes, with the bodies FastAPI really sends:

| What went wrong | Example | `detail` says (shortened) |
| --- | --- | --- |
| The route expects a body, and there isn't one | POST to a `request: dict = Body(...)` route with no body | `"loc": ["body"], "msg": "Field required"` |
| The body isn't valid JSON | sending `[object Object]`, or `hi` | `"msg": "JSON decode error"` |
| The body is JSON, but the wrong kind | sending `[1, 2]` or `"raley_chapel"` where a `dict` is expected | `"msg": "Input should be a valid dictionary"` |
| A typed path parameter can't be converted | `GET /g/abc` for `def g(n: int)` | `"loc": ["path", "n"], "msg": "Input should be a valid integer, ..."` |
| A plain parameter that isn't in the path is missing from the query string | `destinationNode: str` with no `?destinationNode=` (B6 follow-up) | `"loc": ["query", "destinationNode"], "msg": "Field required"` |

A full 422 body looks like this:

```json
{
  "detail": [
    {
      "type": "missing",
      "loc": ["body"],
      "msg": "Field required",
      "input": null
    }
  ]
}
```

Notice that **`detail` is a list of objects**, not a string as in your own `HTTPException`s. `"loc"` ("location") tells you *where* FastAPI was looking: `"body"`, `"path"` or `"query"`. That's why the UI guide's `request()` helper has a fallback for a `detail` that isn't a string.

### 400 or 422?

Ask: **"Did my function run?"**

| | 400 | 422 |
| --- | --- | --- |
| Who decides | **your code** | **FastAPI** |
| When | inside your function, after it starts | before your function runs |
| The request was... | readable, but against the rules | not readable in the declared shape |
| Example | `{"count": "2"}`: a valid dict, but your code wants an int | no body at all, or a list where a dict is declared |
| `detail` | your string | a list of problems |

Note what a `dict` body **doesn't** check: `request: dict = Body(...)` tells FastAPI only "the body must be a JSON object." It doesn't know which **keys** you need or what **types** their values should be. So `{"destination": "x"}` (wrong key) and `{"count": "2"}` (wrong type) both pass FastAPI's check and reach your function. Catching those is **your** job, with a 400. If your code doesn't catch them, you get a 500 (next section).

When does a POST with **no body** *not* get a 422? When the route has **no body parameter** at all, like `def start_combat(username: str):`. FastAPI doesn't look for a body it wasn't asked for (F11 follow-up).

---

## 9. 500 Internal Server Error

**Means:** your code **crashed**: it raised an exception that nothing caught.

**Who sends it:** FastAPI and uvicorn, automatically. (A server *can* send 500 on purpose, but you won't in this course.)

```python
destination = request["destinationNode"]    # KeyError if the key is missing!
```

If the client sends `{"destination": "raley_chapel"}`, this line raises `KeyError`. Nothing catches it, so (B4 follow-up):

- the client gets **500**;
- the body is the **plain text** `Internal Server Error`, **not JSON** and not a `{"detail": ...}` object (that's FastAPI's default; a server can be set up to send something else, but ours aren't);
- the **uvicorn terminal** shows the full traceback, with the line that crashed. That's where you look to debug a 500.

Because the body isn't JSON, `await response.json()` in the browser **throws** a parse error. The UI guide's helper protects against that with `.catch(() => ({}))`.

**A 500 like this one is a bug in the server.** Bad input from a client should get a 4xx that explains what's wrong, not a crash. The fix for the example: use `request.get("destinationNode")` and raise a 400 when it's `None`, which is what `require_string` does.

Other common causes: `None["hp"]` (`TypeError`), a dictionary lookup with a missing key, `int("abc")` (`ValueError`), dividing by zero.

---

## 10. Status codes in the browser: `response.ok`

In JavaScript, every `Response` has:

- **`response.status`**: the number, such as `201`;
- **`response.ok`**: `true` if the status is **200 through 299**, otherwise `false`.

| Status | `response.ok` |
| --- | --- |
| 200 | `true` |
| 201 | `true` |
| 204 (No Content) | `true` |
| 400 | `false` |
| 404 | `false` |
| 405 | `false` |
| 422 | `false` |
| 500 | `false` |

### `response.ok` vs. `response.status === 200` (F5)

`response.ok` accepts **every** success. `=== 200` accepts **only** 200. They disagree for **201** (and 204, and the rest of 2xx).

Here's why it matters: a page sends a POST to `add_student`, the server adds the student and answers **201**, but the page checks `response.status === 200` and shows "Error." **The server already made the change.** The user, seeing an error, clicks again, and the student is added **a second time**. Checking `response.ok` avoids this.

### Status codes don't make `fetch()` throw (F2)

In this course, `fetch()` throws only when there's **no response the page can read**: the server is off, the address or port is wrong, or CORS blocked the response. **Every** status code, even 404 or 500, is a response, so `fetch()` returns it normally. Your code must check `response.ok` itself.

### Status 0 in `request()` (F12)

The `request()` helper throws `ApiError(0, "Can't reach the server ...")` when `fetch()` throws. **0 isn't a real HTTP status code.** The helper uses it to mean "no response arrived, so there's no status." Real responses get `ApiError(response.status, data.detail)`, such as `ApiError(404, "Landmark gym not found")`.

---

## 11. Working out which code comes back

For a trace question, go through the request in the order the server handles it, and **stop at the first thing that fails**:

1. **Does a route match the URL?** No → **404** `{"detail": "Not Found"}` (FastAPI).
2. **Does that route accept this method?** No → **405** (FastAPI).
3. **Can FastAPI fill in every parameter?** (types in the path, a body that's a JSON object if one is required, query parameters present) No → **422** (FastAPI). *Your function hasn't started.*
4. **Now your function runs, top to bottom.** The **first** `raise HTTPException` it reaches decides the status: often **404** for a missing thing, **400** for a broken rule. **The order of the checks in your code matters.**
5. **Does any line crash?** → **500**.
6. **The function returns** → **200**, or whatever the decorator's `status_code=` says, such as **201**.

### Example: B12's move route

The route's checks, in order: the field is present (400) → the landmark exists (404) → not in combat (400) → the room is adjacent (400).

A player **in combat** asks to move to **`gym`**, which doesn't exist. Two checks would fail: "not in combat" and "landmark exists." The **landmark check comes first** in the code, so the answer is **404**, not 400. The combat check never runs.

### Example: B9's badge route

```python
@app.post("/api/badges/{username}")
def add_badges(username: str, request: dict = Body(...)):
    if username not in badges:
        raise HTTPException(status_code=404, detail=f"No player named '{username}'")
    count = request.get("count", 1)
    if not isinstance(count, int):
        raise HTTPException(status_code=400, detail="'count' must be a whole number")
    badges[username] += count
    return {"username": username, "badges": badges[username]}
```

| Request | Step that decides | Status |
| --- | --- | --- |
| `GET /api/badges/ana` | 2: the route is POST only | **405** |
| `POST /api/badges/ana` with no body | 3: a body is required | **422** |
| `POST /api/badges/ana` with `[4]` | 3: the body isn't a JSON object | **422** |
| `POST /api/badges/cy` with `{"count": 2}` | 4: no player `cy` | **404** |
| `POST /api/badges/cy` with `{"count": "2"}` | 4: the player check comes **first** | **404** |
| `POST /api/badges/ana` with `{"count": "2"}` | 4: the type check | **400** |
| `POST /api/badges/ana` with `{"count": 4}` | 6: returns normally | **200** |
| `POST /api/badges/ana` with `{"count": true}` | 6: `True` is an `int` in Python, so it passes | **200** (adds 1) |
| `POST /api/badge/ana` (a typo in the path) | 1: no route matches | **404** `"Not Found"` |

---

## 12. Common mistakes in oral exam answers

| What students say | What's wrong with it |
| --- | --- |
| "Returning `{"error": "not found"}` sends a 404." | A normal return is **always 200** (or the decorator's code). Errors must be **raised**. |
| "Putting `"status": 404` in the dictionary sets the status." | That's just body data. The real status is set by the decorator, `HTTPException`, or FastAPI. |
| "FastAPI sends 400 when a field is missing." | FastAPI only checks the shape you declared. With `dict = Body(...)`, a missing **key** reaches your code; **you** send the 400. FastAPI sends **422** when the body itself is missing or isn't an object. |
| "422 and 400 are the same thing." | **422** is FastAPI, before your function runs. **400** is your code, after it starts. |
| "A missing key gives a 400." | Only if your code checks for it. `request["key"]` with a missing key crashes, and that's a **500**. |
| "A 500 body is `{"detail": "Internal Server Error"}`." | It's **plain text**, not JSON. |
| "201 is an error because it's not 200." | 201 is success. `response.ok` is `true`. |
| "404 always means my route said not found." | Also sent by FastAPI when **no route matches**; the body is then just `"Not Found"`. |

---

## 13. Check yourself

**1.** For each, give the status and who sends it: (a) your route returns `{"ok": True}`; (b) the client sends a GET to a route declared `@app.put`; (c) your route runs `int("abc")`; (d) your route raises `HTTPException(status_code=400, detail="Too many items")`.

<details><summary>Answer</summary>

(a) 200, FastAPI (a normal return). (b) 405, FastAPI. (c) 500, FastAPI/uvicorn (an uncaught `ValueError`); the body is plain text. (d) 400, your code; the body is `{"detail": "Too many items"}`.
</details>

**2.** A route is declared `@app.post("/api/items/use/{username}")` with `request: dict = Body(...)`. What status does each request get, before any of your checks run? (a) a POST with the body `{"itemId": "gc_burger"}`; (b) a POST with no body; (c) a POST with the body `"gc_burger"`.

<details><summary>Answer</summary>

(a) FastAPI lets it through, so your function decides. (b) 422, "Field required." (c) 422, "Input should be a valid dictionary": `"gc_burger"` is valid JSON, but it's a string, not an object.
</details>

**3.** How do you make a route send 201 instead of 200? How do you make it send 400?

<details><summary>Answer</summary>

201: put `status_code=201` in the decorator, such as `@app.post("/add-student", status_code=201)`. 400: `raise HTTPException(status_code=400, detail="...")` inside the function.
</details>

**4.** Your page gets a 404. How can you tell, from the body, whether your route raised it or no route matched?

<details><summary>Answer</summary>

If your route raised it, the `detail` is your own message, such as `"Landmark gym not found"`. If no route matched, it's FastAPI's generic `{"detail": "Not Found"}`. Check the URL in the Network tab's Headers for a typo or an unencoded `/`.
</details>

**5.** Which of these have `response.ok` set to `true`: 200, 201, 204, 400, 404, 422, 500? For which of them does `fetch()` throw?

<details><summary>Answer</summary>

`true` for 200, 201 and 204. `fetch()` throws for **none** of them: each is a response. `fetch()` throws only when no response arrives.
</details>

**6.** A client sends `{"points": 5}` to a route that does `destination = request["destinationNode"]`. What status and body come back? How would you fix the route so the client gets a helpful answer?

<details><summary>Answer</summary>

500, with the plain-text body `Internal Server Error`. `request["destinationNode"]` raises `KeyError`. Fix: `destination = request.get("destinationNode")`, then `if destination is None: raise HTTPException(status_code=400, detail="'destinationNode' is required")`.
</details>

---

## One-paragraph summary

The status code is the server's one-number summary: **2xx** success, **4xx** a problem with the request, **5xx** a problem on the server. **200** is FastAPI's default for any normal return; **201** says something was created, and you get it with `status_code=201` in the decorator. **400** and route-level **404** are *your* decisions, sent with `raise HTTPException(...)`, and their body is `{"detail": "your message"}`. FastAPI sends **404 `"Not Found"`** when no route matches, **405** when the method is wrong, and **422** when it can't fill in your function's parameters, all *before* your function runs. **500** means your code crashed, and its body is plain text. Returning always means success; to send an error, raise. In the browser, `response.ok` is `true` for every 2xx, and `fetch()` doesn't throw for any status: it throws only when no response arrives.
