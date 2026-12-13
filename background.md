---
layout: page
title: "1. Background"
---
# 1. Background of Python, FastAPI and MCP

## 1.1 History and why each was invented

### Python (1989 – today)
Guido van Rossum started Python as a holiday project in December 1989 at CWI, the Dutch national research institute for mathematics and computer science, and released version 0.9.0 in February 1991 (Van Rossum, 2009). He wanted a successor to ABC, a teaching language he had worked on: as readable as ABC, but extensible and able to work with the operating system, filling the gap between shell scripts and C programs (Python Software Foundation [PSF], n.d.-a).

| Year | Milestone |
|---|---|
| 1991 | Python 0.9.0: classes, exceptions, functions, `list`, `dict`, `str` |
| 2000 | Python 2.0: list comprehensions, cycle-detecting garbage collection |
| 2008 | Python 3.0: incompatible clean-up (Unicode strings, `print()`, true division) |
| 2015 | Python 3.5: `async`/`await` and type hints (PEP 484), the two features FastAPI is built on |
| 2021 | Python 3.10: structural pattern matching (`match`/`case`) |
| 2024 | Python 3.13: experimental JIT compiler and optional free-threaded build (PSF, 2024) |

### FastAPI (2018 – today)
Sebastián Ramírez released FastAPI in December 2018. For years he had combined existing frameworks with plug-ins for validation, serialisation and documentation, and found the combinations fragile (FastAPI, n.d.-b). FastAPI was invented to get all of these from one source: **standard Python type hints**. One annotation such as `limit: int = 5` drives validation, conversion, editor autocompletion and automatically generated OpenAPI documentation. It is built on Starlette (the asynchronous web layer) and Pydantic (data validation) (FastAPI, n.d.-a).

### Model Context Protocol (2024 – today)
Anthropic introduced MCP in November 2024 as an open standard that connects AI assistants to the systems where data lives, replacing one-off integrations with a single protocol (Anthropic, 2024). An application exposes *tools* (functions the AI can call) and *resources* (data it can read) over JSON-RPC. The official Python SDK reached version 2.0 on 28 July 2026, renaming its `FastMCP` class to `MCPServer` (Model Context Protocol, 2026). StudyVault uses SDK 2.3.

## 1.2 Language category and programming styles
| Dimension | Python |
|---|---|
| Level / purpose | High-level, general-purpose |
| Typing | **Dynamic** (types belong to values, checked at run time) and **strong** (`"5" + 5` is an error). Optional type hints allow gradual static checking (mypy); FastAPI enforces them at run time via Pydantic. |
| Memory | Automatic: reference counting + cycle-detecting garbage collector |
| Syntax | Indentation defines blocks |

Python is **multi-paradigm**, and StudyVault uses all of these styles:
- **Imperative/procedural:** step-by-step statements in `services.py`
- **Object-oriented:** classes and inheritance, e.g. `NotFoundError(AppError)` in `errors.py`, Pydantic models
- **Functional:** comprehensions, `lambda`, first-class functions, e.g. `hits.sort(key=lambda h: h["score"])`
- **Asynchronous/event-driven:** `async def` and `await` on one event loop
- **Declarative (through FastAPI):** decorators like `@router.post("/notes")` and annotations describe *what* an endpoint accepts; the framework decides *how*

## 1.3 Typical applications, with samples
- **Web APIs and back ends:** FastAPI, Django, Flask. FastAPI lists Microsoft, Uber, Netflix and Cisco among its users (FastAPI, n.d.-a); Netflix's open-source incident manager Dispatch is built on it.
- **AI, machine learning, data science:** PyTorch, TensorFlow, scikit-learn, pandas, Jupyter; model-serving APIs are a typical FastAPI job (JetBrains, 2025).
- **AI agents and tool servers:** MCP servers such as StudyVault's `/mcp`; the `mcp` package had about 375 million downloads in the month to December 2026 (PyPI Stats, 2026d).
- **Automation and scripting:** DevOps, testing, scraping, system administration.

## 1.4 Is it popular? Evidence from four independent sources
Two sources for the **language** (a search index and a developer survey) and two for the **framework** (repository activity and package downloads), as the guidelines allow for frameworks.

### Source A: TIOBE Index (language)
![TIOBE December 2026](img/tiobe_dec2026.png)

**Result.** Python is #1 with a 22.49% rating, almost twice second-placed C (12.13%), although it fell 1.15 points over the year (TIOBE Software, 2026; Lojo, 2026).
**How the data is collected.** TIOBE counts search-engine hits for "<language> programming" on Google, Bing, Wikipedia, Amazon and over 20 other sites, weighted by the number of skilled engineers, courses and vendors, and updates the index monthly.
**Bias.** It measures how much is *written about* a language, not how much code is written. Tutorials, courses and AI hype inflate Python; languages used mostly inside companies are under-counted. TIOBE changed its method during 2026, which weakens year-on-year comparisons.

