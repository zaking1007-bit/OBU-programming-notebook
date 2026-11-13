# Containers Tutorial: Packaging Your Backends with Docker

In this tutorial you package your FastAPI server and your Node.js server as **Docker images**, run each one as a **container**, and then start both together with one command. This is the first step of moving the game to AWS (PRD **FR-AWS-01**, Milestone 11): AWS runs containers, so before anything goes to the cloud, it has to run in a container on your laptop.

You'll do this tutorial **in class on Wednesday, November 11**, in one 50-minute period. Finish the [Prerequisites](#before-you-start-prerequisites) **before class**. Installing Docker Desktop and downloading the two base images takes 10–20 minutes, and that time isn't in the class schedule.

| Part | Time | What you'll do |
|---|---|---|
| 0 | 3 min | Check that Docker is running |
| 1 | 15 min | Build and run an image of your FastAPI server |
| 2 | 15 min | Build and run an image of your Node.js server, and keep its data in a volume |
| 3 | 12 min | Start both servers with Docker Compose and play the game |
| 4 | 5 min | Commit your work |

Tasks marked **(optional)** are for when you finish early.

### How each task works

Each task has up to four steps, the same as in the authentication tutorial:

- **Do:** run a command or write a file.
- **Predict:** before you run it, write down what you think will happen.
- **Check:** what you should see.
- **Write down:** a short question to answer in your notes. The questions in [Part 6](#part-6-check-your-understanding) are the same kind.

### Where you work

Every command runs in a **Bash terminal** (Terminal on macOS, **Git Bash** on Windows), starting from **your own project folder**:

```
web-development/text-adventure-game-ui/      ← "your project folder"; compose.yaml goes here
├── backend/
│   ├── fastapi/                              ← Dockerfile + .dockerignore go here (Part 1)
│   └── node/                                 ← Dockerfile + .dockerignore go here (Part 2)
└── ui/
```

You'll create five new files: two `Dockerfile`s, two `.dockerignore` files and one `compose.yaml`. You don't change any of your existing code.

---

## Before You Start: Prerequisites

Do these before class.

### 1. Install Docker Desktop

Download **Docker Desktop** from [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/) and install it. It's free for students and education.

- **macOS:** pick the download for your chip: **Apple silicon** (M1, M2, M3, M4…) or **Intel**. Not sure? Apple menu → About This Mac.
- **Windows:** the installer asks to turn on **WSL 2**. Say yes, and restart if it asks. Keep using **Git Bash** for the commands in this tutorial. Git Bash changes anything that looks like a path (such as `/app/data`) into a Windows path, which breaks some Docker commands. Turn that off for good by running this once:

  ```bash
  echo 'export MSYS_NO_PATHCONV=1' >> ~/.bashrc
  ```

  Then close and reopen Git Bash. This setting stays on for every later Git Bash session. We want that: in Week 2 the AWS CLI needs names that start with `/` (such as log group `/ecs/odyssey`) left alone too. Its one side effect: if you ever pass a `/c/Users/...`-style path to a Windows program, write it the Windows way (`C:/Users/...`) instead. To undo it, delete that line from `~/.bashrc`.

Open Docker Desktop once and wait until it says **Engine running**. You can skip signing in.

### 2. Check that it works

```bash
docker --version
docker run --rm hello-world
```

**Check:** the second command prints `Hello from Docker!`. If it says `Cannot connect to the Docker daemon`, Docker Desktop isn't running: open it and wait for **Engine running**.

### 3. Download the two base images

These are about 100 MB together. Downloading them at home keeps 25 laptops from downloading them over the campus Wi-Fi at the same moment:

```bash
docker pull python:3.12-slim
docker pull node:24-slim
```

### 4. Check that both servers still work without Docker

You need a working `.env` file in **each** backend folder. Both must have the **same** `JWT_SECRET` (you set these up in Milestone 7):

| File | Must contain |
|---|---|
| `backend/fastapi/.env` | `JWT_SECRET=...` |
| `backend/node/.env` | `PORT=3000`, `JWT_SECRET=...` (the same secret), `JWT_EXPIRY=24h` |

Write the values **without quotes**: `JWT_SECRET=abc123`, not `JWT_SECRET="abc123"`. Docker reads quotes as part of the value.

Start each server the usual way (`uvicorn main:app --reload` and `npm start`), check that `curl http://localhost:8000/` and `curl http://localhost:3000/` both answer, then **stop both servers with Ctrl+C**. In class, Docker needs ports 8000 and 3000 free.

---

## Part 0: Check That Docker Is Running

### Task 0.1: Ready to go

**Do:**

```bash
docker version
docker images
```

**Check:** `docker version` shows a **Client** and a **Server** section. `docker images` lists `python` (tag `3.12-slim`) and `node` (tag `24-slim`). If either image is missing, run its `docker pull` from the Prerequisites now.

---

## Part 1: Your FastAPI Server in a Container

### Three words first

| Word | What it is | Analogy |
|---|---|---|
| **Image** | A read-only package holding your code, the Python or Node it needs, its libraries, and the command that starts it | A recipe card with the ingredients already measured |
| **Container** | A running copy of an image. You can start many containers from one image | A dish made from the recipe |
| **Dockerfile** | The text file that says how to build an image, one step per line | Writing the recipe card |

A container is **not** a whole virtual computer. It's an ordinary program on your laptop that Docker fences off, so it sees only its own files, its own libraries and its own network ports.

### Task 1.1: Keep secrets out of the image

Docker copies your folder into the image. A **`.dockerignore`** file lists what it must **not** copy, just as `.gitignore` lists what Git must not commit.

**Do:** create `backend/fastapi/.dockerignore` with:

```
# Never put secrets in an image: settings arrive at run time with --env-file
.env
# Python caches and local virtual environments
__pycache__/
*.pyc
.pytest_cache/
.venv/
venv/
# Tests run on your laptop, not in the image the server runs from
tests/
# Not needed to run the server
.git
.DS_Store
Dockerfile
.dockerignore
```

**Write down:** an image can be copied to other computers and uploaded to servers. Why would putting `.env` in it be a problem?

### Task 1.2: Write the Dockerfile

**Do:** create `backend/fastapi/Dockerfile` (capital **D**, **no** file extension) with:

```dockerfile
# Start from an image that already has Python installed
FROM python:3.12-slim

# Every command after this runs inside /app in the image
WORKDIR /app

# Copy only the dependency list first, so this slow step is cached
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the code and the JSON data files
COPY . .

# Don't run the server as root (the administrator)
RUN useradd --no-create-home appuser
USER appuser

# The port the server listens on
EXPOSE 8000

# 0.0.0.0 = accept connections from outside the container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

What each instruction does:

| Instruction | Meaning |
|---|---|
| `FROM` | The image to start from. `python:3.12-slim` is a small Linux system with Python 3.12 already installed |
| `WORKDIR` | Make `/app` the current folder inside the image (it's created if it doesn't exist) |
| `COPY <from> <to>` | Copy files from your folder into the image |
| `RUN` | Run a command **while building** the image. Here, install your libraries |
| `USER` | Run everything after this, including the server, as an ordinary user instead of `root`, the all-powerful administrator. `useradd` on the line before creates that user |
| `EXPOSE` | Note which port the server uses. It doesn't open anything by itself |
| `CMD` | The command that runs **when a container starts** |

Two details are different from how you run the server on your laptop:

- **`--host 0.0.0.0`**: by default uvicorn listens only on `127.0.0.1`, which accepts connections from inside the same computer. Inside a container, "the same computer" is the container itself, so even Docker's port forwarding from your laptop couldn't reach it. `0.0.0.0` means "listen on all of the container's network connections," so forwarded traffic gets in. It does **not** put your server on the internet by itself: who can actually reach it is still decided by which ports you publish (`-p`, next task) and, in AWS, by firewall rules called security groups.
- **No `--reload`**: an image is a finished product. Nobody edits files inside it, so there's nothing to watch.

**Windows:** if your editor saved the file as `Dockerfile.txt`, rename it. In VS Code, check the file name in the Explorer panel.

### Task 1.3: Build the image

**Do:**

```bash
cd backend/fastapi
docker build -t odyssey-fastapi .
```

`-t odyssey-fastapi` names (tags) the image. The `.` at the end means "build from this folder."

**Check:** the build ends without a red `ERROR`, and you see each Dockerfile step go by (`[2/5] WORKDIR /app`, `[4/5] RUN pip install ...`). Then:

```bash
docker images odyssey-fastapi
```

shows your image and its size.

**If the build fails at `pip install`:** read the error. It's usually a typo in `requirements.txt`, or a library listed there with a version that doesn't exist.

### Task 1.4: Run it

**Do:**

```bash
docker run --rm -p 8000:8000 --env-file .env --name fastapi odyssey-fastapi
```

| Part | Meaning |
|---|---|
| `--rm` | Delete the container when it stops (the image stays) |
| `-p 8000:8000` | **Publish** a port: connections to port 8000 **on your laptop** go to port 8000 **in the container**. Written `laptop:container` |
| `--env-file .env` | Give the container the settings in your `.env` as environment variables. The file itself stays outside the image |
| `--name fastapi` | A name to refer to this container by |
| `odyssey-fastapi` | The image to run |

**Check:** you see uvicorn's startup lines, ending with `Uvicorn running on http://0.0.0.0:8000`, and **no** `WARNING: JWT_SECRET is not set` line. Leave it running. In a **second terminal**:

```bash
curl http://localhost:8000/
curl http://localhost:8000/api/map/landmarks
```

**Check:** the same answers you get when you run uvicorn yourself.

**If you see `port is already allocated`:** something else is using port 8000, most likely your own uvicorn from the Prerequisites. Stop it with Ctrl+C in its terminal and run the `docker run` command again.

**Write down:** what would change if you ran it with `-p 9000:8000`? Which URL would you use?

### Task 1.5: Watch the cache

**Predict:** you change one line of `main.py` and build again. Does Docker run `pip install` again?

**Do:** stop the container (Ctrl+C in its terminal). Add a comment anywhere in `main.py`, such as `# cache test`, then:

```bash
docker build -t odyssey-fastapi .
```

**Check:** the `COPY requirements.txt` and `RUN pip install` steps say **`CACHED`**, and the build takes a second or two. Only the steps from `COPY . .` onward ran again.

Steps that add or change files (`RUN`, `COPY`) each make a **layer**: a saved snapshot of what that step changed. Other instructions, such as `CMD`, `EXPOSE` and `USER`, only record settings. Docker keeps every step's result in a **build cache** and reuses it if the step itself is unchanged, **every step before it** was reused, and, for `COPY`, the files being copied are unchanged. `requirements.txt` didn't change, so the slow install was reused. `main.py` did change, so `COPY . .` and every step after it ran again. That's why the Dockerfile copies `requirements.txt` on its own, **before** `COPY . .`.

**Do:** remove the comment from `main.py`.

**Write down:** if the Dockerfile had `COPY . .` **before** `RUN pip install`, what would happen to the build time every time you changed `main.py`?

### Task 1.6: Forget `0.0.0.0` (optional)

**Do:** run the image, but replace its `CMD` with one that leaves out `--host`. Anything after the image name replaces the `CMD`:

```bash
docker run --rm -p 8000:8000 --env-file .env odyssey-fastapi uvicorn main:app --port 8000
```

In your second terminal, run `curl http://localhost:8000/`.

**Check:** curl fails with `Connection reset by peer` (or `Empty reply from server`), and the server's log says `Uvicorn running on http://127.0.0.1:8000`. The server is running, but only for connections from inside its own container. Stop it with Ctrl+C.

---

## Part 2: Your Node.js Server in a Container

### Task 2.1: The Node `.dockerignore`

**Do:** create `backend/node/.dockerignore` with:

```
# Never put secrets in an image
.env
# npm ci installs a fresh copy inside the image
node_modules/
# Accounts and saves are data, not code: they don't belong in the image
data/*.json
# Tests aren't needed to run the server
__tests__/
coverage/
jest.config.js
jest.setup.js
# Not needed to run the server
*.md
.git
.DS_Store
Dockerfile
.dockerignore
```

**Write down:** why leave out `node_modules/` when the server needs those libraries to run? (Hint: look at the `RUN` line in the next task.)

### Task 2.2: The Node Dockerfile

**Do:** create `backend/node/Dockerfile` with:

```dockerfile
# Start from the current Node.js LTS release
FROM node:24-slim

WORKDIR /app

# Dependencies first, so npm ci is cached until package*.json changes
COPY package.json package-lock.json ./
RUN npm ci --omit=dev

# Then the code
COPY src ./src

# users.json and sessions.json live in /app/data.
# The node user (not root) must be able to write there
ENV DATA_DIR=/app/data
RUN mkdir -p /app/data && chown node:node /app/data

# Don't run the server as root
USER node

EXPOSE 3000
CMD ["node", "src/server.js"]
```

New things compared with the FastAPI Dockerfile:

| Instruction | Meaning |
|---|---|
| `npm ci --omit=dev` | Install **exactly** the versions in `package-lock.json`, skipping the `devDependencies` (jest, nodemon) that only matter while developing |
| `ENV DATA_DIR=/app/data` | Set an environment variable in the image. The Node server already reads `DATA_DIR` to decide where `users.json` and `sessions.json` go |
| `USER node` | Same idea as `appuser` in the FastAPI image, but the Node base image already has an ordinary user named `node`, so there's no `useradd`. If someone ever breaks into the server through a bug, they get only that user's limited rights, not the administrator's |

### Task 2.3: Build, run, register

**Do:**

```bash
cd ../node
docker build -t odyssey-node .
docker run --rm -p 3000:3000 --env-file .env --name node odyssey-node
```

**Check:** `Node.js Backend running on port 3000`, and no `WARNING` line.

In your second terminal, register a user and log in:

```bash
curl -s -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "dockerbison", "password": "container1", "email": "dockerbison@okbu.edu"}'

curl -s -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "dockerbison", "password": "container1"}'
```

**Check:** `User registered successfully`, then `Login successful` with a token.

### Task 2.4: Where did my user go?

**Predict:** you stop the container and start a new one from the same image. Can `dockerbison` still log in?

**Do:** stop the server (Ctrl+C). Because of `--rm`, the container is deleted. Run the same `docker run` command again, then run the **login** command again.

**Check:** `{"error":"Invalid credentials"}`. The user is gone.

`users.json` was written **inside the container**. A container's files last only as long as the container, and `--rm` deleted it. A fresh container starts from the image, and the image has no `users.json` (your `.dockerignore` made sure of that).

**Write down:** your FastAPI server forgets games when it restarts too, but for a different reason. What's the difference? (Hint: where does FastAPI keep a player's game?)

