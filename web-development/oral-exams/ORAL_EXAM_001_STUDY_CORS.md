# CIS 2623 Oral Exam 001 Study Guide: Origins and CORS

This guide explains the ideas behind concept question **F4** and the CORS parts of **F2** and **F7**. Read it with the tutorial open: [Tutorial, Step 1](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-1-a-request-by-hand-in-the-console) ("Why does this work from a page on your disk?") and [UI §7, "Common problems"](../requirements/text-adventure-game-ui/ui/README.md#common-problems).

By the end you should be able to say, in your own words:

1. what an **origin** is, and decide whether two addresses have the same origin;
2. what **CORS** is, and why browsers have it;
3. **who decides** whether a cross-origin request is allowed (the server) and **who enforces** it (the browser);
4. what your page sees when CORS **blocks** a request, and why `fetch()` throws instead of returning a response.

---

## 1. What is an origin?

An **origin** is three parts of a URL taken together:

| Part | Example | Notes |
| --- | --- | --- |
| **Scheme** | `http`, `https`, `file` | the part before `://` |
| **Host** | `localhost`, `127.0.0.1`, `okbu.edu` | the name of the computer |
| **Port** | `8000`, `8001`, `5500` | if it's left out, `http` means 80 and `https` means 443 |

Two URLs have the **same origin** only if **all three** parts match. The path (`/api/players`), the query string (`?x=1`) and the fragment (`#top`) don't count.

### Practice: same origin or not?

| Page address | Request address | Same origin? | Why |
| --- | --- | --- | --- |
| `http://localhost:8000/docs` | `http://localhost:8000/api/items` | **Yes** | same scheme, host and port; only the path differs |
| `http://localhost:5500/index.html` | `http://localhost:8000/api/items` | **No** | different port |
| `http://localhost:8000/` | `http://127.0.0.1:8000/` | **No** | different host *names*, even though they reach the same computer |
| `http://localhost:8000/` | `https://localhost:8000/` | **No** | different scheme |
| `file:///Users/you/ui/index.html` | `http://localhost:8001/api/players` | **No** | a `file://` page has no host or port at all; the browser gives it the special origin `null` |

The last row is the situation in the tutorial and in your game UI: you double-click `index.html`, the browser opens it as a `file://` page, and the page sends `fetch()` requests to uvicorn at `http://localhost:8000` (game) or `http://localhost:8001` (tutorial). **Every one of those requests is cross-origin.**

> **Why does `/docs` never have this problem?** The `/docs` page is served *by* your FastAPI server, at `http://localhost:8000/docs`. Its requests go to `http://localhost:8000/...`: the same origin. CORS only matters when the page and the server have different origins.

---

## 2. What is CORS, and why does it exist?

**The rule the browser follows (the "same-origin policy"):** JavaScript on a page may freely *read* responses from its **own** origin. It may read a response from a **different** origin only if that other server says it's allowed.

**CORS** (Cross-Origin Resource Sharing) is the way a server says "yes, that's allowed." It does this with extra **response headers**. The most important one is:

```
access-control-allow-origin: *
```

`*` means "any origin may read this response." A server could instead name one origin, such as `access-control-allow-origin: http://localhost:5500`.

### Why have the rule at all?

Imagine you're logged into your bank in one tab. In another tab, you open a page from `evil-site.com`. That page's JavaScript runs:

```js
fetch("https://yourbank.com/api/balance", { credentials: "include" })
```

By default, a cross-origin `fetch()` sends **no cookies**. But `credentials: "include"` asks the browser to send them, so the request can go out with your bank's login cookie. Without the same-origin policy, the evil page could then **read** the response: your balance and account numbers.

The same-origin policy stops the *reading*: the browser refuses to hand the bank's response to the evil page, because the bank never said `evil-site.com` may read it. CORS is the **controlled exception**: a way for a server to say "these other origins *are* allowed to read my responses."

Notice what this does **not** stop: the request itself may still reach the bank (Section 4). Keeping another site from *making changes* with your cookies is a different problem, called CSRF, with its own defenses. It's beyond this course.

### Key point: CORS protects the *user*, inside the *browser*

- CORS is enforced **only by browsers**. `curl`, Python's `requests`, and FastAPI's `TestClient` ignore it completely. That's why `curl http://localhost:8000/api/items` always works, with or without CORS middleware.
- So CORS is **not** a way to keep people from calling your server. Anyone can call it with `curl`. It controls which *web pages* a browser lets read your server's responses.

---

## 3. Who decides, and who enforces?

This is the heart of F4. Learn this sentence:

> **The server decides. The browser enforces.**

- **The server decides** by sending (or not sending) the `access-control-allow-origin` header in its responses.
- **The browser enforces** by checking that header before it lets the page's JavaScript see the response.
- **The page decides nothing.** There's no option you can pass to `fetch()` that makes a blocked request allowed. (`fetch()` does have a `mode` option, but setting `mode: "no-cors"` just gives you an empty, unreadable response. It doesn't get you the data.)

