---
layout: page
title: "4. Short training"
---
# 4. Short training (15 minutes + 5 minutes Q&A, Week 12)

## 4.1 Learning outcomes
Participants will be able to: (1) explain why FastAPI uses type hints and what MCP adds; (2) identify scope, lifetime and binding time; (3) evaluate an expression using precedence and conversions; (4) choose between `for`/`while` and `if`/`match`, and know when `finally` runs; (5) predict the effects of pass-by-assignment and spot a mutable-default bug.

## 4.2 Run sheet
| Time | Segment | Presenter | On screen |
|---|---|---|---|
| 0:00–1:30 | Hook + why this stack | Member 1 | Ask "Who has used an AI with their own files?"; TIOBE #1; FastAPI top Python framework in SO 2026 |
| 1:30–3:00 | What we built | Member 1 | Overall flowchart; register + log in on the live site |
| 3:00–5:30 | Names & Bindings; Expressions | Member 2 | Search twice (global counter persists); step through the relevance formula; ask the room for `-2 ** 2`, then run it |
| 5:30–8:30 | Control Structures; errors; async | Member 3 | Upload .txt (201), .exe (422), 3 MB (422); Server error (500); `files.py` lines 31–44; async demo 1 s vs 3 s |
| 8:30–11:00 | Subprograms; MCP | Member 4 | `create_access_token`; pass-by-assignment demo; MCP Inspector: list tools, search, add_note, refresh page |
| 11:00–15:00 | Assessed quiz | Member 4 (+ others circulate) | 8 questions via Google Forms/Kahoot QR; reveal answers |
| 15:00–20:00 | Q&A | All | Feedback form link on screen |

Before the session: open the Render URL 5 minutes early, log in, create two notes tagged `python`, get a fresh MCP token, and have a local copy running as backup.

## 4.3 Assessed activity: quiz (1 mark each, 3 minutes)
1. What does FastAPI use to validate request data automatically? (a) XML schemas (b) **Python type hints via Pydantic** (c) SQL constraints (d) regex only
2. `_search_count` is defined at module level. What is its lifetime? (a) one call (b) one request (c) **the whole server process** (d) until the next import
3. What is `-2 ** 2` in Python? (a) 4 (b) **−4** (c) 0.25 (d) TypeError
4. What is the type of `4 / 2` in Python 3? (a) int (b) **float** (c) bool (d) Decimal
5. When does the upload handler's `finally` block run? (a) only on success (b) only on error (c) **always** (d) never after a return
6. Which loop fits "read chunks until no more data"? (a) `for i in range(10)` (b) **`while chunk := read()`** (c) comprehension (d) recursion
7. After `def f(x): x.append(1)` and `a = []; f(a)`, what is `a`? (a) `[]` (b) **`[1]`** (c) None (d) error
8. What does an MCP server expose to an AI assistant? (a) its DB password (b) **tools and resources the AI can call or read** (c) a web page (d) its source code

## 4.4 Audience performance (fill in after Week 12)
| Measure | Result |
|---|---|
| Submitted / present | [__ / __] |
| Mean score (/8) | [__] |
| Median / highest / lowest | [__ / __ / __] |
| Easiest question | [Q_ (__%)] |
| Hardest question | [Q_ (__%)] |

| Question | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| % correct | | | | | | | | |

Interpretation: [2–3 sentences on what the class understood, what they missed (we predicted Q3 and Q7 would be hardest) and what we would explain differently.]

## 4.5 Audience feedback (1–5 scale)
| Item | Mean |
|---|---|
| The training was well structured and kept to time | [__] |
| The live demo helped me understand the four elements | [__] |
| I could explain MCP to a classmate | [__] |
Main comments: [summarise]

## 4.6 Video recording
[Link: YouTube unlisted / Google Drive], [mm:ss] long.