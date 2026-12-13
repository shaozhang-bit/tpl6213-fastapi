import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
ACC, GREY = "#0f766e", "#b8c0cc"

def hbar(fname, labels, values, title, xlabel, hl, fmt, source):
    fig, ax = plt.subplots(figsize=(7, 0.42 * len(labels) + 1.3))
    bars = ax.barh(labels[::-1], values[::-1], color=[ACC if l in hl else GREY for l in labels][::-1])
    for b, v in zip(bars, values[::-1]):
        ax.text(b.get_width() + max(values) * 0.01, b.get_y() + b.get_height() / 2, fmt.format(v), va="center")
    ax.set_xlabel(xlabel); ax.set_title(title, loc="left", fontweight="bold"); ax.set_xlim(0, max(values) * 1.15)
    fig.text(0.01, 0.01, source, fontsize=8, color="#5b6475")
    fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(fname, dpi=160); plt.close(fig)

hbar("img/tiobe_dec2026.png", ["Python", "C", "Java", "C++", "C#", "Rust (#9)"], [22.49, 12.13, 9.39, 8.04, 2.99, 1.69],
     "TIOBE Index, December 2026: Python is #1", "Rating (%)", {"Python"}, "{:.2f}%", "Source: TIOBE Software (2026).")
hbar("img/so2026_frameworks.png", ["Node.js", "React", "FastAPI", "Express", "Spring Boot", "Flask", "Django"],
     [46.4, 41.5, 18.5, 15.6, 12.8, 12.5, 11.3], "Stack Overflow Developer Survey 2026: web frameworks used",
     "% of respondents (n = 10,281)", {"FastAPI"}, "{:.1f}%", "Source: Stack Overflow (2026a).")
hbar("img/pypi_monthly.png", ["fastapi", "mcp", "flask", "django"], [577.5, 375.0, 164.9, 51.3],
     "PyPI downloads, last 30 days (Dec 2026)", "Millions", {"fastapi", "mcp"}, "{:.1f} M", "Source: PyPI Stats (2026a-d).")

fig, ax = plt.subplots(figsize=(7, 3.3))
yrs, st = [2020, 2023, 2025, 2026], [15, 60, 88, 105.2]
ax.plot(yrs, st, marker="o", color=ACC, linewidth=2.5)
for x, y in zip(yrs, st): ax.annotate(f"{y:g}k", (x, y), textcoords="offset points", xytext=(0, 8), ha="center")
ax.set_xticks(yrs); ax.set_ylim(0, 120); ax.set_ylabel("GitHub stars (thousands)")
ax.set_title("fastapi/fastapi GitHub stars, 2020-2026", loc="left", fontweight="bold")
fig.text(0.01, 0.01, "Sources: cyyeh (2026); Elumalai (2026); GitHub (2026).", fontsize=8, color="#5b6475")
fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig("img/github_stars.png", dpi=160)