### How our servers decide: `CORSMiddleware`

Both the tutorial server and the game backend add FastAPI's CORS middleware. From the tutorial's [`server/main.py`](../requirements/text-adventure-game-ui/integration-tutorial/server/main.py):

```python
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Tutorial Scoreboard")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # any page, from any origin, may read the responses
    allow_methods=["*"],    # GET, POST, PUT, DELETE, ... are all allowed
    allow_headers=["*"],    # any request header, such as Content-Type, is allowed
)
```

**Middleware** is code that runs on **every** request and response, around your route functions. You don't call it yourself. `CORSMiddleware` adds the CORS headers to each response and answers the browser's "preflight" questions (Section 5) for you.

`allow_origins=["*"]` is fine for a class project running on your own laptop. A real site would list only the origins it trusts, for example `allow_origins=["https://odyssey.okbu.edu"]`.

---

## 4. Walking through one request

Here's what happens when your `file://` page runs this in the tutorial:

```js
const response = await fetch("http://localhost:8001/api/players");
```

1. The browser sends `GET /api/players` to the server. It adds a request header saying where the page came from:
   ```
   Origin: null
   ```
   (`null` is the origin of a `file://` page.)
2. FastAPI runs `get_players()` as usual. **The route doesn't know or care about CORS.**
3. On the way out, `CORSMiddleware` adds a response header:
   ```
   access-control-allow-origin: *
   ```
4. The browser receives the response and checks: "does this header allow the origin `null`?" `*` allows everyone, so **yes**.
5. The browser hands the response to your page. `fetch()`'s promise resolves, and `await` gives you `response`.

### The same request, with no CORS middleware

Steps 1 and 2 happen exactly the same way. **The server still runs the route and sends a `200` response.** But:

3. No `access-control-allow-origin` header is added.
4. The browser checks, finds no permission, and **refuses to give the response to the page**.
5. `fetch()`'s promise **rejects** with a `TypeError` ("Failed to fetch" in Chrome and Edge). Because you used `await`, that rejection becomes a **thrown error**.

The Console shows a message like this (Chrome):

```
Access to fetch at 'http://localhost:8001/api/players' from origin 'null' has been
blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the
requested resource.
TypeError: Failed to fetch
```

Notice the surprising part: **the uvicorn terminal shows `200 OK` for the request**, even though the page got an error. The server answered; the browser just wouldn't let the page read the answer.

---

## 5. Preflight requests (why you sometimes see `OPTIONS`)

For some requests, the browser **asks permission first**, before it sends the real request. This is a **preflight**: an extra request with the method `OPTIONS`.

The browser sends a preflight when the request could change something on the server in a way older websites didn't expect. For our course, the case that matters is:

> A request with the header `Content-Type: application/json`, which means **every POST or PUT that sends a JSON body**.

A plain `fetch(url)` GET with no special headers does **not** get a preflight.

