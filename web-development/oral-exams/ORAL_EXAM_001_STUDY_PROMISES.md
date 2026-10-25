# CIS 2623 Oral Exam 001 Study Guide: Promises, `async` and `await`

This guide explains the ideas behind concept questions **F1** and **F10**, and the promise parts of **F2** and **F12**. Read it with [Tutorial, Step 2](../requirements/text-adventure-game-ui/integration-tutorial/README.md#step-2-your-first-fetch-in-code-getplayers) and [UI §5, "`async`, `await` and promises"](../requirements/text-adventure-game-ui/ui/README.md#async-await-and-promises) open.

By the end you should be able to say, in your own words:

1. what a **promise** is, and the three states it can be in;
2. what **`await`** does, and what it does *not* do;
3. why `response.json()` needs its **own** `await`;
4. what an **`async` function** returns;
5. the **order** in which lines run when a function awaits something;
6. how a **rejected** promise becomes an error you can `catch`.

---

## 1. The problem promises solve

A request to a server takes time: a few milliseconds on your laptop, maybe a second across the internet. JavaScript in a web page runs on **one thread**: the same thread that draws the page and responds to clicks. If `fetch()` simply *stopped everything* until the server answered, the whole page would freeze: buttons wouldn't respond and nothing would scroll.

So `fetch()` doesn't wait. It **starts** the request and **immediately** hands you back a **promise**.

> A **promise** is a placeholder for a value that isn't ready yet. It's an IOU: "I don't have your response yet, but I promise to give you one (or tell you why I couldn't)."

### A real-world picture

You order at the Geiger Center grill. The cashier doesn't make you stand at the register until your burger is cooked. They hand you a **buzzer** and you go sit down. Later the buzzer goes off and you pick up your burger, or the cook tells you they're out of buns.

| Restaurant | JavaScript |
| --- | --- |
| Placing the order | calling `fetch(url)` |
| The buzzer | the **promise** `fetch()` returns |
| Sitting down and talking with friends | the rest of the page keeps running |
| Buzzer goes off, you get your burger | the promise is **fulfilled** with a value |
| "Sorry, we're out of buns" | the promise is **rejected** with an error |
| Walking up and waiting at the counter when it buzzes | `await` |

The buzzer is not the burger. Likewise, **the promise is not the response**. You have to wait for it to get the response.

---

## 2. The three states of a promise

Every promise is in exactly one of these states:

| State | Meaning | Example |
| --- | --- | --- |
| **pending** | Still waiting. No value yet. | the request is on its way to the server |
| **fulfilled** | Finished successfully, with a **value** | the response arrived; the value is a `Response` object |
| **rejected** | Failed, with an **error** | no response arrived: the server is off, or CORS blocked it |

A promise that's fulfilled or rejected is called **settled**. Once settled, it never changes again.

You'll often hear "the promise **resolves**" used loosely to mean "it's fulfilled," as in "`fetch()` resolves when the headers arrive." That's fine in conversation. Strictly, though, the name of the state is **fulfilled**; "resolved" has a more technical meaning that this course doesn't need.

You can see a pending promise in the browser Console. With the tutorial server running, type:

```js
fetch("http://localhost:8001/api/players")
```

The Console shows `Promise {<pending>}`. Then click the arrow to expand it; by now it shows `[[PromiseState]]: "fulfilled"` and `[[PromiseResult]]: Response`.

---

## 3. What `await` does

```js
const response = await fetch(url);
```

`await` means: **"pause this function here until the promise settles, then give me what's inside."**

- If the promise is **fulfilled**, `await` gives you its **value**. Here, `response` becomes a real `Response` object, with `.status`, `.ok` and `.json()`.
- If the promise is **rejected**, `await` **throws** the error, right on that line, just as if that line had said `throw error`. (Section 8.)

### What `await` does *not* do

`await` does **not** freeze the page or the browser. It pauses **only the one function it's inside**. While that function waits, the browser keeps running other code: it handles clicks, draws the page, and runs any code that comes after the call to that function (Section 6).

### The rule about where `await` can go

In an ordinary script file, like the `app.js` and `api.js` files in this course, you can use `await` only inside a function marked **`async`**:

```js
async function getPlayers() {
    const response = await fetch(`${API_BASE}/api/players`);   // OK: inside an async function
    ...
}
```

The browser's DevTools Console is an exception: you can type `await fetch(...)` there directly, which is why the tutorial's Step 1 works in the Console. (JavaScript *modules*, loaded with `<script type="module">`, also allow `await` outside a function. This course's pages don't use modules.)

---

## 4. Why `response.json()` needs its own `await` (F1)

Getting a response happens in **two stages**, and each stage takes time:

1. **The status line and headers arrive.** As soon as the browser has these, `fetch()`'s promise is fulfilled. At this point you can read `response.status` and `response.ok`, but **the body may still be arriving** from the network.
2. **The body arrives** and is read to the end. Only then can it be parsed from JSON text into a JavaScript object.

Because stage 2 is also something you have to wait for, **`response.json()` returns another promise**. That's why every `fetch()` in this course has **two** `await`s:

```js
const response = await fetch(url);       // wait for the status and headers
const data = await response.json();      // wait for the body, then parse it from JSON
```

### What goes wrong when you forget an `await`

**Forgetting the `await` on `response.json()`** (the F1 follow-up):

```js
const response = await fetch(`${API_BASE}/api/session/freshman`);
const data = response.json();      // no await!
console.log(data);                 // Promise {<pending>}
console.log(data.hp);              // undefined
```

- `data` is a **promise**, not the parsed body.
- `data.hp` is **`undefined`**. A promise object has no `hp` property. Asking any object for a property it doesn't have gives `undefined`; it does **not** throw an error.
- On the page, the HP display shows the word **"undefined"**. This is in the UI guide's "Common problems" table.

**Forgetting the `await` on `fetch()`** (tutorial Step 2, "try this"):

```js
const response = fetch(`${API_BASE}/api/players`);    // no await!
const data = await response.json();                   // TypeError: response.json is not a function
```

- `response` is a **promise**, not a `Response`. A promise has no `.json()` method, so calling it **throws** a `TypeError`.

Compare the two:

| Missing `await` on... | The variable is... | What happens next |
| --- | --- | --- |
| `fetch(...)` | a promise, not a `Response` | `response.json()` **throws** `TypeError: response.json is not a function` |
| `response.json()` | a promise, not the data | **no error**; `data.hp` is quietly `undefined` |

The second one is sneakier, because nothing turns red.

---

## 5. `async` functions always return a promise

Mark a function `async`, and two things change:

1. You can use `await` inside it.
2. It **always returns a promise**, no matter what your `return` statement says.

```js
async function getPlayers() {
    const response = await fetch(`${API_BASE}/api/players`);
    const data = await response.json();
    return data;          // you return an array...
}

const x = getPlayers();   // ...but the caller gets a Promise that will be fulfilled with that array
```

This makes sense once you think about time: the caller gets control back at the **first `await`**, long before `return data` runs. The function can't hand back the array yet, because it doesn't have it. So it hands back a promise of the array.

**How the caller gets the actual value** (the F10 follow-up): it awaits the promise too, which means it has to be `async` as well:

```js
async function showPlayers() {
    const players = await getPlayers();   // now players is the array
    ...
}
```

This is why, in the UI and tutorial, the button handlers are `async` and say `await GameApi.move(...)` or `await getPlayers()`. **Once one function awaits, everything that needs its result awaits too**, all the way up to the button click.

### Returning a promise without `await`

The UI guide points out a shorter form used in `api.js`:

```js
function getItems() {
    return request("GET", "/api/items");   // no async, no await
}
```

`request()` is `async`, so it returns a promise. `getItems()` just passes **that same promise** to its caller. The caller still says `await GameApi.getItems()` and gets the items. `getItems()` doesn't need `async` because it never uses `await` itself.

---

## 6. The order things run in (F10)

This is the part students find most surprising. Trace it slowly.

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

| Step | What runs | Printed so far |
| --- | --- | --- |
| 1 | `load()` is called. It runs **normally, line by line**, until it reaches an `await`. | |
| 2 | `console.log("A")` | `A` |
| 3 | `getPlayers()` is called and sends the request. It returns a pending promise. `await` sees that it's pending, so **`load()` pauses here** and hands a promise back to its caller. | `A` |
| 4 | Back at the top level, `load();` is finished (its promise is ignored). The next line runs: `console.log("C")` | `A C` |
| 5 | Later, the server answers, `getPlayers()`'s promise is fulfilled, and `load()` **resumes** right after the `await`, with `players` set. | `A C` |
| 6 | `console.log("B")` | `A C B` |
| 7 | `return players` fulfills `load()`'s promise with the players. | `A C B` |

**The answer is `A`, `C`, `B`.**

Three rules give you every trace of this kind:

1. An `async` function runs **synchronously, line by line, until its first `await`**. (That's why `A` comes first, not last.)
2. At an `await`, the function **pauses** and its caller **continues** with the next line. (That's why `C` comes before `B`.)
3. The function **resumes** after the `await` only once the promise settles, and only after the code that's currently running has finished.

### Practice variation

Now a second `async` function awaits `load()` (the same `load()` as above):

```js
async function start() {
    console.log("1");
    await load();
    console.log("2");
}

start();
console.log("3");
```

Assuming the request succeeds, what prints? Work it out before you look.

<details><summary>Answer</summary>

`1`, `A`, `3`, `B`, `2`. `start()` prints `1` and calls `load()`, which prints `A` and pauses at its `await`. `load()` hands `start()` a pending promise, so `start()` pauses at *its* `await` too, and the top level prints `3`. When the server answers, `load()` resumes and prints `B`, then returns; that fulfills `load()`'s promise, so `start()` resumes and prints `2`.
</details>

### What if the promise rejects?

The question for F10 says the request succeeds. If `getPlayers()`'s promise **rejected** instead (say, the server is off), the `await` would **throw**. `load()` would stop right there, so **`B` would never print**, and `load()`'s own promise would be rejected. The output would be `A`, `C`, then an error in the Console ("Uncaught (in promise) ...").

---

## 7. Why the Console sometimes says "Uncaught (in promise)"

If an `async` function throws and nobody catches the error, the function's promise is rejected, and nobody is awaiting it. The browser reports this as:

```
Uncaught (in promise) TypeError: Failed to fetch
```

"In promise" is the browser telling you the error escaped from an `async` function. The fix is to catch it somewhere: usually in the button handler, which shows the error message on the page.

---

## 8. Rejected promises and `try`/`catch` (F2 and F12)

When a promise is rejected, `await` turns that rejection into a **thrown error**. That means you handle it with an ordinary `try`/`catch`:

```js
let response;
try {
    response = await fetch(API_BASE + path, options);
} catch {
    throw new ApiError(0, `Can't reach the server at ${API_BASE}. Is uvicorn running?`);
}
```

The `catch` runs only when `fetch()`'s promise is **rejected**. When does that happen? Only when there is **no response at all**:

- the server isn't running;
- the address or port in `API_BASE` is wrong;
- CORS blocked the response (see the [CORS study guide](ORAL_EXAM_001_STUDY_CORS.md)). Here the server may well have answered, but the browser won't give the page the response, so to your code it's the same as no response.

"No response the page can read" is the rule for this course, and it's the answer the exam expects. `fetch()` can also reject in a few rarer cases you haven't used, such as a request your code cancels or a badly formed URL.

**A 404 or 500 does not reject the promise.** The server *did* answer; the answer just says "error." So `fetch()`'s promise is **fulfilled** with a `Response` whose `ok` is `false`, and the `catch` above does not run. That's why the helper needs a **second** check after it reads the body:

```js
const data = await response.json();
if (!response.ok) {
    throw new ApiError(response.status, data.detail);
}
return data;
```

| What the server does | `fetch()`'s promise | Which part of `request()` acts |
| --- | --- | --- |
| Answers 200 with a landmark | fulfilled, `ok` is `true` | `return data` |
| Answers 404 with `{"detail": "..."}` | **fulfilled**, `ok` is `false` | the `if (!response.ok)` throws `ApiError(404, ...)` |
| Doesn't answer (uvicorn is off) | **rejected** | the `catch` throws `ApiError(0, ...)` |

Remember the split: **the promise is about whether a response arrived. `response.ok` is about whether that response was a success.**

---

## 9. A note on `.then()`

You may see older code that uses `.then()` instead of `await`:

```js
fetch(url)
    .then((response) => response.json())
    .then((data) => console.log(data))
    .catch((error) => console.log("Failed:", error));
```

This does the same thing as:

```js
try {
    const response = await fetch(url);
    const data = await response.json();
    console.log(data);
} catch (error) {
    console.log("Failed:", error);
}
```

`.then(f)` means "when this promise is fulfilled, call `f` with its value," and `.catch(g)` means "if it's rejected, call `g` with the error." `async`/`await` is built on top of `.then()`; it just lets you write the steps top to bottom. This course uses `await`, and you won't be asked to write `.then()`. The UI guide's helper does use one small `.catch`: `await response.json().catch(() => ({}))`, which means "if the body isn't valid JSON, use an empty object instead of throwing."

---

## 10. Common mistakes in oral exam answers

| What students say | What's wrong with it |
| --- | --- |
| "`await` makes the program wait." | It pauses **only the function it's in**. The rest of the page, and the code after the call, keep running. |
| "A promise is the response." | A promise is a **placeholder** for the response. `await` gets the response out of it. |
| "`response.json()` needs `await` because JSON parsing is slow." | Mostly it's because **the body may still be arriving** when `fetch()` resolves. Reading the body is a separate step that takes time. |
| "Without `await`, `data.hp` throws an error." | It's quietly **`undefined`**. A promise just doesn't have an `hp` property. |
| "`load()` returns the players." | An `async` function always returns a **promise**. The caller needs `await load()`. |
| "It prints A, B, C." | The function pauses at `await`, and the caller continues. `C` prints before `B`. |
| "A 404 makes the promise reject." | Any response, even 404 or 500, **fulfills** the promise. Only "no response" rejects it. |

---

## 11. Check yourself

**1.** What are the three states of a promise? Which two count as "settled"?

<details><summary>Answer</summary>

Pending, fulfilled and rejected. Fulfilled and rejected are settled.
</details>

**2.** What does this print, and why?

```js
async function getFive() {
    return 5;
}
console.log(getFive());
```

<details><summary>Answer</summary>

A promise (`Promise {<fulfilled>: 5}`), not `5`. An `async` function always returns a promise. To get `5`, write `await getFive()` inside another `async` function (or in the Console).
</details>

**3.** A classmate's page shows "HP: undefined." Their code is below. What's the bug, and why is there no red error?

```js
const response = await fetch(`${API_BASE}/api/session/${encodeURIComponent(username)}`);
const session = response.json();
hpLabel.textContent = `HP: ${session.hp}`;
```

<details><summary>Answer</summary>

`response.json()` has no `await`, so `session` is a promise. A promise has no `hp` property, so `session.hp` is `undefined`, and putting `undefined` in a template string gives the text "undefined". Reading a missing property isn't an error in JavaScript, so nothing throws. Fix: `const session = await response.json();`
</details>

**4.** In what order do the letters print? Assume the request succeeds.

```js
async function save() {
    console.log("P");
    await addPoints("freshman", 5);
    console.log("Q");
}

console.log("R");
save();
console.log("S");
```

<details><summary>Answer</summary>

`R`, `P`, `S`, `Q`. `R` prints first. `save()` runs until its `await`, printing `P`. Then `save()` pauses and the top level continues with `S`. When the server answers, `save()` resumes and prints `Q`.
</details>

**5.** Same code as question 4, but uvicorn isn't running. What prints?

<details><summary>Answer</summary>

`R`, `P`, `S`, and then an error in the Console ("Uncaught (in promise) ..."). `Q` never prints, because the `await` throws and `save()` stops there.
</details>

**6.** The server answers `400` with `{"detail": "'points' must be a whole number"}`. Does `fetch()`'s promise reject? Where should the code notice the error?

<details><summary>Answer</summary>

No: a response arrived, so the promise is fulfilled with a `Response` whose `ok` is `false`. The code should notice it by checking `if (!response.ok)` after `await response.json()`, and throw an error that carries the status and `data.detail`.
</details>

---

## One-paragraph summary

A **promise** is a placeholder for a value that isn't ready yet. It's **pending** at first, then either **fulfilled** with a value or **rejected** with an error. `fetch()` returns a promise right away so the page doesn't freeze. **`await`** pauses *only the function it's in* until the promise settles, then gives you the value, or throws if it was rejected. `response.json()` also returns a promise, because the body is read after the status and headers arrive, so it needs its own `await`; forget it and `data.hp` is quietly `undefined`. An **`async` function always returns a promise**, so its caller must `await` it too. An `async` function runs line by line until its first `await`; then its caller continues, and the function resumes later. That's why `A`, `C`, `B` is the order in F10. In this course, `fetch()`'s promise rejects only when **no response the page can read** arrives; a 404 or 500 fulfills it, with `response.ok` set to `false`.