### Task 2.5: Keep the data in a volume

A **volume** is storage that Docker keeps **outside** any container. You attach it to a folder in the container, and whatever the container writes there survives when the container is deleted.

**Do:** stop the server (Ctrl+C) and start it with a volume named `odyssey-data` attached to `/app/data`:

```bash
docker run --rm -p 3000:3000 --env-file .env -v odyssey-data:/app/data --name node odyssey-node
```

Register `dockerbison` again (the register command from Task 2.3). Then stop the server, start it **with the same `-v` option**, and log in.

**Check:** `Login successful`. The user survived, because it lived in the volume, not in the container.

**Do:** stop the server with Ctrl+C.

**Write down:** when the game runs on AWS, containers are stopped and replaced all the time. What will we use instead of a volume to keep users and saves? (The PRD's FR-AWS-04 tells you.)

### Task 2.6: Look inside (optional)

**Do:** start the server again (the Task 2.5 command), and in your second terminal run:

```bash
docker exec -it node sh
```

You now have a shell **inside** the running container. Try `whoami`, `ls -la /app`, `ls /app/data` and `cat /app/data/users.json`. Is there a `.env` file in `/app`? Type `exit` to leave, then stop the server.

---

## Part 3: Both Servers with One Command

Starting two containers with long `docker run` commands, in two terminals, every time, gets old fast. **Docker Compose** reads one file that describes both containers and starts them together.

### Task 3.1: Write `compose.yaml`

**Do:** go back to your project folder (`cd ../..`) and create `compose.yaml` there with:

```yaml
name: odyssey

services:
  fastapi:
    build: ./backend/fastapi
    ports:
      - "8000:8000"
    env_file: ./backend/fastapi/.env

  node:
    build: ./backend/node
    ports:
      - "3000:3000"
    env_file: ./backend/node/.env
    volumes:
      - node-data:/app/data

volumes:
  node-data:
```

Compare it with your `docker run` commands. Each service has the same pieces:

| In `compose.yaml` | Same as in `docker run` |
|---|---|
| `build: ./backend/fastapi` | `docker build` in that folder |
| `ports: - "8000:8000"` | `-p 8000:8000` |
| `env_file: ./backend/fastapi/.env` | `--env-file .env` |
| `volumes: - node-data:/app/data` | `-v odyssey-data:/app/data` |

Each service reads **its own** `.env`. The only setting the two files must share is `JWT_SECRET`.

**YAML** is a settings-file format where **indentation matters**. Use spaces, never tabs, and line the keys up exactly as shown.

### Task 3.2: Start everything

**Do:**

```bash
docker compose up --build
```

`--build` rebuilds any image whose files changed. The first time, it builds both images.

**Check:** log lines from both servers, each line prefixed with its service name (`fastapi-1 |`, `node-1 |`). In your second terminal, `curl http://localhost:8000/` and `curl http://localhost:3000/` both answer.

### Task 3.3: Play the game

**Do:** start your frontend the way you normally do. It still calls `http://localhost:8000` and `http://localhost:3000`, and Compose published both ports, so you don't change the frontend at all. Register (or log in), play for a minute, and save.

**Check:** the game works exactly as it did without Docker. Watch the Compose terminal: each click shows up as a log line from `fastapi-1` or `node-1`.

**Write down:** your frontend isn't in a container, and it doesn't know the servers are. Why doesn't it need to know?

### Task 3.4: Down and up again

**Predict:** you remove both containers and start new ones. Which of these survive: your account, your Node save, your current position in the FastAPI game?

**Do:** stop Compose with Ctrl+C, then:

```bash
docker compose down
docker compose up
```

Log in again in the frontend.

**Check:** your account and your Node save survived (they're in the `node-data` volume). Your FastAPI game started over, because FastAPI keeps games in memory, and the memory went with the old container.

`docker compose down` removes the containers but keeps volumes. (`docker compose down -v` would delete the volume too, and with it every account.)

---

## Part 4: Commit Your Work

### Task 4.1: Check before you commit

**Do:** stop Compose (Ctrl+C), run `docker compose down`, then:

```bash
git status
```

**Check:** the five new files are listed:

- `compose.yaml`
- `backend/fastapi/Dockerfile` and `backend/fastapi/.dockerignore`
- `backend/node/Dockerfile` and `backend/node/.dockerignore`

**Neither `.env` file is listed.** If one is, **stop**: don't commit. Your `.gitignore` should contain `.env`; ask for help.

**Do:**

```bash
git add compose.yaml backend/fastapi/Dockerfile backend/fastapi/.dockerignore \
        backend/node/Dockerfile backend/node/.dockerignore
git commit -m "Package both backends as Docker images (FR-AWS-01)"
git push
```

### What's due by Friday, November 13

- [ ] The five files above are committed and pushed.
- [ ] `docker compose up --build`, run from your project folder, starts both servers with no `WARNING: JWT_SECRET is not set` line.
- [ ] You can register, log in, play and save through your frontend while both servers run in containers.

This completes **FR-AWS-01** for Milestone 11.

---

## Part 5: When Something Goes Wrong

| You see | Likely cause | Fix |
|---|---|---|
| `Cannot connect to the Docker daemon` | Docker Desktop isn't running | Open Docker Desktop and wait for **Engine running** |
| `port is already allocated` | Your own `uvicorn` or `npm start`, or an earlier container, is using the port | Ctrl+C the other server. List containers with `docker ps` and stop one with `docker stop <name>` |
| `failed to read dockerfile` | The file is named `dockerfile.txt`, `Dockerfile.txt`, or is in the wrong folder | Rename it to exactly `Dockerfile`, in the folder you build from |
| `WARNING: JWT_SECRET is not set` | `--env-file` (or `env_file:`) is missing, or points at the wrong file | Check the path. For `docker run`, run it from the folder that holds `.env` |
| Every token gets `401` from FastAPI | The two `.env` files have different `JWT_SECRET`s, or one has quotes around the value | Make them identical, with no quotes |
| `Connection reset by peer` or `Empty reply from server` | The server only listens on `127.0.0.1` inside the container | Use `--host 0.0.0.0` in the FastAPI `CMD` |
| `npm ci` fails: `package-lock.json` missing or out of sync | The lock file is missing, or `package.json` was edited without running `npm install` | Run `npm install` on your laptop, commit `package-lock.json`, build again |
| Node logs `Error saving users: ... EACCES` | The `node` user can't write `/app/data` | Check the `mkdir ... chown` line is **before** `USER node` |
| Windows: an error mentioning `C:/Program Files/Git/app/data`, or `invalid volume specification` | Git Bash rewrote `/app/data` into a Windows path | Do the `MSYS_NO_PATHCONV=1` step in the [Prerequisites](#1-install-docker-desktop), reopen Git Bash, and run the command again |
| Windows: `the input device is not a TTY` on `docker exec -it` | An older Git Bash | Run `winpty docker exec -it node sh` instead |
| `mapping values are not allowed here` or `yaml: line ...` | An indentation mistake in `compose.yaml` | Use spaces, not tabs; compare each line with Task 3.1 |
| A code change doesn't show up | Compose reused the old image | Use `docker compose up --build` |

Useful commands:

| Command | What it does |
|---|---|
| `docker ps` | List running containers |
| `docker ps -a` | List all containers, including stopped ones |
| `docker images` | List images |
| `docker logs <name>` | Show a container's output |
| `docker stop <name>` | Stop a running container |
| `docker volume ls` | List volumes |
| `docker compose logs node` | Show one Compose service's output |

---

## Part 6: Check Your Understanding

### Vocabulary

| Term | Meaning |
|---|---|
| **Image** | A read-only package: code, runtime (Python or Node), libraries, and the start command |
| **Container** | A running copy of an image, fenced off from the rest of the computer |
| **Dockerfile** | The instructions for building an image, one step per line |
| **Layer** | A saved snapshot of the files one build step (`RUN` or `COPY`) added or changed. An image is a stack of layers |
| **Build cache** | Docker's saved results of earlier build steps, reused when a step, its inputs and every step before it are unchanged |
| **Base image** | The image a Dockerfile starts `FROM`, such as `python:3.12-slim` |
| **Tag** | The name and version of an image, such as `odyssey-node` or `node:24-slim` |
| **Registry** | A server that stores images for others to download. Docker Hub is one; on AWS we'll use **Amazon ECR** |
| **Publishing a port** | `-p laptop:container`: forwarding a port on your laptop to a port in the container |
| **Environment variable** | A named setting a program reads when it starts, such as `JWT_SECRET` |
| **Volume** | Storage Docker keeps outside any container, so its data survives the container |
| **Docker Compose** | A tool that starts several containers described in one `compose.yaml` file |
| **The cloud** | Computers, storage and other services you use on demand from a provider such as AWS, controlled through the internet and paid for by use. What "use" means depends on the service: by the hour, the second, the request or the month |

### Questions

1. What's the difference between an image and a container? Can you have two containers from one image?
2. A container and a virtual machine both keep programs apart. What does a virtual machine include that a container doesn't?
3. Why does the FastAPI Dockerfile copy `requirements.txt` and run `pip install` **before** `COPY . .`?
4. What's the difference between `RUN` and `CMD`? When does each one run?
5. Why does uvicorn need `--host 0.0.0.0` inside a container but not on your laptop?
6. Why do settings such as `JWT_SECRET` come in with `--env-file` instead of being written into the image?
7. You run `docker run -p 8080:3000 odyssey-node`. Which URL do you open on your laptop, and which port is the server listening on inside the container?
8. You registered a user, stopped the container, started a new one, and the user was gone. Why? Name two ways to keep it.
9. Why do both images switch to an ordinary user (`USER`) instead of running the server as `root`? Why does the Node image need the `chown` line and the FastAPI image doesn't?
10. After `docker compose down` and `up`, your account was still there but your FastAPI game had reset. Explain both halves.
11. *(From Friday's lecture)* In the **shared responsibility model**, name one thing AWS is responsible for and one thing **you** are responsible for in our deployment.
12. *(From Friday's lecture)* Scaling a cloud service down to zero running copies doesn't always stop the bill. Give an example from our project, and say what you have to do instead.
