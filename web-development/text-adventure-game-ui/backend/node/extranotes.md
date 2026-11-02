# Extra Notes

## Part 1: How a Web Request Works

### Client and server

- The **client** (for example, a browser or `curl`) sends requests.
- The **server** (for example, the Node.js backend on port `3000`) listens for requests and sends responses.

### HTTP basics

An HTTP request can include:

- **Method** — the action, such as `GET`, `POST`, `PUT`, or `DELETE`.
- **Path** — the endpoint being requested.
- **Headers** — metadata, such as `Content-Type: application/json`.
- **Body** — an optional data payload.

An HTTP response includes:

- **Status code** — a three-digit code indicating the result:
  - `2xx`: success
  - `4xx`: client error
  - `5xx`: server error
- **Headers** — metadata about the response.
- **Body** — the returned data, often formatted as JSON.

### Express routes

Express route handlers use:

- `req` for request data, such as the body, parameters, and headers.
- `res` for sending a response, using methods such as `res.status().json()`.

## Part 2: The Big Idea — Who Are You?

### Authentication and authorization

- **Authentication** proves who you are, such as logging in with a username and password.
- **Authorization** determines what you are allowed to do, such as checking whether `bison42` can access `bison42`'s saved game.

### Statelessness and tokens

HTTP is stateless, so the server does not automatically remember previous requests. Rather than sending a password with every request, the client exchanges credentials for a **token**—like a wristband—and sends that token with later requests.

### JSON Web Tokens (JWTs)

A JWT is a signed token format containing information about identity and expiration. The client sends it with protected requests using the `Authorization: ******` header.

## Part 3: Passwords and Hashing

### One-way hashing

Servers should not store plain-text passwords. They store irreversible **hashes**—like digital fingerprints—instead.

### Why fast hashes such as SHA-256 are unsuitable for passwords

Fast hashing algorithms make it easier for attackers to:

- Use precomputed lookup tables (rainbow tables).
- Identify matching passwords across accounts.
- Try billions of guesses per second.

### bcrypt security

- **Salt:** A unique, random value added to each password before hashing. This ensures that identical passwords produce different hashes.
- **Cost factor:** A configurable setting that deliberately slows hash generation to make brute-force attacks more difficult.
- **Anatomy:** A bcrypt hash such as `$2b$10$[salt][hash]` encodes the bcrypt version, cost factor, 22-character salt, and 31-character hash in one string.

### Registration flow

Registration typically:

1. Validates the input.
2. Prevents duplicate accounts.
3. Hashes the password with bcrypt.
4. Saves the user record to storage.
5. Returns `201 Created` without returning the password.

## Part 4: Login

### Login flow

For `POST /api/auth/login`, the server looks up the user, verifies the password with `bcrypt.compareSync()`, and issues a signed JWT if the credentials are valid.

### Timing and error security

Unknown usernames and incorrect passwords should return the same response: `401 Unauthorized` with `"Invalid credentials"`. This helps prevent attackers from discovering which usernames are valid.

### Token issuance

`jwt.sign()` creates a token by:

1. Adding the payload (for example, `{ username }`).
2. Signing it with `JWT_SECRET`.
3. Setting an expiration time (`exp`), which defaults to 24 hours.
