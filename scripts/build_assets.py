"""Generates the animated SVG assets for the GitHub profile README.

Usage: python scripts/build_assets.py assets
Palette: neutral GitHub-dark surfaces with a single blue accent.
"""
import os, sys, math, random

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', 'Inter', -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', Consolas, 'Courier New', monospace"

BG = "#0d1117"       # page background
PANEL = "#161b22"    # cards
INSET = "#010409"    # visual wells
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
DIM = "#6e7681"
ACCENT = "#58a6ff"
ACCENT_BG = "#0f2a4a"
OK = "#3fb950"
WARN = "#d29922"
ALERT = "#f85149"

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
FADE = "@keyframes fade{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
BLINK = "@keyframes blink{50%{opacity:0}}"


def write(name, body):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body.strip() + "\n")
    print("wrote", name)


def esc(s):
    return s.replace("&", "&amp;")


# ---------------------------------------------------------------- HERO
def hero():
    W, H = 1200, 340
    random.seed(7)
    layers = [
        [(830, y) for y in (110, 170, 230)],
        [(930, y) for y in (80, 140, 200, 260)],
        [(1030, y) for y in (110, 170, 230)],
        [(1120, 170)],
    ]
    edges, pulses = [], []
    for a, b in zip(layers, layers[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
                if random.random() < 0.45:
                    d = round(random.uniform(0, 4), 2)
                    pulses.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" style="animation-delay:-{d}s"/>')
    nodes = []
    for li, layer in enumerate(layers):
        for ni, (x, y) in enumerate(layer):
            d = round(li * 0.5 + ni * 0.3, 2)
            nodes.append(
                f'<circle cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="{ACCENT}" stroke-width="2">'
                f'<animate attributeName="stroke-opacity" values="1;.35;1" dur="3s" begin="{d}s" repeatCount="indefinite"/></circle>')

    roles = ["Software Engineer", "Full-Stack Developer", "AI / ML Engineer", "LLMs · RAG · AI Agents"]
    role_txt = "".join(f'<text x="0" y="0" class="role" style="animation-delay:{i * 3.5}s">{r}</text>'
                       for i, r in enumerate(roles))

    write("hero.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Raghul J — Software Engineer building AI-powered and scalable software systems">
  <defs>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#fff" stroke-opacity=".03"/></pattern>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="12"/></clipPath>
  </defs>
  <style>
    .edges line{{stroke:{BORDER};stroke-width:1}}
    .pulses line{{stroke:{ACCENT};stroke-width:1.6;stroke-linecap:round;stroke-dasharray:5 160;animation:flow 4s linear infinite}}
    @keyframes flow{{from{{stroke-dashoffset:165}}to{{stroke-dashoffset:0}}}}
    .eyebrow{{font:600 14px {MONO};fill:{MUTED};letter-spacing:2.5px;opacity:0;animation:fade .8s .1s ease-out forwards}}
    .name{{font:700 76px {SANS};fill:{TEXT};letter-spacing:-1px;opacity:0;animation:fade .8s .3s ease-out forwards}}
    .role{{font:600 26px {SANS};fill:{ACCENT};opacity:0;animation:roles 14s ease-in-out infinite}}
    @keyframes roles{{0%{{opacity:0;transform:translateY(10px)}}3%,22%{{opacity:1;transform:none}}25%,100%{{opacity:0;transform:translateY(-10px)}}}}
    .tag{{font:400 17px {SANS};fill:{MUTED};opacity:0;animation:fade .8s .6s ease-out forwards}}
    .meta{{font:500 14px {MONO};fill:{MUTED}}}
    .metas{{opacity:0;animation:fade .8s .8s ease-out forwards}}
    {FADE}
    {REDUCED}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <g class="edges">{''.join(edges)}</g>
    <g class="pulses">{''.join(pulses)}</g>
    {''.join(nodes)}

    <text x="72" y="88" class="eyebrow">PORTFOLIO · {esc('AI & SOFTWARE ENGINEERING')}</text>
    <text x="68" y="166" class="name">Raghul J</text>
    <rect x="72" y="190" width="3" height="32" fill="{ACCENT}"/>
    <g transform="translate(88 216)">{role_txt}</g>
    <text x="72" y="262" class="tag">Building AI-powered, scalable software systems — from interface to production.</text>
    <g class="metas">
      <circle cx="78" cy="295" r="4" fill="{OK}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>
      <text x="92" y="300" class="meta">Chennai, India</text>
      <text x="230" y="300" class="meta" fill="{DIM}">/</text>
      <text x="252" y="300" class="meta">github.com/RAGHUL-web-dev</text>
    </g>
  </g>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="none" stroke="{BORDER}"/>
</svg>""")


# ---------------------------------------------------------------- TERMINAL (about)
def terminal():
    W, H = 1000, 360
    T = 18
    lines = [
        ("cmd", "whoami"),
        ("out", "Raghul J  —  Software Engineer  ·  Chennai, India"),
        ("cmd", "cat mission.txt"),
        ("out", "Turning ideas into reliable, scalable, production-ready AI systems."),
        ("cmd", "ls ./currently_exploring"),
        ("out", "LLMs/  RAG/  AI-Agents/  Computer-Vision/  System-Design/  DSA/"),
        ("cmd", "echo $MOTTO"),
        ("out", "Build. Learn. Improve."),
    ]
    cw = 10.8
    t = 0.6
    rows, clips = [], []
    for i, (kind, text) in enumerate(lines):
        y = 96 + i * 30
        if kind == "cmd":
            prefix = f'<tspan fill="{ACCENT}">raghul@dev</tspan><tspan fill="{DIM}"> ~ $ </tspan>'
            pw = len("raghul@dev ~ $ ") * cw
            dur = len(text) * 0.07 + 0.2
            body = f'<tspan fill="{TEXT}">{text}</tspan>'
        else:
            prefix, pw, dur = "", 0, 0.35
            last = i == len(lines) - 1
            weight = ' font-weight="700"' if last else ""
            body = f'<tspan fill="{ACCENT if last else MUTED}"{weight}>{text}</tspan>'
        full = pw + (len(text) + 2) * cw + 20
        a, b = t / T, min((t + dur) / T, 0.93)
        clips.append(
            f'<clipPath id="c{i}"><rect x="40" y="{y - 22}" height="32" width="0">'
            f'<animate attributeName="width" values="{pw:.0f};{pw:.0f};{full:.0f};{full:.0f};0" keyTimes="0;{a:.4f};{b:.4f};0.96;1" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>')
        rows.append(f'<text x="40" y="{y}" clip-path="url(#c{i})" class="t">{prefix}{body}</text>')
        t += dur + (0.5 if kind == "cmd" else 0.9)

    write("about-terminal.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="whoami: Raghul J, Software Engineer in Chennai, India. Mission: turning ideas into reliable, scalable, production-ready AI systems. Exploring LLMs, RAG, AI agents, computer vision, system design and DSA. Motto: Build. Learn. Improve.">
  <defs>{''.join(clips)}</defs>
  <style>
    .t{{font:500 17px {MONO}}}
    .title{{font:500 13px {MONO};fill:{DIM}}}
    .cur{{animation:blink 1s steps(1) infinite}}
    {BLINK}
    {REDUCED}
  </style>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>
  <path d="M.5 10.5a10 10 0 0 1 10-10h{W - 21}a10 10 0 0 1 10 10V42H.5z" fill="{BG}"/>
  <line x1="0" y1="42" x2="{W}" y2="42" stroke="{BORDER}"/>
  <circle cx="24" cy="21" r="6" fill="{BORDER}"/><circle cx="44" cy="21" r="6" fill="{BORDER}"/><circle cx="64" cy="21" r="6" fill="{BORDER}"/>
  <text x="{W / 2}" y="26" text-anchor="middle" class="title">~/profile — zsh</text>
  {''.join(rows)}
  <rect x="40" y="{96 + len(lines) * 30 - 16}" width="10" height="19" fill="{ACCENT}" class="cur"/>
</svg>""")


# ---------------------------------------------------------------- ARCHITECTURE
def architecture():
    W, H = 1200, 580
    xs = [250, 600, 950]
    bw, bh = 260, 64
    rows = [
        (36, [("Frontend", "React · Next.js · GSAP"), ("Backend", "Node.js · NestJS · APIs"), ("Cloud", "AWS · Docker · Vercel")]),
        (222, [("LLMs", "Mistral · Local models"), ("RAG", "Retrieval · Grounding"), ("Agents", "Tools · Planning · Memory")]),
        (408, [("Evaluation", "Benchmarks · Evals"), ("Observability", "Traces · Logs · Cost"), ("Reliability", "Guardrails · Governance")]),
    ]
    hubs = [(154, "AI SYSTEMS"), (340, "PRODUCTION AI"), (524, "AI ENGINEERING")]
    stage = ["01 · FOUNDATIONS", "02 · INTELLIGENCE", "03 · PRODUCTION"]

    boxes, wires, flows = [], [], []
    for ri, (y, items) in enumerate(rows):
        boxes.append(f'<text x="40" y="{y - 10}" class="stage">{stage[ri]}</text>' if ri else
                     f'<text x="40" y="{y - 12}" class="stage">{stage[ri]}</text>')
        for ci, (title, sub) in enumerate(items):
            cx = xs[ci]
            d = ri * 0.3 + ci * 0.1
            x0 = cx - bw / 2
            boxes.append(f"""
    <g class="pop" style="animation-delay:{d:.2f}s">
      <rect x="{x0}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="{PANEL}" stroke="{BORDER}"/>
      <rect x="{x0}" y="{y + 14}" width="3" height="{bh - 28}" fill="{ACCENT}"/>
      <text x="{x0 + 22}" y="{y + 28}" class="bt">{title}</text>
      <text x="{x0 + 22}" y="{y + 49}" class="bs">{sub}</text>
    </g>""")
            hy = hubs[ri][0]
            p = f"M{cx} {y + bh} C{cx} {y + bh + 30} 600 {hy - 34} 600 {hy - 16}"
            wires.append(f'<path d="{p}"/>')
            flows.append(f'<path d="{p}" style="animation-delay:-{ci * 0.5:.1f}s"/>')
            if ri > 0:
                py = hubs[ri - 1][0]
                p2 = f"M600 {py + 16} C600 {py + 34} {cx} {y - 30} {cx} {y}"
                wires.append(f'<path d="{p2}"/>')
                flows.append(f'<path d="{p2}" style="animation-delay:-{ci * 0.6:.1f}s"/>')

    hub_svg = []
    for i, (hy, label) in enumerate(hubs):
        final = i == len(hubs) - 1
        w, h = (300, 40) if final else (230, 32)
        hub_svg.append(
            f'<rect x="{600 - w / 2}" y="{hy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" '
            f'fill="{ACCENT if final else BG}" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<text x="600" y="{hy + (6 if final else 5)}" text-anchor="middle" class="hub" '
            f'font-size="{16 if final else 13}" fill="{BG if final else ACCENT}">{label}</text>')

    write("architecture.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Engineering journey: Frontend, Backend and Cloud lead into AI Systems (LLMs, RAG, Agents), then Production AI (Evaluation, Observability, Reliability), converging on AI Engineering.">
  <style>
    .wires path{{fill:none;stroke:{BORDER};stroke-width:1.3}}
    .flows path{{fill:none;stroke:{ACCENT};stroke-width:1.8;stroke-linecap:round;stroke-dasharray:4 26;animation:flow 2s linear infinite}}
    @keyframes flow{{to{{stroke-dashoffset:-30}}}}
    .bt{{font:600 18px {SANS};fill:{TEXT}}}
    .bs{{font:400 13px {MONO};fill:{MUTED}}}
    .hub{{font-family:{SANS};font-weight:700;letter-spacing:2.5px}}
    .stage{{font:600 11px {MONO};fill:{DIM};letter-spacing:2px}}
    .pop{{opacity:0;animation:fade .6s ease-out forwards}}
    {FADE}
    {REDUCED}
  </style>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>
  <g class="wires">{''.join(wires)}</g>
  <g class="flows">{''.join(flows)}</g>
  {''.join(boxes)}
  {''.join(hub_svg)}
</svg>""")


# ---------------------------------------------------------------- PROJECT CARDS
def card(fname, title, tagline, tags, visual, extra_style="", status=""):
    W, H = 600, 330
    tag_svg, x = [], 24
    for t in tags:
        w = len(t) * 7.8 + 22
        tag_svg.append(f'<rect x="{x}" y="278" width="{w:.0f}" height="26" rx="13" fill="{ACCENT_BG}"/>'
                       f'<text x="{x + w / 2:.0f}" y="295" text-anchor="middle" class="tag">{esc(t)}</text>')
        x += w + 8
    write(fname, f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}: {tagline}">
  <defs><clipPath id="vis"><rect x="12" y="12" width="{W - 24}" height="170" rx="6"/></clipPath></defs>
  <style>
    .ttl{{font:600 23px {SANS};fill:{TEXT}}}
    .tl{{font:400 15px {SANS};fill:{MUTED}}}
    .tag{{font:500 12.5px {MONO};fill:{ACCENT}}}
    .lbl{{font:600 11.5px {MONO};fill:{MUTED};letter-spacing:1px}}
    .st{{font:500 12px {MONO};fill:{MUTED}}}
    {extra_style}
    {REDUCED}
  </style>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>
  <rect x="12" y="12" width="{W - 24}" height="170" rx="6" fill="{INSET}" stroke="{BORDER}" stroke-opacity=".6"/>
  <g clip-path="url(#vis)">{visual}</g>
  <text x="24" y="222" class="ttl">{title}</text>
  <text x="{W - 24}" y="221" text-anchor="end" class="st">{status}</text>
  <text x="24" y="250" class="tl">{tagline}</text>
  {''.join(tag_svg)}
</svg>""")


def projects():
    # ---- TruthLens
    mods = ["TEXT", "IMAGE", "VIDEO", "AUDIO", "URL"]
    chips = "".join(
        f'<rect x="{42 + i * 106}" y="56" width="92" height="50" rx="6" class="m" style="animation-delay:{i * 0.5:.1f}s"/>'
        f'<text x="{88 + i * 106}" y="86" text-anchor="middle" class="lbl" style="fill:{TEXT}">{m}</text>'
        for i, m in enumerate(mods))
    tl = f"""
      <text x="28" y="38" class="lbl">MULTIMODAL ANALYSIS</text>
      {chips}
      <line x1="0" y1="46" x2="0" y2="116" stroke="{ACCENT}" stroke-width="1.5" class="beam"/>
      <line x1="42" y1="132" x2="558" y2="132" stroke="{BORDER}"/>
      <g class="v1"><circle cx="48" cy="156" r="4" fill="{OK}"/><text x="60" y="160" class="lbl" style="fill:{TEXT}">VERDICT  <tspan fill="{OK}" style="fill:{OK}">LIKELY AUTHENTIC</tspan></text></g>
      <g class="v2"><circle cx="48" cy="156" r="4" fill="{WARN}"/><text x="60" y="160" class="lbl" style="fill:{TEXT}">VERDICT  <tspan style="fill:{WARN}">LIKELY MISLEADING</tspan></text></g>"""
    tl_style = f"""
    .m{{fill:{BG};stroke:{BORDER};animation:lit 2.5s ease-in-out infinite}}
    @keyframes lit{{0%,100%{{stroke:{BORDER}}}20%{{stroke:{ACCENT};fill:{ACCENT_BG}}}45%{{stroke:{BORDER};fill:{BG}}}}}
    .beam{{animation:sweep 2.5s linear infinite}}
    @keyframes sweep{{from{{transform:translateX(30px)}}to{{transform:translateX(570px)}}}}
    .v1{{animation:v 7s infinite}} .v2{{animation:v 7s -3.5s infinite}}
    @keyframes v{{0%,46%{{opacity:1}}50%,96%{{opacity:0}}100%{{opacity:1}}}}"""
    card("project-truthlens.svg", "TruthLens", "AI-powered multimodal misinformation detection",
         ["Next.js", "Python", "PyTorch", "RAG"], tl, tl_style, "AI · NLP · CV")

    # ---- Jarvis
    bars = []
    for i in range(40):
        x = 40 + i * 13
        if 236 < x < 364:
            continue
        dl = round((math.sin(i * 1.7) + 1) * 0.6, 2)
        dur = round(0.8 + (i % 5) * 0.14, 2)
        bars.append(f'<rect x="{x}" y="72" width="4" height="56" rx="2" class="bar" style="animation-duration:{dur}s;animation-delay:-{dl}s"/>')
    jv = f"""
      <text x="28" y="38" class="lbl">OFFLINE · LOCAL LLM</text>
      {''.join(bars)}
      <circle cx="300" cy="100" r="30" fill="none" stroke="{ACCENT}" class="ring"/>
      <circle cx="300" cy="100" r="30" fill="none" stroke="{ACCENT}" class="ring" style="animation-delay:-1.5s"/>
      <circle cx="300" cy="100" r="26" fill="{ACCENT_BG}" stroke="{ACCENT}" stroke-width="2"/>
      <path d="M294 88a6 6 0 0 1 12 0v12a6 6 0 0 1-12 0z M289 100a11 11 0 0 0 22 0 M300 111v6" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/>
      <text x="572" y="166" text-anchor="end" class="lbl">LISTENING<tspan class="dots">_</tspan></text>"""
    jv_style = f"""
    .bar{{fill:{ACCENT};opacity:.85;transform-box:fill-box;transform-origin:center;animation:eq 1s ease-in-out infinite alternate}}
    @keyframes eq{{from{{transform:scaleY(.1)}}to{{transform:scaleY(1)}}}}
    .ring{{transform-origin:300px 100px;animation:ripple 3s ease-out infinite;stroke-width:1.5}}
    @keyframes ripple{{from{{transform:scale(1);opacity:.8}}to{{transform:scale(2.3);opacity:0}}}}
    .dots{{animation:blink 1s steps(1) infinite}}{BLINK}"""
    card("project-jarvis.svg", "Jarvis AI", "Offline personal AI assistant built on local LLMs",
         ["Python", "Mistral", "Whisper", "TTS"], jv, jv_style, "Voice · Agents")

    # ---- Deepfake
    random.seed(3)
    pts = []
    for _ in range(24):
        a = random.uniform(0, 2 * math.pi)
        rr = random.uniform(0.2, 0.95)
        pts.append((150 + math.cos(a) * 50 * rr, 98 + math.sin(a) * 62 * rr))
    pts += [(132, 84), (168, 84), (150, 104), (138, 124), (162, 124)]
    mesh = "".join(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>'
                   for i, (x1, y1) in enumerate(pts) for (x2, y2) in pts[i + 1:]
                   if math.hypot(x1 - x2, y1 - y2) < 32)
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2"/>' for x, y in pts)
    frames = "".join(f'<rect x="{300 + i * 45}" y="46" width="37" height="37" rx="4" class="fr" style="animation-delay:{i * 0.3:.1f}s"/>'
                     for i in range(6))
    df = f"""
      <g stroke="{BORDER}" stroke-width="1">{mesh}</g>
      <g fill="{ACCENT}">{dots}</g>
      <path d="M86 28h16M86 28v16M214 28h-16M214 28v16M86 168h16M86 168v-16M214 168h-16M214 168v-16" stroke="{TEXT}" stroke-width="2" fill="none"/>
      <rect class="scanl" x="86" y="28" width="128" height="1.5" fill="{ACCENT}"/>
      <text x="300" y="36" class="lbl">FRAME EXTRACTION</text>
      {frames}
      <text x="300" y="114" class="lbl">EFFICIENTNET-B4 · SCORE</text>
      <rect x="300" y="124" width="258" height="6" rx="3" fill="{BORDER}"/>
      <rect class="conf" x="300" y="124" width="258" height="6" rx="3" fill="{ACCENT}"/>
      <text x="300" y="160" class="lbl">CLASSIFICATION</text>
      <text x="558" y="160" text-anchor="end" class="lbl" style="fill:{ALERT}">MANIPULATED</text>"""
    df_style = f"""
    .scanl{{animation:scanv 2.6s ease-in-out infinite alternate}}
    @keyframes scanv{{to{{transform:translateY(139px)}}}}
    .conf{{transform-box:fill-box;transform-origin:left;animation:fill 4s ease-out infinite}}
    @keyframes fill{{0%{{transform:scaleX(0)}}60%,100%{{transform:scaleX(.9)}}}}
    .fr{{fill:{BG};stroke:{BORDER};animation:frm 1.8s ease-in-out infinite}}
    @keyframes frm{{0%,100%{{stroke:{BORDER}}}30%{{stroke:{ACCENT};fill:{ACCENT_BG}}}}}"""
    card("project-deepfake.svg", "Deepfake Detection", "Deep learning system for manipulated facial media",
         ["PyTorch", "EfficientNet", "FaceForensics++"], df, df_style, "Computer Vision")

    # ---- AgentOps
    random.seed(11)
    pl = [(36 + i * 22, 150 - (40 + 28 * math.sin(i / 2.2) + random.uniform(-10, 10))) for i in range(13)]
    poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in pl)
    agents = []
    for i, (nm, c) in enumerate([("planner", OK), ("retriever", OK), ("executor", WARN), ("evaluator", OK)]):
        y = 48 + i * 30
        agents.append(f"""
      <circle cx="358" cy="{y - 4}" r="4" fill="{c}"><animate attributeName="opacity" values="1;.3;1" dur="{1.4 + i * 0.3:.1f}s" repeatCount="indefinite"/></circle>
      <text x="372" y="{y}" class="lbl" style="fill:{TEXT}">agent.{nm}</text>
      <rect x="508" y="{y - 8}" width="50" height="6" rx="3" fill="{BORDER}"/>
      <rect x="508" y="{y - 8}" width="50" height="6" rx="3" fill="{ACCENT}" class="load" style="animation-delay:-{i * 0.7:.1f}s"/>""")
    ao = f"""
      <text x="28" y="38" class="lbl">TRACE LATENCY</text>
      <g stroke="{BORDER}" stroke-dasharray="2 4">{''.join(f'<line x1="32" x2="310" y1="{y}" y2="{y}"/>' for y in (70, 100, 130, 160))}</g>
      <polyline points="{poly}" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-linejoin="round" class="line"/>
      <circle r="4" fill="{ACCENT}"><animateMotion dur="5s" repeatCount="indefinite" path="M{poly.replace(' ', ' L')}"/></circle>
      <line x1="338" y1="24" x2="338" y2="170" stroke="{BORDER}"/>
      {''.join(agents)}
      <text x="352" y="166" class="lbl"><tspan style="fill:{OK}">●</tspan> LIVE · TRACES · EVALS · COST</text>"""
    ao_style = f"""
    .line{{stroke-dasharray:400;animation:draw 5s linear infinite}}
    @keyframes draw{{from{{stroke-dashoffset:400}}60%,100%{{stroke-dashoffset:0}}}}
    .load{{transform-box:fill-box;transform-origin:left;animation:ld 2.2s ease-in-out infinite alternate}}
    @keyframes ld{{from{{transform:scaleX(.15)}}to{{transform:scaleX(1)}}}}"""
    card("project-agentops.svg", "AI AgentOps", "Operating AI agents reliably in production",
         ["Python", "LLMs", "Agents", "Observability"], ao, ao_style, "LLMOps")


# ---------------------------------------------------------------- DSA
def dsa():
    W, H = 1100, 250
    topics = ["Arrays", "Strings", "Linked Lists", "Stacks & Queues", "Recursion", "Trees",
              "Graphs", "Sorting & Searching", "Dynamic Programming", "System Design"]
    step = 0.7
    T = len(topics) * step + 1.5
    chips = []
    for i, t in enumerate(topics):
        r, c = divmod(i, 5)
        w = 200
        x, y = 30 + c * (w + 12), 100 + r * 66
        a, b = i * step / T, (i * step + 0.5) / T
        kt = f"0;{a:.3f};{b:.3f};{min(b + .05, .99):.3f};1"
        chips.append(f"""
    <rect x="{x}" y="{y}" width="{w}" height="48" rx="8" fill="{PANEL}" stroke="{BORDER}">
      <animate attributeName="stroke" values="{BORDER};{BORDER};{ACCENT};{ACCENT};{ACCENT}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/>
    </rect>
    <circle cx="{x + 18}" cy="{y + 24}" r="4" fill="{BORDER}">
      <animate attributeName="fill" values="{BORDER};{BORDER};{ACCENT};{ACCENT};{ACCENT}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/>
    </circle>
    <text x="{x + 32}" y="{y + 29}" class="chip">{esc(t)}</text>""")
    write("dsa.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Problem solving in C++: {esc(', '.join(topics))}">
  <style>
    .code{{font:500 18px {MONO};fill:{TEXT}}}
    .chip{{font:500 14.5px {SANS};fill:{TEXT}}}
    .meta{{font:600 11.5px {MONO};fill:{DIM};letter-spacing:2px}}
    .cur{{animation:blink 1s steps(1) infinite}}{BLINK}
    {REDUCED}
  </style>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>
  <text x="30" y="50" class="code"><tspan fill="{ACCENT}">while</tspan> (learning) {{ solve(problem); improve(); }}<tspan class="cur" fill="{ACCENT}">▍</tspan></text>
  <text x="{W - 30}" y="50" text-anchor="end" class="meta">{esc('C++ · DATA STRUCTURES & ALGORITHMS')}</text>
  <rect x="30" y="70" width="{W - 60}" height="2" fill="{BORDER}"/>
  <rect x="30" y="70" width="0" height="2" fill="{ACCENT}"><animate attributeName="width" values="0;{W - 60}" dur="{T}s" repeatCount="indefinite"/></rect>
  {''.join(chips)}
</svg>""")


# ---------------------------------------------------------------- DIVIDER + FOOTER
def divider():
    write("divider.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="12" viewBox="0 0 1200 12">
  <style>.c{{animation:run 6s ease-in-out infinite alternate}}@keyframes run{{from{{transform:translateX(0)}}to{{transform:translateX(1140px)}}}}{REDUCED}</style>
  <rect x="0" y="5.5" width="1200" height="1" fill="{BORDER}"/>
  <rect class="c" x="0" y="5" width="60" height="2" fill="{ACCENT}"/>
</svg>""")


def footer():
    W, H = 1200, 130
    write("footer.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Build. Learn. Improve.">
  <style>
    .m{{font:600 24px {SANS};fill:{TEXT};letter-spacing:6px}}
    .s{{font:400 13px {MONO};fill:{MUTED};letter-spacing:1px}}
    .c{{animation:run 5s ease-in-out infinite alternate}}@keyframes run{{from{{transform:translateX(0)}}to{{transform:translateX(220px)}}}}
    {REDUCED}
  </style>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="{BORDER}"/>
  <text x="600" y="58" text-anchor="middle" class="m">BUILD · LEARN · IMPROVE</text>
  <rect x="470" y="76" width="260" height="1" fill="{BORDER}"/>
  <rect class="c" x="470" y="75.5" width="40" height="2" fill="{ACCENT}"/>
  <text x="600" y="104" text-anchor="middle" class="s">Thanks for visiting — let's build something meaningful.</text>
</svg>""")


hero(); terminal(); architecture(); projects(); dsa(); divider(); footer()