### Source B: Stack Overflow Developer Survey 2026 (language and framework)
![Stack Overflow 2026 web frameworks](img/so2026_frameworks.png)

**Result.** 58.0% of respondents used Python in the past year. Among web frameworks, FastAPI (18.5%) is the most used Python framework, ahead of Flask (12.5%) and Django (11.3%), and 51.3% of its users want to keep using it (Stack Overflow, 2026a). In 2025 FastAPI had the biggest one-year growth of any web framework, +5 percentage points (Stack Overflow, 2025).
**How the data is collected.** An online questionnaire run from 23 June to 5 August 2026, promoted on stackoverflow.com, its blog and an opt-in e-mail list; 30,903 valid responses from 169 countries after bot filtering (Stack Overflow, 2026b).
**Bias.** Respondents choose themselves and are Stack Overflow users. 86% of those answering the gender question were men, and the 25–34 age group is the largest. Only about a third answered the framework question, and enterprise developers who do not use the site are missed.

### Source C: GitHub repository activity (framework)
![FastAPI GitHub stars](img/github_stars.png)

**Result.** On 3 December 2026 `fastapi/fastapi` had 105,211 stars and 10,412 forks (GitHub, 2026). It passed Flask in stars in December 2025 (Elumalai, 2026), and its documentation calls it the most-starred backend framework across all languages (FastAPI, n.d.-c).
**How the data is collected.** Read from the GitHub REST API (`stargazers_count`); the 2020 and 2023 points come from secondary sources.
**Bias.** A star is one click and is never removed, so it measures attention, not usage; the early points are rounded.

### Source D: PyPI download statistics (framework)
![PyPI monthly downloads](img/pypi_monthly.png)

**Result.** In the 30 days to early December 2026, `fastapi` was downloaded about 577 million times, against 165 million for `flask` and 51 million for `django` (PyPI Stats, 2026a–c).
**How the data is collected.** PyPI logs every download to a public Google BigQuery dataset, which PyPI Stats aggregates daily (PyPI Stats, 2026e).
**Bias.** CI/CD builds are counted (one project rebuilt 50 times a day counts 50 times). FastAPI is also a dependency of many AI tools, so many downloads are indirect. Conda is excluded.

### Conclusion
**Python is currently the most popular programming language, and FastAPI is currently the most popular Python web framework.** We trust this because four sources with different methods and different biases agree: TIOBE (public attention) and the survey (developers' own reports) both put Python at or near the top, and the survey, GitHub and PyPI all put FastAPI ahead of Flask and Django. The *size* of FastAPI's lead is uncertain. The PyPI gap (3.5× Flask) is inflated by CI and indirect installs, so we give more weight to the survey (18.5% vs 12.5%), which counts people rather than machines.

## 1.5 Implementation method
Lecture 1 describes compilation, pure interpretation, hybrid systems and JIT. The reference implementation **CPython is hybrid, with an optional JIT**:
1. **Compile to bytecode:** source is parsed into an abstract syntax tree and compiled to platform-independent bytecode, cached as `.pyc` files in `__pycache__`.
2. **Interpret the bytecode:** the Python Virtual Machine (a loop written in C) executes it.
3. **JIT (experimental):** since 3.13 CPython can be built with a copy-and-patch JIT (PSF, 2024). PyPy is a full tracing JIT.

The bytecode for `a * 2 + b` (Python 3.13):

    $ python -c "import dis; dis.dis(lambda a, b: a * 2 + b)"
      RESUME                   0
      LOAD_FAST                0 (a)
      LOAD_CONST               1 (2)
      BINARY_OP                5 (*)
      LOAD_FAST                1 (b)
      BINARY_OP                0 (+)
      RETURN_VALUE

The compiler has already resolved precedence: the multiplication comes first. A FastAPI app runs inside an ASGI server (Uvicorn) on CPython. Performance-critical parts are compiled ahead of time: Pydantic's core is written in Rust, and Uvicorn can use the C-based `uvloop`.

## 1.6 Programming environments
| Kind | Examples |
|---|---|
| Interactive interpreter | `python` REPL, IPython |
| IDEs | VS Code + Python/Pylance, PyCharm, IDLE, Spyder |
| Notebooks | Jupyter, Google Colab |
| Framework tooling | `uvicorn --reload`, Swagger UI `/docs`, ReDoc `/redoc`, MCP Inspector |
| Packaging | `venv` + `pip`, `uv`, Poetry, Conda |
| Online / cloud | GitHub Codespaces, Replit; free hosting on Render |