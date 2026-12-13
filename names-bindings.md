---
layout: page
title: "2.1 Names & Bindings"
---
# 2.1 Names and Bindings
In Python a *name* is bound to an *object*, not to a typed memory cell. Assignment, `def`, `class`, `import` and parameters all create bindings. Of a variable's six attributes (Sebesta, 2016): the **type belongs to the object** and is bound dynamically at run time; the **name** has a scope; the **object** lives while anything refers to it.

## Explanation with StudyVault code
### 1. Global name with static lifetime: `_search_count` (`app/services.py`)
```python
15  _search_count = 0
...
72  def search_notes(conn, owner_id, query, limit=5):
73      global _search_count  # without this line, `+=` would raise UnboundLocalError
74      _search_count += 1
```
| Attribute | `_search_count` |
|---|---|
| Scope | Module (global) scope of `app.services`; the leading underscore marks it private by convention |
| Binding time | Name→object at **load time** (first import); type at **run time** (dynamic) |
| Lifetime | The whole server process, like a C `static` variable; survives between requests |
| Why `global`? | Any assignment inside a function makes the name local; `global` binds to the module name instead |

### 2. Local name with request lifetime: `conn` (`app/database.py` lines 55–66)
```python
def get_db():
    conn = connect()
    try:
        yield conn
    finally:
        conn.close()
```
`conn` is local, but `get_db` is a generator, so its frame is suspended at `yield` while FastAPI runs the endpoint, and `finally` closes the connection afterwards. Its lifetime is exactly **one HTTP request**, controlled by the framework.

### 3. Global constants from the environment (`app/config.py` lines 16–25)
`DATABASE_PATH`, `SECRET_KEY`, `MAX_UPLOAD_BYTES` and the rest are bound at load time, but their *values* come from environment variables, so `SECRET_KEY` is random on Render and a development value on a laptop. Python has no `const`; UPPER_CASE is a convention (`typing.Final` lets checkers enforce it).

### Scope rule: LEGB
Names are resolved **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in. Scoping is **static (lexical)**: the compiler decides which scope a name belongs to from where it is assigned in the text.

## Alternatives and when to use each
| Alternative | Example | Use when |
|---|---|---|
| Local variable | `def f(): total = 0` | Default; value needed only in one call; safest |
| Module global + `global` | `global _search_count` | Small process-wide state (counter, cache); never per-user data |
| Enclosing + `nonlocal` | `def counter(): n = 0; def step(): nonlocal n; n += 1` | State private to one closure |
| Instance / class attribute | `self.count`, `AppError.status_code` | State belongs to an object or is shared by a type |
| Request-scoped dependency | `conn: DB = Depends(get_db)` | Resources created and cleaned up per request |
| Context variable | `current_username.set(...)` in `mcp_server.py` | Per-request values in async code where requests share a thread |

## Evaluation
| Criterion | Rating | Reason |
|---|---|---|
| Readability | 4/5 | No declarations and a simple LEGB rule, but type and scope are not visible where a name is used |
| Writability | 5/5 | Bind and go; `global`/`nonlocal` make rare cross-scope writes explicit |
| Reliability | 3/5 | A typo silently creates a new name; type errors appear only at run time (mypy and Pydantic help) |
| Cost | 3/5 | Cheap to learn; dynamic lookups are slower than static binding; harder to maintain at scale |

## Pitfalls
**Pitfall 1: assigning to a global without `global` (extra snippet)**
```python
count = 0
def bump():
    count += 1
bump()
```
Output: `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value`
Why: scope is decided at compile time. The assignment makes `count` local in the whole function, so the read in `+=` happens before any local value exists. This is why line 73 needs `global`.

**Pitfall 2: late binding in closures (extra snippet)**
```python
handlers = [lambda: i for i in range(3)]
print([h() for h in handlers])          # [2, 2, 2]
handlers = [lambda i=i: i for i in range(3)]
print([h() for h in handlers])          # [0, 1, 2]
```
Why: a closure binds to the *variable* `i`, which is looked up when the lambda runs (after the loop, `i == 2`). A default value is evaluated at definition time, so `i=i` captures each value.