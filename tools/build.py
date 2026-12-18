import sys, os

out = sys.argv[1]

PROJECTS = [
    dict(name="Hardware-in-the-loop cart-pole", repo="cart-pole", start="2026-08", end="2026-08", img="cart-pole.jpg",
         alt="Cart-pole simulation in the browser", pos="left center",
         text="An LQR controller and Kalman filter on an ESP32, balancing a nonlinear cart-pole simulated in Python from noisy sensor readings.",
         meta="Control theory · Embedded · C++ · Python"),
    dict(name="Simulated robot arm", repo="SimulatedRobotArm", start="2026-06", end="2026-07", img="robot-arm.gif",
         alt="Inverse kinematics solvers on a 3-link arm", pos="center",
         text="Analytical, numerical and neural inverse kinematics for 2- and 3-link arms, compared on accuracy, speed and reliability.",
         meta="Robotics · Neural networks · PyTorch"),
    dict(name="Football match prediction", repo="Football-prediction-model", start="2025-08", end="2026-07", img="football.png",
         alt="Match prediction dashboard", pos="left top",
         text="Poisson regression models for goals across Europe's top five leagues, with a dashboard for match forecasts.",
         meta="Machine learning · scikit-learn · Streamlit"),
]

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 3.75h7.75v7.75M12 4 3.75 12.25" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def page(name, title, body):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == name else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Projects and essays by Arda Dogan.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%231c1a17'/%3E%3Ctext x='32' y='45' text-anchor='middle' font-family='Georgia,serif' font-size='36' fill='%23f3eee6'%3EA%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<div class="wrap">
<header>
  <div class="id">
    <img class="avatar" src="https://github.com/ardadogan05.png?size=240" alt="Arda Dogan" width="76" height="76">
    <div>
    <a class="name" href="/">Arda Dogan</a>
    <p class="role">Cybernetics and Robotics student at NTNU</p>
    </div>
  </div>
  <nav>
    {nav("/", "Projects", "index")}{nav("/essays/", "Essays", "essays")}
    <a href="https://github.com/ardadogan05" class="ext">GitHub{ARROW}</a>
    <a href="https://no.linkedin.com/in/ardahdogan" class="ext">LinkedIn{ARROW}</a>
  </nav>
</header>
<main>
{body}
</main>
<footer>
  <span>&copy; 2026 Arda Dogan</span>
  <span><a href="https://github.com/ardadogan05">GitHub</a> &middot; <a href="https://no.linkedin.com/in/ardahdogan">LinkedIn</a></span>
</footer>
</div>
</body>
</html>
'''
    path = os.path.join(out, 'index.html' if name == 'index' else f'{name}/index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(html)


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def fmt(ym):
    y, m = ym.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def span(p):
    a, b = p["start"], p["end"]
    if a == b:
        return fmt(a)
    if a[:4] == b[:4]:
        return f"{MONTHS[int(a[5:]) - 1]} &ndash; {fmt(b)}"
    return f"{fmt(a)} &ndash; {fmt(b)}"


def row(p):
    url = f'https://github.com/ardadogan05/{p["repo"]}'
    return f'''  <li>
    <a class="project" href="{url}">
      <img src="/assets/img/{p["img"]}" alt="{p["alt"]}" style="object-position:{p["pos"]}" loading="lazy">
      <div>
        <span class="num">{span(p)}</span>
        <h2>{p["name"]}{ARROW}</h2>
        <p>{p["text"]}</p>
        <span class="meta">{p["meta"]}</span>
      </div>
    </a>
  </li>'''


EXPERIENCE = [
    ("Feb 2026 &ndash; present", "Freelance maths and physics tutor", "Self-employed &middot; Part-time",
     "Tutoring upper secondary students in maths and physics, with clients I find myself."),
    ("Sep 2025 &ndash; present", "Private maths tutor", "MentorNorge AS &middot; Part-time", ""),
    ("Sep 2024 &ndash; Aug 2025", "Assistant basketball coach", "S&oslash;rsia Lions Basketballklubb, Trondheim &middot; Part-time", ""),
    ("Jun 2023 &ndash; Jan 2026", "Retail assistant", "Lyreco Norge, Trondheim &middot; Part-time", ""),
]

EDUCATION = [
    ("2024 &ndash; 2029", "Cybernetics and Robotics, MSc", "NTNU, Trondheim",
     "Five-year integrated master&rsquo;s programme, expected to finish in 2029"),
]


def timeline(label, items):
    rows = []
    for when, title, where, note in items:
        note_html = f'\n    <p class="note">{note}</p>' if note else ''
        rows.append(f'''<div class="edu">
  <span class="when">{when}</span>
  <div>
    <h3>{title}</h3>
    <p>{where}</p>{note_html}
  </div>
</div>''')
    return f'<section>\n<h2 class="label">{label}</h2>\n' + "\n".join(rows) + '\n</section>\n'


EDU = timeline("Experience", EXPERIENCE) + timeline("Education", EDUCATION)

page("index", "Arda Dogan",
     '<section>\n<h2 class="label">Projects</h2>\n<ul class="projects">\n' + "\n".join(row(p) for p in sorted(PROJECTS, key=lambda p: (p["end"], p["start"]), reverse=True)) + '\n</ul>\n</section>\n' + EDU)

page("essays", "Essays · Arda Dogan",
     '<section>\n<h2 class="label">Essays</h2>\n<p class="empty">Nothing published yet. Writing is on the way.</p>\n</section>')