Here's the exchange for `addPoints("freshman", 5)`:

```
1. Browser → server (preflight):
   OPTIONS /api/points/freshman
   Origin: null
   Access-Control-Request-Method: POST
   Access-Control-Request-Headers: content-type

2. Server → browser (CORSMiddleware answers; your route never runs):
   200 OK
   access-control-allow-origin: *
   access-control-allow-methods: DELETE, GET, HEAD, OPTIONS, PATCH, POST, PUT, ...
   access-control-allow-headers: content-type

3. Browser → server (the real request, now that it's allowed):
   POST /api/points/freshman
   Content-Type: application/json
   {"points":5}

4. Server → browser: 200 OK, with access-control-allow-origin: *, and the JSON body
```

In the uvicorn terminal you'll see **two** lines for one click: `OPTIONS ... 200` and then `POST ... 200`. In Chrome's Network tab the preflight appears as its own row (its type is `preflight`).

**Without CORS middleware**, FastAPI has no `OPTIONS` route at `/api/points/{username}`, so step 2 comes back **405 Method Not Allowed** with no CORS headers. The browser treats that as "not allowed," **never sends the POST**, and `fetch()` throws. In this case the server truly never ran your route.

So, with no CORS permission:

| Request | Does the route run on the server? | What the page gets |
| --- | --- | --- |
| A plain GET | **Yes**, and it answers 200 | `fetch()` throws |
| A POST with a JSON body | **No**: the preflight fails, and the POST is never sent | `fetch()` throws |

---

## 6. What a CORS failure looks like to your code (F4 follow-up)

> If the server didn't allow it, would `fetch()` throw, or would it return a response with `response.ok` set to `false`?

**`fetch()` throws.** Here's how to reason it out, rather than memorize it:

- `response.ok` is `false` when the page **receives** a response whose status is outside 200–299, such as 404. To check `response.ok`, the page must have a response object to look at.
- When CORS blocks a request, the browser **won't give the page the response at all**: not the status, not the headers, not the body. There's nothing to put `ok` on.
- So, to the page, a CORS block looks exactly like "the server isn't there." `fetch()` rejects, and `await` turns that into a thrown error.

This is why the course materials list the cases where `fetch()` throws as:

> the server is off, the address or port is wrong, **or CORS blocked it**.

All three mean the same thing to your page: **no response it can read**.

| What went wrong | Does `fetch()` throw? | `response.ok` | Where to look |
| --- | --- | --- | --- |
| Server not running | **Yes** | (no response) | Network tab: request failed, no status. Console: `Failed to fetch` |
| Wrong port in `API_BASE` | **Yes** | (no response) | same as above |
| CORS blocked the response | **Yes** | (no response) | Console: a message that says **"blocked by CORS policy"**. Chrome's Network tab shows **CORS error** in the Status column |
| Server answered 404 | No | `false` | Network tab: status 404, the `detail` in Response |
| Server answered 201 | No | `true` | Network tab: status 201 |

### How the `request()` helper handles it

The helper from [UI §5](../requirements/text-adventure-game-ui/ui/README.md#the-request-helper-line-by-line) catches the thrown error and turns it into a clearer one:

```js
let response;
try {
    response = await fetch(API_BASE + path, options);
} catch {
    throw new ApiError(0, `Can't reach the server at ${API_BASE}. Is uvicorn running?`);
}
```

A CORS block lands in that same `catch`, so the page says "Can't reach the server." That message is a little misleading for CORS (the server *is* running), which is why you should **always look at the Console** when you see it. The Console tells you whether it was a CORS block or a server that's truly off.

---

## 7. Fixing a CORS error

If the Console says "blocked by CORS policy":

1. **Fix it on the server**, never in the page. Make sure the FastAPI app has `app.add_middleware(CORSMiddleware, ...)` with an `allow_origins` list that includes the page's origin (or `"*"`).
2. If you're serving the page from a port, for example `python3 -m http.server 5500`, the origin is `http://localhost:5500`. If you opened it as a file, the origin is `null`. `"*"` covers both.
3. Restart uvicorn if `--reload` isn't on, and reload the page.

