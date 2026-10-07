# General Guide to JSON and API Routes

This guide explains the basic ideas behind JSON, APIs, and writing routes in FastAPI. It is meant to be a general reference for understanding how data moves between a client and a server.

---

## What Is JSON?

**JSON** stands for **JavaScript Object Notation**. It is a common format for sending data between a client and a server.

Even though JSON comes from JavaScript, it is used by many programming languages, including Python.

Example JSON:

```json
{
  "name": "Jordan",
  "age": 20,
  "is_student": true,
  "courses": ["Programming", "Math", "History"]
}
```

JSON is useful because it is:

- Easy to read
- Easy to write
- Supported by many programming languages
- Good for representing structured data

---

## JSON vs Python

JSON and Python look similar, but they are not exactly the same.

| JSON | Python |
|---|---|
| object `{ }` | dictionary `dict` |
| array `[ ]` | list `list` |
| string `"hello"` | string `"hello"` |
| number `42` | integer or float |
| `true` | `True` |
| `false` | `False` |
| `null` | `None` |

Example JSON:

```json
{
  "name": "Alex",
  "active": true,
  "scores": [90, 85, 100]
}
```

Equivalent Python dictionary:

```python
{
    "name": "Alex",
    "active": True,
    "scores": [90, 85, 100]
}
```

---

## What Is an API Route?

An **API route** is a URL endpoint that lets a client interact with a server.

Examples:

```text
GET /users
```

This might return a list of users.

```text
GET /users/5
```

This might return one user with ID `5`.

```text
POST /users
```

This might create a new user.

In FastAPI, a route is created using a decorator:

```python
@app.get("/users")
def get_users():
    return {"message": "Here are the users"}
```

---

## Common HTTP Methods

API routes use HTTP methods to describe the action being performed.

| Method | Purpose | Example |
|---|---|---|
| `GET` | Retrieve data | Get all users |
| `POST` | Create data or send complex search criteria | Add a new user |
| `PUT` | Replace existing data | Replace a user profile |
| `PATCH` | Update part of existing data | Change a user's email |
| `DELETE` | Remove data | Delete a user |

---

## Basic FastAPI Route

A simple FastAPI route looks like this:

```python
@app.get("/")
def home():
    return {"message": "Hello, world!"}
```

The decorator:

```python
@app.get("/")
```

means the function runs when someone sends a `GET` request to `/`.

The function:

```python
def home():
```

contains the code that handles the request.

The return value:

```python
return {"message": "Hello, world!"}
```

is automatically converted into JSON by FastAPI.

---

## Returning JSON from a Route

FastAPI automatically turns Python dictionaries and lists into JSON.

Example:

```python
@app.get("/profile")
def get_profile():
    return {
        "name": "Jordan",
        "major": "Computer Science",
        "year": 2
    }
```

Response JSON:

```json
{
  "name": "Jordan",
  "major": "Computer Science",
  "year": 2
}
```

You can also return a list:

```python
@app.get("/colors")
def get_colors():
    return ["red", "blue", "green"]
```

Response JSON:

```json
["red", "blue", "green"]
```

---

## Path Parameters

A **path parameter** is a value that appears inside the URL.

Example:

```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

If the request is:

```text
GET /users/7
```

Then `user_id` will equal:

```python
7
```

Path parameters are useful when you want to access one specific item.

Examples:

```text
GET /products/12
GET /students/S101
GET /courses/CIS1713
```

---

## Query Parameters

A **query parameter** comes after a `?` in the URL.

Example URL:

```text
GET /search?term=python&limit=5
```

FastAPI route:

```python
@app.get("/search")
def search(term: str, limit: int = 10):
    return {
        "term": term,
        "limit": limit
    }
```

In this example:

- `term` comes from `term=python`
- `limit` comes from `limit=5`
- If `limit` is not provided, it defaults to `10`

Query parameters are useful for filtering, sorting, searching, or pagination.

Examples:

```text
GET /products?category=books
GET /students?major=CIS
GET /events?day=Friday
```

---

## Request Bodies

A **request body** is data sent with the request, usually in JSON format.

Request bodies are commonly used with:

- `POST`
- `PUT`
- `PATCH`

Example JSON body:

```json
{
  "name": "Jamie",
  "email": "jamie@example.com"
}
```

FastAPI route:

```python
@app.post("/users")
def create_user(user: dict):
    return {
        "message": "User created",
        "user": user
    }
