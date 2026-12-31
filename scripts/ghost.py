import re, urllib.request
USER = "Parasfunde21"
html = urllib.request.urlopen(urllib.request.Request(
    f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "ghost"})).read().decode()
days = []
for tag in re.findall(r"<td[^>]*data-date=[^>]*>", html):
    d = re.search(r'data-date="([\d-]+)"', tag)[1]
    lvl = int(re.search(r'data-level="(\d)"', tag)[1])
    days.append((d, lvl))
if not days:
    raise SystemExit("No contribution data found; keeping the old image.")
days.sort()
import datetime as dt
start = dt.date.fromisoformat(days[0][0])
start -= dt.timedelta(days=(start.weekday() + 1) % 7)   # back to Sunday
colors = ["#1c1530", "#4c1d95", "#7c3aed", "#c084fc", "#ff7518"]
cells, weeks = "", 0
for d, lvl in days:
    n = (dt.date.fromisoformat(d) - start).days
    w, r = divmod(n, 7)
    weeks = max(weeks, w + 1)
    cells += f"<rect x='{24+w*16}' y='{70+r*16}' width='12' height='12' rx='3' fill='{colors[lvl]}'/>"
W, H = 48 + weeks * 16, 240
pts = [(24 + i * (weeks * 16 - 16) / 12, 78 if i % 2 else 170) for i in range(13)]
path = "M" + " L".join(f"{x:.0f} {y}" for x, y in pts + pts[::-1][1:])
ghost = ("<path d='M-17 18V-4C-17-27 17-27 17-4V18Q13 11 8 18Q4 25 0 18Q-4 11-8 18Q-13 25-17 18Z' fill='#f5f3ff' opacity='.93'/>"
         "<ellipse cx='-6' cy='-7' rx='3' ry='4.5' fill='#1e1236'/><ellipse cx='6' cy='-7' rx='3' ry='4.5' fill='#1e1236'/>"
         "<ellipse cx='0' cy='4' rx='3.5' ry='4.5' fill='#1e1236'/>")
svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
       f"<rect width='{W}' height='{H}' rx='14' fill='#0a0614'/>"
       f"<text x='24' y='42' font-family='Georgia,serif' font-size='18' fill='#d8d0ea'>Haunting my contributions</text>"
       f"{cells}<g><animateMotion dur='30s' repeatCount='indefinite' path='{path}'/>{ghost}</g></svg>")
open("assets/heatmap.svg", "w").write(svg)