Things that **don't** fix it: changing the `fetch()` options, adding `mode: "no-cors"`, adding CORS headers to the *request*. The permission has to come from the server's *response*.

---

## 8. Common mistakes in oral exam answers

| What students say | What's wrong with it |
| --- | --- |
| "CORS stops the request from reaching the server." | For a simple GET, the request **does** reach the server, and the route runs. The browser blocks the page from *reading* the response. (A preflighted POST is stopped before it's sent, but that's because the *preflight* failed.) |
| "The page has to allow CORS." | The **server** decides, with response headers. The page can't give itself permission. |
| "CORS is a security feature that protects the server." | It protects the **user** of the browser. `curl` ignores it, so it doesn't keep anyone from calling the server. |
| "A blocked request gives `response.ok === false`." | The page gets **no response**, so `fetch()` throws. |
| "`localhost` and `127.0.0.1` are the same origin." | Same computer, but different host names, so different origins. |
| "The origin is the whole URL." | Only the scheme, host and port. The path doesn't count. |

---

## 9. Check yourself

Answer out loud first, then open the answer.

**1.** Your page is at `http://localhost:5500/index.html`. Which of these requests are cross-origin?
(a) `http://localhost:5500/app.js` (b) `http://localhost:8000/api/items` (c) `http://127.0.0.1:5500/app.js`

<details><summary>Answer</summary>

(b) and (c). (a) has the same scheme, host and port. (b) has a different port. (c) has a different host name.
</details>

**2.** You remove `app.add_middleware(CORSMiddleware, ...)` from the tutorial server and click **Load players** on the `file://` tutorial page. What does the uvicorn terminal show? What does the page show?

<details><summary>Answer</summary>

uvicorn shows `GET /api/players ... 200 OK`: the route ran and answered. The page's `fetch()` throws, so the page shows its "can't reach the server" error, and the Console shows a "blocked by CORS policy" message.
</details>

**3.** Same server, no middleware. You click **Add 5 points** for `freshman`. Does `freshman`'s score change on the server? Why or why not?

<details><summary>Answer</summary>

No. The POST has `Content-Type: application/json`, so the browser first sends an `OPTIONS` preflight. With no middleware, FastAPI answers it `405` with no CORS headers, the browser never sends the POST, and `add_points` never runs. uvicorn shows only the `OPTIONS` line.
</details>

**4.** A classmate says, "I can call my server with `curl` but not from my page, so my server must be broken." What do you tell them?

<details><summary>Answer</summary>

The server works; `curl` proves it. `curl` ignores CORS, and the browser doesn't. Check the Console for a CORS message, and add `CORSMiddleware` to the server with the page's origin (or `"*"`) in `allow_origins`.
</details>

**5.** Why does the `/docs` page work even on a server that has no CORS middleware?

<details><summary>Answer</summary>

`/docs` is served by the same server, so its requests are same-origin. CORS only applies to cross-origin requests.
</details>

**6.** In one sentence each: what does the server do, and what does the browser do?

<details><summary>Answer</summary>

The server decides, by sending `access-control-allow-origin` (and, for preflights, the allowed methods and headers) in its responses. The browser enforces, by giving the response to the page only when those headers allow the page's origin.
</details>

---

## One-paragraph summary

An **origin** is a URL's scheme, host and port. A `file://` page and `http://localhost:8000` are different origins. Browsers let a page read a response from a different origin only if the **server** allows it with the `access-control-allow-origin` response header; that permission system is **CORS**. The **server decides** (in FastAPI, with `CORSMiddleware`), and the **browser enforces**. For a JSON POST, the browser first asks permission with an `OPTIONS` **preflight**. When CORS blocks a request, the page gets **no response at all**, so `fetch()` **throws**, just as it does when the server is off. It does *not* return a response with `ok` set to `false`.