```

Inside the function, `user` is a Python dictionary.

So this JSON:

```json
{
  "name": "Jamie",
  "email": "jamie@example.com"
}
```

can be accessed like this:

```python
user["name"]
user["email"]
```

---

## Accessing Data in Dictionaries

If you have a Python dictionary:

```python
person = {
    "name": "Morgan",
    "age": 21,
    "major": "Music"
}
```

You can access values using keys:

```python
person["name"]
person["age"]
person["major"]
```

If you try to access a key that does not exist, Python gives a `KeyError`.

To avoid that, use `.get()`:

```python
person.get("email")
```

This returns `None` if `"email"` does not exist.

You can also give a default value:

```python
person.get("email", "No email provided")
```

---

## Accessing Data in Lists

A list stores multiple items.

```python
colors = ["red", "blue", "green"]
```

Access by index:

```python
colors[0]
colors[1]
colors[2]
```

Loop through a list:

```python
for color in colors:
    print(color)
```

---

## Nested JSON Data

JSON often contains dictionaries inside lists, or lists inside dictionaries.

Example:

```python
school = {
    "name": "Example University",
    "students": [
        {
            "id": "S101",
            "name": "Jordan"
        },
        {
            "id": "S102",
            "name": "Casey"
        }
    ]
}
```

To get the school name:

```python
school["name"]
```

To get the list of students:

```python
school["students"]
```

To get the first student:

```python
school["students"][0]
```

To get the first student's name:

```python
school["students"][0]["name"]
```

---

## Looping Through Nested Data

If you have a list of dictionaries:

```python
students = [
    {"id": "S101", "name": "Jordan"},
    {"id": "S102", "name": "Casey"},
    {"id": "S103", "name": "Riley"}
]
```

You can loop through it:

```python
for student in students:
    print(student["name"])
```

To find one student:

```python
for student in students:
    if student["id"] == "S102":
        return student
```

To collect matching students:

```python
results = []

for student in students:
    if student["name"].startswith("J"):
        results.append(student)

return results
```

---

## The Filter and Collect Pattern

A common route pattern is:

```python
results = []

for item in items:
    if item_matches_condition:
        results.append(item)

return results
```

Example:

```python
@app.get("/students/year/{year}")
def get_students_by_year(year: int):
    results = []

    for student in students:
        if student["year"] == year:
            results.append(student)

    return results
```

This is useful when you need to search through many records and return all matches.

---

## Validating Input

You should not assume that the user sent correct data.

For example, if a route needs a `"name"` field, check for it:

```python
@app.post("/users")
def create_user(user: dict):
    if "name" not in user:
        raise HTTPException(status_code=400, detail="Name is required.")

    return {"message": "User created"}
```

You can also check the data type:

```python
if "age" not in user or not isinstance(user["age"], int):
    raise HTTPException(status_code=400, detail="Age must be an integer.")
```

---

## Common Validation Examples

Check if a field exists:

```python
if "email" not in user:
    raise HTTPException(status_code=400, detail="Email is required.")
```

Check if a field is a string:

```python
if not isinstance(user["email"], str):
    raise HTTPException(status_code=400, detail="Email must be a string.")
```

Check if a field is a list:

```python
if "tags" not in item or not isinstance(item["tags"], list):
    raise HTTPException(status_code=400, detail="Tags must be a list.")
```

Check if a number is positive:

```python
if user["age"] <= 0:
    raise HTTPException(status_code=400, detail="Age must be positive.")
```

Check for duplicates:

```python
if user_id in users:
    raise HTTPException(status_code=409, detail="User already exists.")
```

---

## Raising HTTP Errors

FastAPI uses `HTTPException` to return error responses.

Import it first:

```python
from fastapi import HTTPException
```

Example:

```python
raise HTTPException(status_code=404, detail="User not found.")
```

This sends a JSON error response like:

```json
{
  "detail": "User not found."
}
```

---

## Common HTTP Status Codes

| Status Code | Meaning | Use When |
|---|---|---|
| `200` | OK | The request worked |
| `201` | Created | A new item was created |
| `400` | Bad Request | The user sent invalid data |
| `401` | Unauthorized | The user is not logged in |
| `403` | Forbidden | The user is logged in but not allowed |
| `404` | Not Found | The requested item does not exist |
| `409` | Conflict | The request conflicts with existing data |
| `500` | Server Error | Something went wrong on the server |

Example 400:

```python
raise HTTPException(status_code=400, detail="Invalid request.")
```

Example 404:

```python
raise HTTPException(status_code=404, detail="Item not found.")
```

Example 409:

```python
raise HTTPException(status_code=409, detail="Item already exists.")
```

---

## Returning a 201 Created Response

If you create something new, you may want to return status code `201`.

```python
@app.post("/users", status_code=201)
def create_user(user: dict):
    return {
        "message": "User created",
        "user": user
    }
```

---

## Full Example: Create and Get Users

```python
from fastapi import FastAPI, HTTPException

app = FastAPI()

users = {
    "1": {
        "name": "Jordan",
        "email": "jordan@example.com"
    }
}

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: str):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found.")

    return users[user_id]

