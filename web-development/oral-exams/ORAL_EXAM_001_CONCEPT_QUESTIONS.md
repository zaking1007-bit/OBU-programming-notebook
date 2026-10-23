# CIS 2623 Oral Exam 001: Concept Question Pool

Every question on your oral exam comes from this list. If you can answer all of them and explain *why*, you are ready.

## How the oral exam works

The oral exam is a 20-minute conversation with me, one on one. It has two parts:

| Part | About how long | What you'll do |
| --- | --- | --- |
| Concept questions | 12 minutes | Answer 4 questions from this list, about 3 minutes each: one "explain it" and one "trace the code" for the back end, and the same for the front end |
| Writing task | 7 minutes | On your laptop, write a GET route and a PUT route for a small FastAPI server (see [Writing task](#writing-task) below) |

The questions cover:

- the **Basic FastAPI Server** ([`web-development/basic-fast-api-server`](../basic-fast-api-server/README.md));
- your game's **FastAPI back end** from Milestones 1–3, including the route rules in PRD §5.6 and the response formats in PRD §7 ([`PRD.md`](../requirements/text-adventure-game-ui/PRD.md));
- the **`fetch()` integration tutorial** ([`web-development/requirements/text-adventure-game-ui/integration-tutorial`](../requirements/text-adventure-game-ui/integration-tutorial/README.md));
- the **Milestone 5 UI guide and `api.js`** ([`web-development/requirements/text-adventure-game-ui/ui`](../requirements/text-adventure-game-ui/ui/README.md)), sections 3 through 7 of its README.

There are two topics: the **back end** (FastAPI) and the **front end** (`fetch()`). You will get two questions from each, one "explain it" and one "trace the code," but you won't know which ones ahead of time.

Every student gets the same mix of questions and a writing task of the same size, though the questions and tasks differ. You won't get two questions that test the same idea.

After each answer I'll ask one follow-up question, usually the one printed under it in this list. Some are like "Why?", "What if the field were missing?", or "What would change if…?" The follow-up matters as much as the first answer.

## How you'll be graded

Each of the four questions, and the writing task, gets a score from 1 to 4. You're graded on how well you reason, not only on whether the final answer is right.

| Score | What it looks like |
| --- | --- |
| 4 | Correct and clearly explained without hints, and you answer the follow-up question without help |
| 3 | Mostly correct with small gaps, and you recover with a small hint |
| 2 | Partly correct, but you need a lot of hints or have a misunderstanding |
| 1 | You can't explain your reasoning or fix your mistakes |

I listen for four things:

- **Correct:** Is the answer right?
- **Why:** Can you explain why it works, not just what it does?
- **Flexible:** Can you handle a changed question, such as a new input or an edge case?
- **Clear:** Can you explain it in words someone else can follow?

Correct counts most. A right answer explained a little awkwardly scores higher than a smooth explanation of a wrong one.

Thinking out loud helps you. If you get stuck partway, say what you know and what you'd try next. A correct plan explained well can still earn a 3.

## Back end: Explain it

Explain the idea and why it works. Give an example of your own if it helps. The follow-up under each question is one you might hear next.

**B1.** A client sends `POST /api/map/move/freshman` with the JSON body `{"destinationNode": "raley_chapel"}` to this route:

```python
@app.post("/api/map/move/{username}")
def move_to_room(username: str, request: dict = Body(...)):
    destination = request.get("destinationNode")
    ...
```

Where does the function get `freshman`, and where does it get `raley_chapel`? Why put the username in the path and the destination in a JSON body?

- Follow-up: A route is declared as `@app.get("/time/{tz_name}")`. What does `GET /time/America/New_York` return, and why? What would `/time/{tz_name:path}` change?

**B2.** What do the status codes 200, 201, 400, 404, 422 and 500 mean? For each one, who usually sends it: your code or FastAPI itself? How does a route send 201 instead of 200, and how does it send a 400?

- Follow-up: What status does `GET /students/Sam` get from this route when no student named Sam is in `roster`? Is that the right status?

  ```python
  @app.get("/students/{name}")
  def get_student(name: str):
      for student in roster:
          if student["name"] == name:
              return student
      return {"message": "Could not find the student"}
  ```

**B3.** A server keeps every player's state in memory, in a dictionary keyed by username:

```python
user_sessions = {}

def get_player(username):
    if username not in user_sessions:
        user_sessions[username] = {"hp": 100, "location": "bison_hill"}
    return user_sessions[username]
```

Every route calls `get_player(username)`. What happens when a request arrives for a username that has never played? What happens to `user_sessions` when you save `main.py` while `uvicorn --reload` is running?

- Follow-up: In a game, players change the rooms as they play: they pick up items and defeat enemies. Why should each player get their own copy of the rooms, instead of every player changing one shared map?

**B4.** What does `raise HTTPException(status_code=404, detail="Landmark gym not found")` send back to the client: what status, and what exact body? Why does a route raise it instead of returning it?

- Follow-up: A route does `destination = request["destinationNode"]`, with no check or `try` around it, and the client sends `{"destination": "raley_chapel"}` instead. What status and body does the client get?

**B5.** Two variables can refer to the same list. After `a = [1, 2]`, then `b = a`, then `a.append(3)`, what is `b`, and why? Why does this matter when a game server gives every new player the starting rooms from one dictionary?

- Follow-up: A room is `{"items": ["coffee"], "enemy": "pop_quiz"}`. Does `room_copy = dict(room)` make a completely separate copy? What happens to `room` if you run `room_copy["items"].remove("coffee")`?

**B6.** For each parameter of a route function, FastAPI decides where its value comes from: the URL path, the query string, or the JSON body. How does it decide? Use this route as your example:

```python
@app.post("/api/map/move/{username}")
def move_to_room(username: str, request: dict = Body(...)):
    ...
```

- Follow-up: The second parameter is changed to `destinationNode: str`, and the client still sends `{"destinationNode": "raley_chapel"}` in the JSON body. What happens, and why?

**B7.** What does FastAPI's `TestClient` do in a pytest test? How is `client.post("/students/Sam")` in a test different from sending the same request with `curl` to a server you started with `uvicorn`?

- Follow-up: A list, `roster = ["Joe", "Fred"]`, sits at the top of `main.py`, and one test adds a student to it through a route. Does the next test in the same file see the new student? How could you make every test start with the same roster?

**B8.** How can you try a route before any web page exists? Explain what FastAPI's `/docs` page and the `curl` command each let you do, and what `curl -i` adds.

- Follow-up: In `/docs`, a POST route declared with `request: dict = Body(...)` shows a box for the request body. What has to go in that box? What does FastAPI answer if the text in it isn't valid JSON?

## Back end: Trace the code

Work out the result without running the code, and say each step out loud as you go.

**B9.** The server starts with `badges = {"ana": 3, "ben": 0}`. What does each request return (status and body), in this order, and what is `badges` at the end?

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

1. `POST /api/badges/ana` with `{"count": 4}`
2. `POST /api/badges/ana` with `{}`
3. `POST /api/badges/cy` with `{"count": 2}`
4. `POST /api/badges/ben` with `{"count": "2"}`

- Follow-up: What would `{"count": true}` do? What about `{"count": 2.0}`?

**B10.** What does each call return? In each call, `user` starts with the `hp` shown and `"max_hp": 100`.

```python
def change_hp(user, amount):
    user["hp"] = max(0, min(user["max_hp"], user["hp"] + amount))
    return user["hp"]
```

1. `hp` is `95`, and `amount` is `20`.
2. `hp` is `8`, and `amount` is `-12`.
3. `hp` is `60`, and `amount` is `35`.

- Follow-up: A counterattack does `max(1, enemy attack - defense)` damage. The Graduation Gown gives 8 defense against every enemy, and the Bison Pass gives 5 defense, but only against the Parking Ticket Enforcer. How much damage does the Pop Quiz (attack 12) do to a player holding only the Bison Pass? How much does the Enforcer (attack 10) do to a player holding both?

**B11.** A player is in Mabee Library, whose room holds `["study_guide", "library_card", "chapel_voucher"]`. The player has 0 Chapel Credits and an empty inventory. The collect route runs this code on the body's `item_ids`:

```python
remaining = list(room["items"])
for item_id in item_ids:
    if item_id not in remaining:
        raise HTTPException(status_code=400, detail=f"{item_id} is not in this room")
    remaining.remove(item_id)

for item_id in item_ids:
    collect_item(user, item_id)   # a chapel_voucher becomes 1 Chapel Credit; anything else goes in the inventory
```

The player sends two requests, in this order. What status does each get, and what are the room's items, the inventory and the Chapel Credits after each one?

1. `{"itemIds": ["chapel_voucher", "chapel_voucher"]}`
2. `{"itemIds": ["chapel_voucher", "study_guide"]}`

- Follow-up: Why does the route check every item before it collects any of them? What would go wrong with one loop that checks and collects each item in turn?

**B12.** `landmarks_data` holds every campus landmark, keyed by id. It includes `woodward_hall` and `mabee_library`, but there is no `gym`. Each landmark's `adjacentNodes` lists the rooms next to it. The player is on Bison Hill, whose adjacent rooms are `raley_chapel`, `geiger_center` and `mabee_library`, and isn't in combat. For each body sent to `POST /api/map/move/{username}`, what status comes back, and where is the player afterward?

```python
@app.post("/api/map/move/{username}")
def move_to_room(username: str, request: dict = Body(...)):
    destination_id = require_string(request, "destinationNode")   # 400 "'destinationNode' is required" if missing
    if destination_id not in landmarks_data:
        raise HTTPException(status_code=404, detail=f"Landmark {destination_id} not found")
    user = get_player(username)                    # the player's state, a dict
    if combat_engine.is_active_combat(username):   # True while the player is in a fight
        raise HTTPException(status_code=400, detail="Cannot move while in combat")
    current = landmarks_data[user["current_location"]]
    if destination_id not in current["adjacentNodes"]:
        raise HTTPException(status_code=400, detail=f"Cannot move directly from {user['current_location']} to {destination_id}")
    user["previous_location"] = user["current_location"]
    user["current_location"] = destination_id
    # ... returns the new room
```

1. `{"destinationNode": "woodward_hall"}`
2. `{"destinationNode": "gym"}`
3. `{"destination": "mabee_library"}`
4. `{"destinationNode": "mabee_library"}`

- Follow-up: Now the player is in combat in Raley Chapel and asks to move to `gym`. Is the answer 400 or 404, and why?

## Front end: Explain it

**F1.** What is a promise? In `const response = await fetch(url)`, what does `await` do, and why does `response.json()` need an `await` too?

- Follow-up: In `const data = response.json();`, with no `await`, what is `data`, and what is `data.hp`?

**F2.** When does `fetch()` throw an error, and when does it return a response with `response.ok` set to `false`? Give an example of each. What is `response.ok` for the statuses 200, 201, 400 and 404?

- Follow-up: When the server isn't running, what does the Network tab show for the request? How could your code turn the browser's error into a clearer message?

**F3.** A GET needs only a URL, but a POST that sends data needs a second argument to `fetch()`. What three things go in it, and what does each one do?

- Follow-up: What happens if you pass the object itself as `body`, instead of `JSON.stringify` of the object? What does the Network tab's Payload show?

**F4.** A page opened from your disk (a `file://` address) sends `fetch()` requests to a server at `http://localhost:8001`, and it can read the responses. What is an origin, what is CORS, and which side decides whether this is allowed: the page or the server?

- Follow-up: If the server didn't allow it, would `fetch()` throw, or would it return a response with `response.ok` set to `false`?

**F5.** Why do careful `fetch()` functions check `response.ok` instead of `response.status === 200`? Name a status where the two checks give different answers.

- Follow-up: A page sends a POST, the server answers `201 Created`, but the page checks `response.status === 200` and shows an error. Did the server make the change? What happens if the user clicks the button again?

**F6.** Why should a username go through `encodeURIComponent()` before it goes into a URL path? What can go wrong with a username that contains `#`, `?` or `/`?

- Follow-up: What is `encodeURIComponent("team#1")`? Without it, what path does the server actually receive for `` fetch(`${API_BASE}/api/session/team#1`) ``?

**F7.** When a request from your page doesn't work, how does the browser's Network tab help? Say what you would look for under **Headers**, **Payload** and **Response**.

- Follow-up: A request comes back `400` with `{"detail": "'destinationNode' is required"}`, but your code passes a destination. What would you check in the Payload?

**F8.** What's the difference between a GET request and a POST request? When does a page use each, and which one does `fetch(url)` send when you don't pass any options?

- Follow-up: What status does FastAPI send if a page sends a GET to a route that only accepts POST?

## Front end: Trace the code

**F9.** What are `body` and `url`?

```js
const API_BASE = "http://localhost:8000";
const user = (username) => encodeURIComponent(username);

const itemIds = ["mug_of_coffee", "gc_burger"];
const body = JSON.stringify({ itemIds });
const url = `${API_BASE}/api/items/collect/${user("freshman")}`;
```

- Follow-up: What is `JSON.stringify("raley_chapel")`? What does FastAPI answer if you send that as the body to a route declared as `def move_to_room(username: str, request: dict = Body(...))`?

**F10.** `getPlayers()` sends a GET request to the server and returns the players. Assume the request succeeds. In what order are `A`, `B` and `C` printed?

```js
async function load() {
    console.log("A");
    const players = await getPlayers();
    console.log("B");
    return players;
}

load();
console.log("C");
```

- Follow-up: What does `load()` itself return, and how would the code that calls it get the players?

**F11.** This is the first part of a helper, `request()`, that sends every request for a page. For each call below, what URL and options object does it pass to `fetch()`?

```js
async function request(method, path, body) {
    const options = { method, headers: {} };
    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }
    // ... response = await fetch(API_BASE + path, options);
```

1. `request("POST", "/api/items/use/freshman", { itemId: "gc_burger" })`
2. `request("GET", "/api/items")`
3. `request("POST", "/api/combat/start/freshman")`

- Follow-up: The third call sends a POST with no body to a route declared as `def start_combat(username: str):`. Why doesn't FastAPI answer 422 for it?

**F12.** A page calls a helper, `request()`, to get a landmark from the server. Below is the rest of `request()`, slightly simplified, which runs after it has built the options for `fetch()`. `API_BASE` is `"http://localhost:8000"`, and `ApiError(status, message)` is an error that carries an HTTP status and a message.

```js
    let response;
    try {
        response = await fetch(API_BASE + path, options);
    } catch {
        throw new ApiError(0, `Can't reach the server at ${API_BASE}. Is uvicorn running?`);
    }

    const data = await response.json();
    if (!response.ok) {
        throw new ApiError(response.status, data.detail);
    }
    return data;
}
```

For each way the server might answer, does `request()` return something or throw an error? Say what it returns, or the status and message of the error.

1. The server answers **200** with the body `{"id": "raley_chapel", "name": "Raley Chapel"}`.
2. The server answers **404** with the body `{"detail": "Landmark gym not found"}`.
3. The server doesn't answer at all, because uvicorn isn't running.

- Follow-up: In case 2, `fetch()` didn't throw. So where does the error come from? What would `request()` give back for the 404 if the `if (!response.ok)` block were missing?

## Writing task

In the last 7 minutes you'll write two routes on your laptop: a **GET** route that returns one entry from a dictionary, and a **PUT** route that changes one field of an entry. I'll give you a starter file with the imports, `app`, and the dictionary, so you only write the routes. You can't use AI tools, notes or the web, but you may start `uvicorn` and try your routes in `/docs`. Running it is a plus, not a requirement.

I'm looking for five things:

1. **The decorator:** the right method (`@app.get` or `@app.put`) and a path with the id in it, such as `/api/sections/{section_id}`.
2. **The parameters:** the id comes in as a function parameter, and the PUT's JSON body comes in as a dictionary (`request: dict = Body(...)`).
3. **The 404:** an unknown id raises `HTTPException` with status 404.
4. **The 400:** the PUT checks the field it needs and raises `HTTPException` with status 400 when it's missing or the wrong type.
5. **The result:** each route returns the right dictionary, and the PUT really changes the data.

A PUT works like the POST routes you've written; only the decorator changes, to `@app.put`. By convention, a PUT updates something that already exists. (The game's Node.js service uses one in Milestone 8.)

Everyone gets a task of the same size, about a different dictionary. Here is a practice task in the same form. It won't be on the exam.

**Practice: Course sections.** Start from this file: It has a `sections` dictionary keyed by section id. Write two routes:

1. `GET /api/sections/{section_id}` returns that section's dictionary. For example, `GET /api/sections/cis2623` returns `{"title": "Web Development", "seats": 20}`. If there is no such section, answer **404**.
2. `PUT /api/sections/{section_id}` with a JSON body such as `{"seats": 18}` changes that section's `seats` and returns the updated section. If there is no such section, answer **404**. If `seats` is missing or isn't a whole number, answer **400**.

```python
from fastapi import Body, FastAPI, HTTPException

