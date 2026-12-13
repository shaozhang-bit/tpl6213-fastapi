---
layout: page
title: "2.3 Control structures"
---
# 2.3 Control Structures

## Explanation with StudyVault code
### Selection: `if/elif/else` (`services.py` lines 93–104)
```python
def check_upload_name(filename):
    if not filename:
        raise ValueError("file has no name")
    elif "/" in filename or "\\" in filename or filename.startswith("."):
        raise ValueError("file name must not contain a path")
    ext = Path(filename).suffix.lower()
    if ext not in config.ALLOWED_EXTENSIONS:
        ...raise ValueError(...)
    else:
        return ext
```
The first true branch runs. Conditions use truthiness (`not filename` is true for `None` and `""`), and `or` short-circuits. Indentation is the block, so there is no dangling-else problem.

### Selection: `match/case` (`services.py` lines 40–48)
`match sort:` with `case "newest" / "oldest" / "title" / _`. Exactly one case runs (no fall-through), and `case _` is the default, which raises for unknown values.

### Loops (`services.py` lines 78–84; `files.py` line 33)
`for row in conn.execute(...)` iterates over the database cursor with no counter to manage, and `continue` skips zero scores. The logically controlled `while chunk := await upload.read(...)` loop runs until the data ends, an iteration count unknown in advance.

### Exception handling (`files.py` lines 22–44)
```python
try:
    ext = services.check_upload_name(upload.filename)
except ValueError as exc:
    raise FileRejectedError(str(exc)) from None
...
try:
    with target.open("wb") as out:
        while chunk := await upload.read(config.CHUNK_SIZE):
            size += len(chunk)
            if size > config.MAX_UPLOAD_BYTES:
                raise FileRejectedError(...)
            out.write(chunk)
    if size == 0:
        raise FileRejectedError("File is empty")
    ok = True
finally:
    await upload.close()
    if not ok:
        target.unlink(missing_ok=True)
```
- `except` converts a low-level error into the app's own error type.
- `raise` inside the loop exits the loop, the `with` block and the `try` at once.
- `finally` always runs, so the upload is closed and a half-written file is deleted.
- The exception then reaches the global handler in `errors.py`, which returns a 422 JSON response.

## Alternatives and when to use each
| Alternative | Example | Use when |
|---|---|---|
| `if` vs `match` | `if size > MAX` vs `match sort:` | `if` for ranges and compound tests; `match` for one value against many literals or for destructuring |
| Conditional expression | `label = "big" if size > MAX else "ok"` | Choosing a value, never an action |
| `for` vs `while` | `for row in rows` vs `while chunk := read()` | `for` over collections or known ranges; `while` when the stop depends on future data |
| Loop vs comprehension | `[row_to_note(r) for r in rows]` | Comprehension for a simple transform or filter; a loop for multi-step bodies |
| `break`/`continue`/`for…else` | `for … else: print("none found")` | `else` runs only if no `break` happened; useful for searches |
| LBYL vs EAFP | `if key in d:` vs `try: d[key] except KeyError:` | EAFP when failure is rare or races are possible (files, network) |
| `try/finally` vs `with` | `with target.open("wb") as out:` | `with` for context managers; `finally` for custom clean-up |

## Evaluation
| Criterion | Rating | Reason |
|---|---|---|
| Readability | 5/5 | Indentation shows nesting; `for x in items` reads like English; no fall-through |
| Writability | 4/5 | Iterate anything, comprehensions, `with`; no `do-while`; mixed tabs and spaces cause errors |
| Reliability | 4/5 | `finally`/`with` guarantee clean-up; exceptions cannot be silently ignored like error codes, but a bare `except` hides bugs |
| Cost | 4/5 | Easy to teach; pure-Python loops are slow, but I/O dominates in a web API |

## Pitfalls
**1. Modifying a list while looping (extra snippet)**
```python
tags = ["python", "", "", "fastapi"]
for t in tags:
    if t == "":
        tags.remove(t)
print(tags)        # ['python', '', 'fastapi']
```
Why: the loop walks by index. Removing an item shifts the next one into the current position, and it is skipped. StudyVault builds a new set instead (`schemas.py` `clean_tags`).

**2. Bare `except` (extra snippet)**
```python
def risky():
    try:
        return int("abc")
    except:
        return 0
print(risky())     # 0
```
Why: every error is swallowed, so invalid data continues as a plausible 0. Catch the narrowest exception (`except ValueError`, as in `files.py` line 24).