@app.post("/users", status_code=201)
def create_user(body: dict):
    if "user_id" not in body:
        raise HTTPException(status_code=400, detail="user_id is required.")

    if "name" not in body:
        raise HTTPException(status_code=400, detail="name is required.")

    if "email" not in body:
        raise HTTPException(status_code=400, detail="email is required.")

    user_id = body["user_id"]

    if user_id in users:
        raise HTTPException(status_code=409, detail="User already exists.")

    users[user_id] = {
        "name": body["name"],
        "email": body["email"]
    }

    return {
        "user_id": user_id,
        "user": users[user_id]
    }
```

---

## Testing POST Routes with JSON

You can test a POST route using Swagger UI or `curl`.

If your app is running with:

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

FastAPI gives you an interactive page where you can test routes.

You can also use `curl`:

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"user_id": "2", "name": "Casey", "email": "casey@example.com"}'
```

---

## Route Design Tips

### Use plural nouns for collections

Good:

```text
/users
/products
/courses
```

Less ideal:

```text
/getUsers
/createProduct
```

The HTTP method already describes the action.

---

### Use path parameters for specific resources

```text
GET /users/5
GET /products/12
GET /courses/CIS1713
```

---

### Use query parameters for filters

```text
GET /users?major=CIS
GET /products?category=books
GET /courses?credits=3
```

---

### Use request bodies for complex data

```text
POST /users
POST /search
PUT /users/5
PATCH /users/5
```

---

## GET vs POST

Use `GET` when you are only retrieving data.

```python
@app.get("/users")
def get_users():
    return users
```

Use `POST` when the user sends data in the request body.

```python
@app.post("/users")
def create_user(user: dict):
    return user
```

A simple rule:

- `GET`: Data usually comes from the URL
- `POST`: Data usually comes from the JSON body

---

## Common Beginner Mistakes

### 1. Forgetting to import `HTTPException`

Incorrect:

```python
raise HTTPException(status_code=404, detail="Not found")
```

without importing it.

Correct:

```python
from fastapi import HTTPException
```

---

### 2. Misspelling `status_code`

Incorrect:

```python
raise HTTPException(statuscode=400, detail="Bad request")
```

Correct:

```python
raise HTTPException(status_code=400, detail="Bad request")
```

---

### 3. Treating a list like a dictionary

Incorrect:

```python
students["name"]
```

if `students` is a list.

Correct:

```python
students[0]["name"]
```

or:

```python
for student in students:
    print(student["name"])
```

---

### 4. Treating a dictionary like a list

Incorrect:

```python
student[0]
```

if `student` is a dictionary.

Correct:

```python
student["name"]
```

---

### 5. Returning too much data

Sometimes the original data has more information than the route should return.

Instead of returning the whole object:

```python
return student
```

You may need to build a new dictionary:

```python
return {
    "name": student["name"],
    "major": student["major"]
}
```

---

### 6. Forgetting to return something

Every route should return a response.

Incorrect:

```python
@app.get("/hello")
def hello():
    message = "Hello"
```

Correct:

```python
@app.get("/hello")
def hello():
    message = "Hello"
    return {"message": message}
```

---

## Simple Route Planning Checklist

Before writing a route, ask:

1. What HTTP method should I use?
2. What should the URL be?
3. Does the route need path parameters?
4. Does the route need query parameters?
5. Does the route need a JSON body?
6. What fields are required?
7. What fields are optional?
8. What errors should be handled?
9. What exact shape should the response have?
10. What status code should the route return?

---

## Basic Route Template

```python
@app.post("/example")
def example_route(body: dict):
    # 1. Validate required fields
    if "required_field" not in body:
        raise HTTPException(status_code=400, detail="required_field is required.")

    # 2. Read values
    required_value = body["required_field"]
    optional_value = body.get("optional_field", "default")

    # 3. Do the main work
    result = {
        "required_value": required_value,
        "optional_value": optional_value
    }

    # 4. Return response
    return result
```

---

## Mental Model for Routes

Think of a route like a small machine:

```text
Request comes in
        ↓
FastAPI sends it to the matching function
        ↓
The function reads path/query/body data
        ↓
The function validates the data
        ↓
The function searches, creates, updates, or deletes something
        ↓
The function returns a dict/list
        ↓
FastAPI turns it into JSON
```

---

## Quick Summary

- JSON is a data format used to send information between clients and servers.
- In Python, JSON objects become dictionaries.
- JSON arrays become lists.
- FastAPI routes are functions connected to URLs.
- `GET` routes usually retrieve data.
- `POST` routes usually accept JSON bodies.
- Use path parameters for specific resources.
- Use query parameters for filtering.
- Use request bodies for larger or structured input.
- Always validate incoming data.
- Use `HTTPException` to return meaningful errors.
- Return dictionaries or lists, and FastAPI converts them to JSON automatically.