app = FastAPI()

sections = {
    "cis2623": {"title": "Web Development", "seats": 20},
    "cis1703": {"title": "Programming I", "seats": 24},
}

# Write your GET and PUT routes below.
```

- Follow-up: What does your PUT answer for `{"seats": "18"}`? For `{"seats": true}`? Try both in `/docs`.

## Where to study each question

The table links to where each question's ideas are covered in the course material. Short names: **BFS** = the Basic FastAPI Server (its `README.md`, `app/main.py` and tests); **Tutorial** = the `fetch()` integration tutorial (its `README.md` and `server/main.py`); **UI** = the Milestone 5 UI guide's `README.md`; **PRD** = the Campus Odyssey PRD.

Some questions go a step further than the reading. The last column says which part does. For those, work it out from the rules you've learned, then check yourself by running it.

| Q | Where to study | Goes beyond the reading |
| --- | --- | --- |
| B1 | [PRD §5.6](../requirements/text-adventure-game-ui/PRD.md#56-service-route-requirements) and [§7.3](../requirements/text-adventure-game-ui/PRD.md#73-fastapi-endpoint-move-room-post-apimapmoveusername); [Tutorial, “What's in this folder”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#whats-in-this-folder) (the routes table); [BFS `get_time`](../basic-fast-api-server/app/main.py#L78-L87) | Follow-up |
| B2 | [BFS README, “POST a JSON body”](../basic-fast-api-server/README.md#post-a-json-body); [BFS `get_student_major` and `add_student`](../basic-fast-api-server/app/main.py#L40-L61); [Tutorial, “Quick reference”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#quick-reference); [UI §7, “Common problems”](../requirements/text-adventure-game-ui/ui/README.md#common-problems) | Part of the question |
| B3 | [BFS README, “Run”](../basic-fast-api-server/README.md#run); [Tutorial, Step 4](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-4-sending-data-addpointsusername-points); [PRD FR-PROG-04](../requirements/text-adventure-game-ui/PRD.md#55-game-progression--goal-tracking-fastapi) | — |
| B4 | [PRD §7.5](../requirements/text-adventure-game-ui/PRD.md#75-other-fastapi-responses) (“Errors”); [BFS `app/main.py`](../basic-fast-api-server/app/main.py) (its `HTTPException` lines) | Part of the question; follow-up |
| B5 | [PRD FR-PROG-04](../requirements/text-adventure-game-ui/PRD.md#55-game-progression--goal-tracking-fastapi) | Main idea: Python lists and dictionaries, from your earlier Python course |
| B6 | [PRD §5.6](../requirements/text-adventure-game-ui/PRD.md#56-service-route-requirements); [UI §7, “Common problems”](../requirements/text-adventure-game-ui/ui/README.md#common-problems) | Main idea; follow-up |
| B7 | [BFS README, “Test”](../basic-fast-api-server/README.md#test) and [`tests/test_main.py`](../basic-fast-api-server/tests/test_main.py); [BFS README, “Calling the service with curl”](../basic-fast-api-server/README.md#calling-the-service-with-curl) | Part of the question; follow-up |
| B8 | [BFS README, “Calling the service with curl”](../basic-fast-api-server/README.md#calling-the-service-with-curl), through the end of that section; [UI §4, “Before you start”](../requirements/text-adventure-game-ui/ui/README.md#before-you-start); [PRD §7.6](../requirements/text-adventure-game-ui/PRD.md#76-example-play-through-scenarios-fastapi) | Follow-up |
| B9 | [Tutorial server, `add_points`](../requirements/text-adventure-game-ui/integration-tutorial/server/main.py#L55-L62); [Tutorial, “What's in this folder”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#whats-in-this-folder) | Follow-up |
| B10 | [PRD FR-CMB-05](../requirements/text-adventure-game-ui/PRD.md#54-combat-system-fastapi) | — |
| B11 | [PRD FR-RTE-FAST-10](../requirements/text-adventure-game-ui/PRD.md#562-fastapi-service-routes) | — |
| B12 | [PRD FR-RTE-FAST-05](../requirements/text-adventure-game-ui/PRD.md#562-fastapi-service-routes), [FR-CMB-03](../requirements/text-adventure-game-ui/PRD.md#54-combat-system-fastapi) and [§7.6 Scenario B](../requirements/text-adventure-game-ui/PRD.md#scenario-b-invalid-moves-m1) | — |
| F1 | [Tutorial, “What just happened”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#what-just-happened) (Step 1) and [Tutorial, Step 2](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-2-your-first-fetch-in-code-getplayers); [UI §5, “`async`, `await` and promises”](../requirements/text-adventure-game-ui/ui/README.md#async-await-and-promises) | — |
| F2 | [Tutorial, Step 3b](../requirements/text-adventure-game-ui/integration-tutorial/README.md#3b-now-ask-for-a-player-who-doesnt-exist) and [Tutorial, Step 5](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-5-when-the-server-isnt-there); [UI §5, “The four steps of a `fetch()` call”](../requirements/text-adventure-game-ui/ui/README.md#the-four-steps-of-a-fetch-call) | — |
| F3 | [Tutorial, Step 4](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-4-sending-data-addpointsusername-points), including [“Break it on purpose”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#break-it-on-purpose) | — |
| F4 | [Tutorial, Step 1](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-1-a-request-by-hand-in-the-console) (“Why does this work from a page on your disk?”); [UI §7, “Common problems”](../requirements/text-adventure-game-ui/ui/README.md#common-problems) | — |
| F5 | [Tutorial, “What just happened”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#what-just-happened); [UI §5, “The four steps of a `fetch()` call”](../requirements/text-adventure-game-ui/ui/README.md#the-four-steps-of-a-fetch-call); [BFS README, “POST a JSON body”](../basic-fast-api-server/README.md#post-a-json-body) | Follow-up |
| F6 | [Tutorial, Step 3c](../requirements/text-adventure-game-ui/integration-tutorial/README.md#3c-encode-what-goes-in-the-url) | Part of the question; follow-up |
| F7 | [Tutorial, Step 1](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-1-a-request-by-hand-in-the-console) and [Tutorial, Step 4](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-4-sending-data-addpointsusername-points); [Tutorial, “Quick reference”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#quick-reference); [UI §4, “What to look at in the Network tab, every time”](../requirements/text-adventure-game-ui/ui/README.md#what-to-look-at-in-the-network-tab-every-time) | — |
| F8 | [Tutorial, Step 4](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-4-sending-data-addpointsusername-points); [Tutorial, “Quick reference”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#quick-reference); [UI §7, “Common problems”](../requirements/text-adventure-game-ui/ui/README.md#common-problems) | — |
| F9 | [Tutorial, Step 4](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-4-sending-data-addpointsusername-points), [Step 3a](../requirements/text-adventure-game-ui/integration-tutorial/README.md#3a-put-the-username-in-the-path) and [Tutorial, Step 3c](../requirements/text-adventure-game-ui/integration-tutorial/README.md#3c-encode-what-goes-in-the-url); [PRD §5.6](../requirements/text-adventure-game-ui/PRD.md#56-service-route-requirements) | Follow-up |
| F10 | [Tutorial, Step 2](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-2-your-first-fetch-in-code-getplayers); [UI §5, “`async`, `await` and promises”](../requirements/text-adventure-game-ui/ui/README.md#async-await-and-promises) | — |
| F11 | [Tutorial, Step 6](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-6-one-helper-for-every-request-request) and [“Break it on purpose”](../requirements/text-adventure-game-ui/integration-tutorial/README.md#break-it-on-purpose); [UI §5, “The `request()` helper, line by line”](../requirements/text-adventure-game-ui/ui/README.md#the-request-helper-line-by-line) | — |
| Writing task | [BFS `add_student`](../basic-fast-api-server/app/main.py#L54-L61) (a route that checks its body and raises `HTTPException`); [Tutorial server, `get_player` and `add_points`](../requirements/text-adventure-game-ui/integration-tutorial/server/main.py#L48-L62); [PRD §5.6](../requirements/text-adventure-game-ui/PRD.md#56-service-route-requirements) | The `@app.put` decorator |
| F12 | [Tutorial, Step 5](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-5-when-the-server-isnt-there) and [Tutorial, Step 6](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-6-one-helper-for-every-request-request); [UI §5, “The `request()` helper, line by line”](../requirements/text-adventure-game-ui/ui/README.md#the-request-helper-line-by-line) | — |

## How to prepare

1. Answer each question out loud, as if you were explaining it to a classmate. Writing an answer down is not the same as saying it.
2. Then check yourself. For back-end questions, run the code or send the request through `/docs` or `curl`. For front-end questions, use the browser's Console and Network tab. If you were wrong, figure out *why* before you move on.
3. Answer the follow-up too. Then make up a follow-up of your own: leave out a field, send the wrong type, stop the server, or ask "what if this line were different?"
4. Practice the writing task: write the practice routes from a blank file, with a timer set to 7 minutes, then make up your own dictionary and do it again.
5. Practice with a partner. Take turns asking questions from this list and pushing each other with "Why?"
