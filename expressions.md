---
layout: page
title: "2.2 Expressions"
---
# 2.2 Expressions and Assignment

## Explanation with StudyVault code (`app/services.py` lines 63–69)
```python
63  q = query.lower()
64  words = q.split()
65  title_hits = sum(word in title.lower() for word in words)   # bools summed -> int
66  body_hits = body.lower().count(q)
67  exact_bonus = int(q == title.lower())                     # explicit bool -> int
68  score = (2 * title_hits + body_hits + 3 * exact_bonus) / (1 + age_days ** 0.5)
69  return round(score, 3)
```
**Precedence** (highest first): `**` → unary `-` → `* / // %` → `+ -` → comparisons → `not` → `and` → `or`. Equal operators are left-associative, except `**`, which is right-associative (`2 ** 3 ** 2 == 512`). Parentheses override both.

**Worked example:** title "Recursion", body containing "recursion" twice, query "recursion", 4 days old.
| Step | Sub-expression | Value | Type |
|---|---|---|---|
| 1 | `age_days ** 0.5` | 2.0 | float |
| 2 | `1 + 2.0` | 3.0 | float (int widened) |
| 3 | `2 * title_hits`, `3 * exact_bonus` | 2, 3 | int |
| 4 | `2 + body_hits + 3` (left to right) | 7 | int |
| 5 | `7 / 3.0` | 2.333… | float |
| 6 | `round(…, 3)` → assigned to `score` | 2.333 | float |
This case is verified by the unit test `test_relevance_score_expression`.

**Type conversions**
- Implicit bool→int (line 65): `bool` is a subclass of `int`, so `sum()` adds True as 1.
- Explicit bool→int (line 67): `int(...)` shows the intent.
- Implicit int→float (widening) in `1 + age_days ** 0.5`.
- `/` is always true division (`4 / 2 == 2.0`); `//` is floor division.
- No implicit str↔number: `"Score: " + 5` raises `TypeError` (strong typing).

**Assignment forms** (`app/routers/files.py` lines 29–37)
- `size = 0`: simple assignment (a statement).
- `size += len(chunk)`: augmented assignment; for an immutable `int` it rebinds `size`.
- `while chunk := await upload.read(...)`: walrus assignment *expression* (PEP 572). It binds and returns the value in the loop condition; empty bytes is falsy, which ends the loop.

## Alternatives and when to use each
| Alternative | Example | Use when |
|---|---|---|
| `/` vs `//` | `7/2 → 3.5`, `7//2 → 3`, `-7//2 → -4` | `/` for measurements (scores); `//` for counts and indexes |
| Simple vs augmented | `size = size + n` vs `size += n` | Augmented is shorter; on lists it mutates in place |
| Statement vs walrus | `chunk = read()` + loop vs `while chunk := read():` | Walrus when a value is computed and tested together; plain form elsewhere |
| Unpacking | `salt_hex, digest_hex = stored.split("$", 1)` (`security.py` line 28) | Swapping or splitting fixed-size results |
| Conditional expression | `salt = salt if salt is not None else os.urandom(16)` (`security.py` line 20) | Choosing a value; use `if` statements for actions |
| Implicit vs explicit conversion | `sum(bools)` vs `int(flag)` | Explicit when readers might not expect it |

## Evaluation
| Criterion | Rating | Reason |
|---|---|---|
| Readability | 4/5 | Maths-like operators, `0 < x < 10`, word operators; walrus and unary-minus precedence confuse beginners |
| Writability | 5/5 | Augmented, unpacking and conditional assignment; integers never overflow |
| Reliability | 4/5 | Strong typing and true division prevent silent bugs; bool is an int; float rounding remains |
| Cost | 3/5 | Operators are dispatched dynamically at run time, so arithmetic is much slower than C |

## Pitfalls
**1. Unary minus vs `**` (extra snippet):** `-2 ** 2` gives `-4` but `(-2) ** 2` gives `4`, because `**` binds tighter than unary minus.
**2. Float equality (extra snippet):** `0.1 + 0.2 == 0.3` is `False` (the sum is `0.30000000000000004`), because those values have no exact binary form. StudyVault rounds scores and the tests use `pytest.approx`; use `math.isclose` or `Decimal` for money.
**3. Chained comparison (extra snippet):** `3 > 2 > 1` is `True` (it means `3 > 2 and 2 > 1`), but `(3 > 2) > 1` is `False` (`True > 1` means `1 > 1`). Adding "harmless" parentheses changes the meaning.