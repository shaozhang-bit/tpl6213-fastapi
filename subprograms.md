---
layout: page
title: "2.4 Subprograms"
---
# 2.4 Subprograms

## Explanation with StudyVault code (`app/security.py` lines 35–48)
```python
def create_access_token(subject: str, expires_minutes: int = config.ACCESS_TOKEN_MINUTES) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, config.SECRET_KEY, algorithm=config.JWT_ALGORITHM)
```
| Feature | Detail |
|---|---|
| Formal parameters | `subject` (required) and `expires_minutes` (default 30) |
| Type hints | Documentation for tools; not enforced in plain functions, but enforced in FastAPI endpoints |
| Return | One value (the JWT string); no `return` means `None`; several values come back as a tuple |
| Calls | `create_access_token(row["username"])` in `auth.py`; `create_access_token("alice", expires_minutes=-1)` in the tests (keyword argument) |

### Parameter passing: pass-by-assignment
The formal parameter is bound to the **same object** as the argument, as if by assignment. Immutable objects (`int`, `str`, `tuple`) therefore behave like pass-by-value. Mutable ones (`list`, `dict`, a database connection) behave like pass-by-reference for *changes*: `services.create_note(conn, ...)` commits through the caller's connection.
```python
def modify(lst, n):
    lst.append(99)   # mutates the caller's list
    n += 1           # rebinds local name only
    lst = [0]        # rebinds local name only
nums, k = [1, 2], 10
modify(nums, k)
print(nums, k)       # [1, 2, 99] 10
```

### Other forms in StudyVault
- `hash_password(password, *, salt=None)` (line 18): the bare `*` makes `salt` keyword-only.
- `async def upload_file(...)`: calling it returns a coroutine, and each `await` is a point where it suspends so other requests can run.
- Dependency injection: FastAPI calls `get_db()` and `get_current_user()` for you.

## Alternatives and when to use each
| Alternative | Example | Use when |
|---|---|---|
| Positional vs keyword args | `relevance_score(t, b, q, 4)` vs `relevance_score(title=t, …)` | Keyword when several arguments share a type |
| Defaults | `limit: int = 5` | Optional settings; immutable defaults only |
| Keyword-only `*` / positional-only `/` | `def hash_password(pw, *, salt=None)` | Flags and rare options / names free to change |
| Variable args | `*args, **kwargs`, `asyncio.gather(*jobs)` | Wrappers; any number of items |
| `def` vs `lambda` | `key=lambda h: h["score"]` | Lambda for one short expression; `def` otherwise |
| `def` vs `async def` | `list_files` vs `upload_file` | `async` when awaiting I/O; plain `def` for blocking code (FastAPI runs it in a thread pool) |
| Return vs raise | `return False` vs `raise InvalidTokenError` | Return an expected "no"; raise when the caller cannot continue |

## Evaluation
| Criterion | Rating | Reason |
|---|---|---|
| Readability | 5/5 | Keyword args, defaults, type hints and docstrings make calls self-describing |
| Writability | 5/5 | Defaults, `*args/**kwargs`, tuple returns, first-class functions, decorators |
| Reliability | 3/5 | Arity is checked at call time but not types; mutable defaults and a forgotten `await` are classic bugs |
| Cost | 3/5 | CPython calls are relatively expensive (frame setup); negligible next to web I/O |

## Pitfalls
**1. Mutable default argument (extra snippet)**
```python
def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
print(add_tag("a"), add_tag("b"))    # ['a', 'b'] ['a', 'b']
```
Why: the default list is created once, when `def` runs, and shared by every call. Fix: `tags=None`, then `tags = [] if tags is None else tags`.

**2. Forgetting `await` (extra snippet):** `r = job()` inside an async function gives a `coroutine` object, not `"done"`; the job never runs, and Python warns "coroutine was never awaited".

**3. Blocking call in `async def` (extra snippet):** three `time.sleep(0.3)` calls inside `async def` functions run with `gather` took **0.90 s**, against **0.30 s** with `asyncio.to_thread`. `time.sleep` blocks the event loop and every other user. Use `await asyncio.sleep`, an async library or `to_thread`.