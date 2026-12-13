---
layout: home
title: Home
---
# Python Web with FastAPI and the Model Context Protocol

A research report on Python as a language, FastAPI as its modern web framework, and MCP as the way AI assistants call into a web application, illustrated with one working sample application: **StudyVault**.

| | |
|---|---|
| Course | TPL6213 Programming Language Concepts |
| Language / framework | 5. Python Web · FastAPI (MCP) |
| Sample application | StudyVault: notes and file service with JWT login and an MCP server |
| Live deployment | [https://studyvault-xxxx.onrender.com] (Render free tier) · API docs `/docs` · MCP `/mcp/` |
| Source code | [https://github.com/USER/studyvault] (MIT licence) |

## Group members and responsibilities
| Member | Student ID | Report topics | System features | Training segment |
|---|---|---|---|---|
| [Member 1] | [ID] | 1 Background; 2.1 Names and Bindings | Database | Intro + popularity (3 min) |
| [Member 2] | [ID] | 2.2 Expressions and Assignment | Authentication | Elements demo part 1 (3 min) |
| [Member 3] | [ID] | 2.3 Control Structures | Upload, async, errors | Elements demo part 2 (3 min) |
| [Member 4] | [ID] | 2.4 Subprograms; 3 Flowcharts; 5 Website | MCP, hosting | MCP demo + quiz (4 min) |

## System functionalities at a glance
| Required functionality | How StudyVault shows it | Main file |
|---|---|---|
| Web hosting (free server) | Render free web service via `render.yaml` | `render.yaml` |
| Connecting database | SQLite tables users/notes/files, one connection per request | `app/database.py` |
| Authentication | Register, OAuth2 password login, signed JWT, protected routes | `app/security.py`, `app/deps.py` |
| Model Context Protocol | 4 MCP tools over Streamable HTTP, protected by the same JWT | `app/mcp_server.py` |
| File uploading | Chunked upload, type and size checks, random stored names | `app/routers/files.py` |
| Asynchronous requests | `asyncio.gather` concurrency; live stats from 3 APIs at once | `app/routers/external.py` |
| Error handling | Custom exceptions + global handlers, one JSON error shape | `app/errors.py` |