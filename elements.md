---
layout: page
title: "2. Basic elements"
---
# 2. Basic elements of Python

Each element page has four parts: an explanation with StudyVault code, the alternatives Python offers (and when to use each), an evaluation on 4 criteria, and pitfalls.

## Coverage map
| Element | The sample code must show | Where in the source |
|---|---|---|
| Names and Bindings | A variable with its scope, lifetime and binding time | `app/services.py` line 15: global `_search_count` (module scope, process lifetime, bound at load time), rebound in `search_notes()` lines 73–74 with `global`. `app/database.py` `get_db()` lines 62–66: local `conn` living one HTTP request. `app/config.py` lines 16–25: global constants bound at load time from environment variables. |
| Expressions and Assignment | One non-trivial expression, with precedence and any type conversion | `app/services.py` `relevance_score()` line 68: `(2 * title_hits + body_hits + 3 * exact_bonus) / (1 + age_days ** 0.5)`; bool→int on lines 65 and 67; int→float in `/`. `app/routers/files.py` line 33 walrus `:=`, line 34 `size += len(chunk)`. |
| Control Structures | At least one selection, one loop and one error-handling block | Selection: `services.py` `check_upload_name()` lines 95–104 (`if/elif/else`), `list_notes()` lines 40–48 (`match`). Loops: `services.py` line 78 (`for` + `continue`); `files.py` line 33 (`while`). Error handling: `files.py` `upload_file()` lines 22–25 and 31–44 (`try/except/finally`); `app/errors.py` global handlers. |
| Subprograms | A function with parameters and a return value, and how parameters are passed | `app/security.py` `create_access_token(subject, expires_minutes=30) -> str` lines 35–48; `hash_password(password, *, salt=None)` line 18 (keyword-only). `services.py` `relevance_score(...) -> float` lines 53–69. Passing: pass-by-assignment (see 2.4). |

Pitfall code that must not live in a working app (for example a mutable default argument) is labelled **Extra snippet**. Its output comes from running `extras/pitfalls.py` on Python 3.13.

## Evaluation criteria (Lecture 1)
| Criterion | Question |
|---|---|
| Readability | How easily can code using this element be read and understood? |
| Writability | How easily can a programmer express intent with it? |
| Reliability | Does the language help prevent or catch related errors? |
| Cost | Training, writing, executing and maintenance cost |

Ratings use a 1–5 scale (5 = best) and are the group's judgement, with reasons.