---
layout: page
title: "3. Sample application"
---
# 3. Sample application: StudyVault
A study-notes service: students register, log in, save and search notes, upload files, and let an AI assistant work with their notes through MCP.

## Source, licence and how to run
| | |
|---|---|
| Source | [https://github.com/USER/studyvault] |
| Origin | Written for this project with AI assistance (see Declaration), following the official FastAPI tutorial (FastAPI, n.d.-a) and the MCP Python SDK documentation (Model Context Protocol, 2026). No code copied from third-party repositories. |
| Licence | MIT |
| Stack | Python 3.12+, FastAPI, Uvicorn, Pydantic 2, SQLite, PyJWT, MCP SDK 2.3 |
| Size | ~800 lines of Python in 12 modules + 23 automated tests |
| Run | `pip install -r requirements-dev.txt` → `uvicorn app.main:app --reload` |
| Live | [https://studyvault-xxxx.onrender.com] |

## API endpoints
| Method and path | Purpose | Auth |
|---|---|---|
| `POST /auth/register` | Create account | – |
| `POST /auth/token` | Log in, get JWT | – |
| `GET /auth/me` | Current user | JWT |
| `POST/GET /notes`, `DELETE /notes/{id}` | Create, list, delete notes | JWT |
| `GET /notes/search?q=`, `GET /notes/stats` | Ranked search, statistics | JWT |
| `POST/GET /files`, `GET /files/{id}` | Upload, list, download | JWT |
| `GET /async/demo?mode=`, `GET /async/project-stats` | Concurrency demo, live stats | – |
| `POST /mcp/` | MCP endpoint (JSON-RPC, Streamable HTTP) | JWT |
| `GET /docs`, `GET /health` | Swagger UI, health check | – |

## 3.1 Overall design
![Overall flow](img/flow_overall.png)
Uvicorn receives every request and FastAPI routes it. REST requests pass through Pydantic validation and dependency injection (database connection, current user) into `services.py`. MCP requests pass a JWT guard and then call the *same* service functions, so the AI and the web page see the same data. `errors.py` turns any exception into JSON.

## 3.2 Connecting database and authentication
![Authentication flow](img/flow_auth.png)
**Database.** SQLite via Python's built-in `sqlite3`, with three tables (`users`, `notes`, `files`), foreign keys enforced and `ON DELETE CASCADE`. `init_db()` creates the tables at start-up (lifespan hook), and `get_db()` opens one connection per request. All SQL uses `?` placeholders, which prevents SQL injection.

**Authentication.** Passwords are stored only as a random salt plus a PBKDF2-SHA256 hash (200,000 iterations), compared in constant time. Login follows the OAuth2 password flow and returns a JWT signed with HMAC-SHA256 that expires after 30 minutes. Missing, tampered or expired tokens get 401.

**Output**

    POST /auth/register {"username":"alice","password":"secret~+removed"} → 201 {"id":1,"username":"alice"}
    POST /auth/register (same again) → 409 {"detail":"Username already taken"}
    POST /auth/token username=alice&password=secret~+removed → 200 {"access_token":"eyJhbGciOi…","token_type":"bearer"}
    GET /auth/me (Bearer token) → 200 {"id":1,"username":"alice"}
    GET /auth/me (Bearer bad.token) → 401 {"detail":"Invalid or expired token"}

![Auth screenshot](img/s3_auth.png)

## 3.3 File uploading
![Upload flow](img/flow_upload.png)
The name is checked (no path characters, allowed extensions only) and the file is stored under a random UUID name. It is read in 64 KB chunks and rejected as soon as it exceeds 2 MB, without loading it all into memory. `finally` deletes partial files, metadata goes into `files`, and a background task logs the upload after the response is sent.

**Output**

    POST /files (hello.txt, 11 bytes) → 201 {"id":1,"original_name":"hello.txt","size_bytes":11,"uploaded_at":"…"}
    POST /files (virus.exe) → 422 {"error":"FileRejectedError","detail":"'.exe' is not allowed (allowed: .jpg, .md, .pdf, .png, .txt)","path":"/files"}
    POST /files (3 MB png) → 422 {"error":"FileRejectedError","detail":"File is larger than 2 MB","path":"/files"}
    GET /files/1 → file download hello.txt

![Upload screenshot](img/s5_upload.png)

## 3.4 Model Context Protocol
![MCP flow](img/flow_mcp.png)
Four functions decorated with `@mcp.tool()` become MCP tools. The SDK turns their type hints and docstrings into JSON schemas, so an AI knows what to call. The server is mounted at `/mcp` using Streamable HTTP. `JWTGuard` requires the same JWT as the REST API, so an AI only sees the notes of the token's owner.

| Tool | Arguments | Returns |
|---|---|---|
| `search_notes` | `query: str, limit: int = 5` | Ranked matches with scores |
| `list_notes` | `sort: str = "newest"` | All notes |
| `add_note` | `title, body, tags` | The saved note |
| `get_stats` | – | Counts and top tags |

**Output** (from a real MCP client session)

    POST /mcp/ without token → 401 {"error":"Unauthorized","detail":"missing bearer token"}
    tools/list → ['search_notes', 'list_notes', 'add_note', 'get_stats']
    tools/call search_notes {"query":"recursion"} → {"note":{"id":1,"title":"Recursion basics",…,"tags":["python","recursion"]},"score":…}
    tools/call add_note {"title":"MCP","body":"added via MCP","tags":["AI"]} → {"id":3,"title":"MCP","body":"added via MCP","tags":["ai"],…}
    tools/call get_stats {} → {"notes":3,"files":0,"total_upload_kb":0.0,"top_tags":["python","recursion","fastapi"]}

![MCP Inspector](img/s8_mcp.png)

## 3.5 Asynchronous requests
![Async flow](img/flow_async.png)
`/async/demo` runs three simulated 1-second I/O jobs: with `asyncio.gather` they overlap (≈1 s), and awaited one by one they add up (≈3 s). `/async/project-stats` fetches GitHub and PyPI data concurrently with a 5-second timeout. If one API fails, its entry reports the error and the others still return.

**Output**

    GET /async/demo?mode=concurrent → {"mode":"concurrent","elapsed_seconds":1.0,"results":[…3 jobs…]}
    GET /async/demo?mode=sequential → {"mode":"sequential","elapsed_seconds":3.0,…}
    GET /async/project-stats → {"elapsed_seconds":[x],"fastapi_stars":[x],"mcp_python_sdk_stars":[x],"fastapi_latest_version":"[x]"}

![Async screenshot](img/s6_async.png)

## 3.6 Error handling
![Error flow](img/flow_errors.png)
Errors the client can fix get specific messages. Unexpected errors are logged with a full traceback for developers but shown only as "Something went wrong.", so internals never leak. `/boom` (division by zero) demonstrates this.

**Output**

    POST /notes {"title":"","body":""} → 422 {"error":"ValidationError","detail":[{"field":"title","message":"String should have at least 1 character"},{"field":"body",…}]}
    DELETE /notes/999999 → 404 {"error":"NotFoundError","detail":"Note 999999 not found","path":"/notes/999999"}
    GET /boom → 500 {"error":"InternalServerError","detail":"Something went wrong."}

![Errors screenshot](img/s7_errors.png)

## 3.7 Web hosting on a free server
Deployed on Render's free web service via `render.yaml`. Render installs the requirements, runs `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, generates `SECRET_KEY`, checks `/health` and provides HTTPS. Free-tier limits: the service sleeps after 15 minutes idle (about a minute to wake), and the filesystem is ephemeral, so the SQLite data and uploads reset on restart (Render, n.d.). Moving to Render's free PostgreSQL would only change `database.py`.
![Render](img/s9_render.png)

## 3.8 Testing
23 automated tests (`pytest -q`) cover hashing, JWT expiry and tampering, the relevance expression, sorting, search, statistics, upload rules, foreign keys, MCP tool registration and every REST endpoint with its error cases.
![Tests](img/s10_tests.png)