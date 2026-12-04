"""Generates the animated SVG assets for the GitHub profile README."""
import os, sys, math, random

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', 'Inter', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'Courier New', monospace"
CYAN, VIOLET, PINK, GREEN, AMBER = "#22d3ee", "#a78bfa", "#f472b6", "#34d399", "#fbbf24"

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def write(name, body):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body.strip() + "\n")
    print("wrote", name)


def common_defs():
    return f"""
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/>
    </linearGradient>
    <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0d1323"/><stop offset="1" stop-color="#130f26"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""


# ---------------------------------------------------------------- HERO
def hero():
    W, H = 1200, 380
    random.seed(7)
    # neural network on the right
    layers = [
        [(820, y) for y in (110, 190, 270)],
        [(930, y) for y in (70, 150, 230, 310)],
        [(1040, y) for y in (110, 190, 270)],
        [(1130, 190)],
    ]
    edges, pulses = [], []
    k = 0
    for a, b in zip(layers, layers[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="edge"/>')
                d = round(random.uniform(0, 3), 2)
                pulses.append(
                    f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="pulse" style="animation-delay:-{d}s"/>')
                k += 1
    nodes = []
    for li, layer in enumerate(layers):
        color = [CYAN, VIOLET, PINK, GREEN][li]
        for ni, (x, y) in enumerate(layer):
            delay = round((li * 0.4 + ni * 0.25) % 2.4, 2)
            nodes.append(f"""
      <circle cx="{x}" cy="{y}" r="16" fill="{color}" opacity=".12">
        <animate attributeName="r" values="12;20;12" dur="2.4s" begin="{delay}s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values=".25;0;.25" dur="2.4s" begin="{delay}s" repeatCount="indefinite"/>
      </circle>
      <circle cx="{x}" cy="{y}" r="7" fill="#0b0f1a" stroke="{color}" stroke-width="2.5" filter="url(#glow)"/>""")

    # starfield particles
    stars = []
    for i in range(46):
        x, y = random.randint(10, W - 10), random.randint(10, H - 10)
        r = random.choice([0.8, 1, 1.2, 1.6])
        dur = round(random.uniform(2.5, 6), 1)
        dl = round(random.uniform(0, 5), 1)
        stars.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" class="star" style="animation-duration:{dur}s;animation-delay:-{dl}s"/>')

    roles = [
        "Software Engineer",
        "Full-Stack Developer",
        "AI / ML Builder",
        "LLM · RAG · Agents",
    ]
    role_txt = "".join(
        f'<text x="72" y="262" class="role" style="animation-delay:{i * 3}s">{r}</text>' for i, r in enumerate(roles))

    write("hero.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Raghul J — Software Engineer building AI-powered and scalable software systems">
  <defs>
    {common_defs()}
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#070b16"/><stop offset=".55" stop-color="#0d1226"/><stop offset="1" stop-color="#1a0f33"/>
    </linearGradient>
    <linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="900" y2="0" spreadMethod="repeat">
      <stop offset="0" stop-color="{CYAN}"/><stop offset=".33" stop-color="{VIOLET}"/><stop offset=".66" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="900 0" dur="6s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="orb1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".45"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
    <radialGradient id="orb2"><stop offset="0" stop-color="{CYAN}" stop-opacity=".35"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity=".04"/>
    </pattern>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  </defs>
  <style>
    .edge{{stroke:#8b9cff;stroke-opacity:.12;stroke-width:1.2}}
    .pulse{{stroke:url(#brand);stroke:{CYAN};stroke-width:2;stroke-linecap:round;stroke-dasharray:6 180;animation:flow 3s linear infinite;opacity:.9}}
    @keyframes flow{{from{{stroke-dashoffset:186}}to{{stroke-dashoffset:0}}}}
    .star{{animation:twinkle 4s ease-in-out infinite}}
    @keyframes twinkle{{0%,100%{{opacity:.08}}50%{{opacity:.8}}}}
    .drift1{{animation:drift 14s ease-in-out infinite}}
    .drift2{{animation:drift 18s ease-in-out infinite reverse}}
    @keyframes drift{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(60px,30px)}}}}
    .hello{{font:600 22px {MONO};fill:#94a3b8;opacity:0;animation:rise .8s .2s ease-out forwards}}
    .name{{font:800 92px {SANS};fill:url(#shine);letter-spacing:2px;opacity:0;animation:rise .9s .5s ease-out forwards}}
    .role{{font:600 30px {SANS};fill:#e2e8f0;opacity:0;animation:roles 12s ease-in-out infinite}}
    @keyframes roles{{0%{{opacity:0;transform:translateY(14px)}}4%,21%{{opacity:1;transform:translateY(0)}}25%,100%{{opacity:0;transform:translateY(-14px)}}}}
    .caret{{animation:blink 1s steps(1) infinite}}
    @keyframes blink{{50%{{opacity:0}}}}
    .chip{{font:500 15px {SANS};fill:#cbd5e1}}
    .chips{{opacity:0;animation:rise .8s 1.1s ease-out forwards}}
    @keyframes rise{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:translateY(0)}}}}
    .ring{{transform-origin:975px 190px;animation:spin 30s linear infinite}}
    .ring2{{transform-origin:975px 190px;animation:spin 20s linear infinite reverse}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    {REDUCED}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <circle class="drift1" cx="980" cy="120" r="260" fill="url(#orb1)"/>
    <circle class="drift2" cx="160" cy="320" r="240" fill="url(#orb2)"/>
    {''.join(stars)}

    <circle class="ring" cx="975" cy="190" r="168" fill="none" stroke="{VIOLET}" stroke-opacity=".25" stroke-dasharray="2 10"/>
    <circle class="ring2" cx="975" cy="190" r="140" fill="none" stroke="{CYAN}" stroke-opacity=".18" stroke-dasharray="40 18 4 18"/>
    {''.join(edges)}
    {''.join(pulses)}
    {''.join(nodes)}

    <text x="72" y="104" class="hello">&gt; hello_world, I'm<tspan class="caret" fill="{CYAN}"> _</tspan></text>
    <text x="66" y="196" class="name">RAGHUL J</text>
    <rect x="72" y="226" width="4" height="44" rx="2" fill="url(#brand)"/>
    <g transform="translate(14 0)">{role_txt}</g>

    <g class="chips">
      <rect x="72" y="298" width="186" height="38" rx="19" fill="#ffffff" fill-opacity=".05" stroke="{CYAN}" stroke-opacity=".45"/>
      <circle cx="94" cy="317" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
      <text x="108" y="322" class="chip">Chennai, India</text>
      <rect x="272" y="298" width="356" height="38" rx="19" fill="#ffffff" fill-opacity=".05" stroke="{VIOLET}" stroke-opacity=".45"/>
      <text x="292" y="322" class="chip">Building AI-powered &amp; scalable systems</text>
    </g>
    <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="none" stroke="url(#brand)" stroke-opacity=".5" stroke-width="1.5"/>
  </g>
</svg>""")


# ---------------------------------------------------------------- TERMINAL (about)
def terminal():
    W, H = 1000, 380
    T = 18  # loop seconds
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
    char_w = 10.8  # approx width of a 18px mono char
    t = 0.6
    rows, clips = [], []
    for i, (kind, text) in enumerate(lines):
        y = 104 + i * 32
        prefix_w = 0
        if kind == "cmd":
            prefix = f'<tspan fill="{GREEN}">raghul</tspan><tspan fill="#64748b">@</tspan><tspan fill="{CYAN}">dev</tspan><tspan fill="#64748b"> ~ $ </tspan>'
            prefix_w = len("raghul@dev ~ $ ") * char_w
            dur = len(text) * 0.07 + 0.2
            color = "#f1f5f9"
        else:
            prefix = f'<tspan fill="{VIOLET}">❯ </tspan>'
            prefix_w = 0
            dur = 0.35
            color = "#cbd5e1" if i != len(lines) - 1 else None
        full_w = prefix_w + (len(text) + 2) * char_w + 20
        start = t / T
        end = min((t + dur) / T, 0.93)
        kt = f"0;{start:.4f};{end:.4f};0.96;1"
        vals = f"{prefix_w if kind == 'cmd' else 0:.0f};{prefix_w if kind == 'cmd' else 0:.0f};{full_w:.0f};{full_w:.0f};0"
        clips.append(
            f'<clipPath id="c{i}"><rect x="40" y="{y - 24}" height="34" width="0">'
            f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>')
        fill = f'fill="{color}"' if color else 'fill="url(#brand)" font-weight="700"'
        rows.append(f'<text x="40" y="{y}" clip-path="url(#c{i})" class="t">{prefix}<tspan {fill}>{text}</tspan></text>')
        t += dur + (0.5 if kind == "cmd" else 0.9)
    write("about-terminal.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: whoami — Raghul J, Software Engineer in Chennai. Mission: turning ideas into reliable, scalable, production-ready AI systems. Exploring LLMs, RAG, AI agents, computer vision, system design and DSA. Motto: Build. Learn. Improve.">
  <defs>{common_defs()}{''.join(clips)}</defs>
  <style>
    .t{{font:500 18px {MONO}}}
    .title{{font:500 14px {MONO};fill:#64748b}}
    .cur{{animation:blink 1s steps(1) infinite}}
    @keyframes blink{{50%{{opacity:0}}}}
    .scan{{animation:scan 6s linear infinite}}
    @keyframes scan{{from{{transform:translateY(-40px)}}to{{transform:translateY({H}px)}}}}
    {REDUCED}
  </style>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="url(#panel)" stroke="url(#brand)" stroke-opacity=".55" stroke-width="1.5"/>
  <path d="M1 17a16 16 0 0 1 16-16h{W - 34}a16 16 0 0 1 16 16v31H1z" fill="#ffffff" fill-opacity=".04"/>
  <circle cx="30" cy="25" r="7" fill="#ff5f57"/><circle cx="54" cy="25" r="7" fill="#febc2e"/><circle cx="78" cy="25" r="7" fill="#28c840"/>
  <text x="{W / 2}" y="30" text-anchor="middle" class="title">raghul@dev: ~/profile — zsh</text>
  {''.join(rows)}
  <rect x="40" y="{104 + len(lines) * 32 - 18}" width="11" height="20" fill="{CYAN}" class="cur"/>
  <rect class="scan" x="2" y="0" width="{W - 4}" height="40" fill="url(#brand)" opacity=".035"/>
</svg>""")


# ---------------------------------------------------------------- ARCHITECTURE FLOW
def architecture():
    W, H = 1200, 600
    xs = [250, 600, 950]
    bw, bh = 250, 66
    rows = [
        (40, [("Frontend", "React · Next.js · GSAP"), ("Backend", "Node.js · NestJS · APIs"), ("Cloud", "AWS · Docker · Vercel")], CYAN),
        (230, [("LLMs", "Mistral · Local models"), ("RAG", "Retrieval · Grounding"), ("Agents", "Tools · Planning · Memory")], VIOLET),
        (420, [("Evaluation", "Benchmarks · Evals"), ("Observability", "Traces · Logs · Cost"), ("Reliability", "Guardrails · Governance")], PINK),
    ]
    hubs = [(160, "AI SYSTEMS", VIOLET), (350, "PRODUCTION AI", PINK), (540, "AI ENGINEERING", None)]

    boxes, paths, flows = [], [], []
    for ri, (y, items, col) in enumerate(rows):
        for ci, (title, sub) in enumerate(items):
            cx = xs[ci]
            d = ri * 0.35 + ci * 0.12
            boxes.append(f"""
    <g class="pop" style="animation-delay:{d:.2f}s">
      <rect x="{cx - bw / 2}" y="{y}" width="{bw}" height="{bh}" rx="14" fill="url(#panel)" stroke="{col}" stroke-opacity=".6" stroke-width="1.4"/>
      <circle cx="{cx - bw / 2 + 22}" cy="{y + 24}" r="5" fill="{col}"><animate attributeName="opacity" values="1;.25;1" dur="2s" begin="{d:.2f}s" repeatCount="indefinite"/></circle>
      <text x="{cx - bw / 2 + 36}" y="{y + 29}" class="bt">{title}</text>
      <text x="{cx - bw / 2 + 22}" y="{y + 51}" class="bs">{sub}</text>
    </g>""")
            # box -> next hub
            hy = hubs[ri][0]
            p = f"M{cx} {y + bh} C{cx} {y + bh + 30} 600 {hy - 34} 600 {hy - 17}"
            paths.append(f'<path d="{p}" class="wire"/>')
            flows.append(f'<path d="{p}" class="flow" stroke="{col}" style="animation-delay:-{ci * 0.4:.1f}s"/>')
            # previous hub -> box
            if ri > 0:
                py = hubs[ri - 1][0]
                p2 = f"M600 {py + 17} C600 {py + 34} {cx} {y - 30} {cx} {y}"
                paths.append(f'<path d="{p2}" class="wire"/>')
                flows.append(f'<path d="{p2}" class="flow" stroke="{hubs[ri - 1][2]}" style="animation-delay:-{ci * 0.5:.1f}s"/>')

    hub_svg = []
    for hy, label, col in hubs:
        w = 260 if col else 340
        h = 34 if col else 46
        stroke = col if col else "url(#brand)"
        fill = "#0b0f1a"
        txt = "url(#brand)" if not col else "#f1f5f9"
        size = 15 if col else 20
        hub_svg.append(f"""
    <g>
      <rect x="{600 - w / 2}" y="{hy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{stroke}" stroke-width="{1.6 if col else 2.4}" {'filter="url(#glow)"' if not col else ''}/>
      <text x="600" y="{hy + size / 3}" text-anchor="middle" class="hub" font-size="{size}" fill="{txt}">{label}</text>
    </g>""")

    write("architecture.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Engineering journey: Frontend, Backend and Cloud feed into AI Systems (LLMs, RAG, Agents), which feed into Production AI (Evaluation, Observability, Reliability), converging on AI Engineering.">
  <defs>{common_defs()}
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" fill-opacity=".06"/></pattern>
  </defs>
  <style>
    .wire{{fill:none;stroke:#94a3b8;stroke-opacity:.18;stroke-width:1.5}}
    .flow{{fill:none;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:8 22;animation:flow 1.6s linear infinite}}
    @keyframes flow{{to{{stroke-dashoffset:-30}}}}
    .bt{{font:700 19px {SANS};fill:#f1f5f9}}
    .bs{{font:500 13.5px {MONO};fill:#94a3b8}}
    .hub{{font-family:{SANS};font-weight:800;letter-spacing:3px}}
    .pop{{opacity:0;animation:pop .7s ease-out forwards}}
    @keyframes pop{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
    {REDUCED}
  </style>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="#080c18" stroke="url(#brand)" stroke-opacity=".35"/>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="20" fill="url(#dots)"/>
  {''.join(paths)}
  {''.join(flows)}
  {''.join(boxes)}
  {''.join(hub_svg)}
</svg>""")


# ---------------------------------------------------------------- PROJECT CARDS
def card(fname, title, tagline, tags, accent, visual, extra_style="", aria=""):
    W, H = 600, 340
    tag_svg, x = [], 28
    for t in tags:
        w = len(t) * 8.2 + 26
        tag_svg.append(f'<rect x="{x}" y="290" width="{w:.0f}" height="28" rx="14" fill="{accent}" fill-opacity=".1" stroke="{accent}" stroke-opacity=".5"/>'
                       f'<text x="{x + w / 2:.0f}" y="309" text-anchor="middle" class="tag">{t}</text>')
        x += w + 8
    write(fname, f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{aria or title + ': ' + tagline}">
  <defs>{common_defs()}
    <clipPath id="vis"><rect x="14" y="14" width="{W - 28}" height="172" rx="12"/></clipPath>
  </defs>
  <style>
    .ttl{{font:800 26px {SANS};fill:#f8fafc}}
    .tl{{font:500 15px {SANS};fill:#94a3b8}}
    .tag{{font:600 13px {MONO};fill:#e2e8f0}}
    .lbl{{font:700 12px {MONO};fill:#cbd5e1;letter-spacing:1px}}
    .border{{stroke-dasharray:60 1800;animation:trace 7s linear infinite}}
    @keyframes trace{{to{{stroke-dashoffset:-1860}}}}
    {extra_style}
    {REDUCED}
  </style>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#panel)" stroke="#ffffff" stroke-opacity=".08"/>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{accent}" stroke-width="2.5" class="border" filter="url(#glow)"/>
  <rect x="14" y="14" width="{W - 28}" height="172" rx="12" fill="#060912"/>
  <g clip-path="url(#vis)">{visual}</g>
  <text x="28" y="232" class="ttl">{title}</text>
  <text x="28" y="262" class="tl">{tagline}</text>
  {''.join(tag_svg)}
</svg>""")


def projects():
    # TruthLens: modality chips + scanning beam + verdict
    mods = ["TEXT", "IMAGE", "VIDEO", "AUDIO", "URL"]
    chips = []
    for i, m in enumerate(mods):
        x = 44 + i * 106
        chips.append(f"""
      <g class="m" style="animation-delay:{i * 0.6:.1f}s">
        <rect x="{x}" y="60" width="90" height="56" rx="10" fill="#0f172a" stroke="{CYAN}" stroke-opacity=".35"/>
        <text x="{x + 45}" y="93" text-anchor="middle" class="lbl">{m}</text>
      </g>""")
    tl_vis = f"""
      <rect x="14" y="14" width="572" height="172" fill="url(#panel)"/>
      {''.join(chips)}
      <rect class="beam" x="0" y="40" width="70" height="96" fill="url(#beam)"/>
      <line class="beamline" x1="0" y1="40" x2="0" y2="136" stroke="{CYAN}" stroke-width="2" filter="url(#glow)"/>
      <g class="v1"><rect x="196" y="140" width="208" height="30" rx="15" fill="{GREEN}" fill-opacity=".15" stroke="{GREEN}"/>
        <text x="300" y="160" text-anchor="middle" class="lbl" fill="{GREEN}" style="fill:{GREEN}">✓ LIKELY AUTHENTIC</text></g>
      <g class="v2"><rect x="196" y="140" width="208" height="30" rx="15" fill="{AMBER}" fill-opacity=".15" stroke="{AMBER}"/>
        <text x="300" y="160" text-anchor="middle" class="lbl" style="fill:{AMBER}">⚠ LIKELY MISLEADING</text></g>
      <text x="30" y="38" class="lbl" style="fill:#64748b">MULTIMODAL ANALYSIS</text>"""
    tl_style = f"""
    .beam{{animation:sweep 3s ease-in-out infinite alternate}}
    .beamline{{animation:sweepl 3s ease-in-out infinite alternate}}
    @keyframes sweep{{from{{transform:translateX(-40px)}}to{{transform:translateX(540px)}}}}
    @keyframes sweepl{{from{{transform:translateX(30px)}}to{{transform:translateX(610px)}}}}
    .m rect{{animation:lit 3s ease-in-out infinite;animation-delay:inherit}}
    .m{{animation:none}}
    @keyframes lit{{0%,100%{{stroke-opacity:.3;fill:#0f172a}}20%{{stroke-opacity:1;fill:#0e2a3a}}40%{{stroke-opacity:.3;fill:#0f172a}}}}
    .v1{{animation:v 6s infinite}} .v2{{animation:v 6s -3s infinite}}
    @keyframes v{{0%,45%{{opacity:1}}50%,95%{{opacity:0}}100%{{opacity:1}}}}"""
    tl_vis = tl_vis.replace("<defs>", "")
    tl_beam = f'<defs><linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".35"/></linearGradient></defs>'
    card("project-truthlens.svg", "TruthLens", "AI-powered multimodal misinformation detection",
         ["Next.js", "Python", "PyTorch", "RAG"], CYAN, tl_beam + tl_vis, tl_style)

    # Jarvis: orb + rings + waveform
    bars = []
    n = 36
    for i in range(n):
        x = 60 + i * 13.5
        if 240 < x < 360:
            continue
        dl = round((math.sin(i * 1.7) + 1) * 0.6, 2)
        dur = round(0.7 + (i % 5) * 0.13, 2)
        bars.append(f'<rect x="{x:.1f}" y="70" width="6" height="60" rx="3" fill="url(#brand)" class="bar" style="animation-duration:{dur}s;animation-delay:-{dl}s"/>')
    jv_vis = f"""
      <rect x="14" y="14" width="572" height="172" fill="#070a14"/>
      {''.join(bars)}
      <circle cx="300" cy="100" r="34" fill="none" stroke="{VIOLET}" class="ring" style="animation-delay:0s"/>
      <circle cx="300" cy="100" r="34" fill="none" stroke="{CYAN}" class="ring" style="animation-delay:-1s"/>
      <circle cx="300" cy="100" r="34" fill="none" stroke="{PINK}" class="ring" style="animation-delay:-2s"/>
      <circle cx="300" cy="100" r="30" fill="url(#orb)" filter="url(#glow)" class="core"/>
      <text x="30" y="38" class="lbl" style="fill:#64748b">OFFLINE · LOCAL LLM</text>
      <text x="570" y="172" text-anchor="end" class="lbl" style="fill:{VIOLET}">listening<tspan class="dots">...</tspan></text>"""
    jv_defs = f'<defs><radialGradient id="orb"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></radialGradient></defs>'
    jv_style = """
    .bar{transform-box:fill-box;transform-origin:center;animation:eq 1s ease-in-out infinite alternate}
    @keyframes eq{from{transform:scaleY(.12)}to{transform:scaleY(1)}}
    .ring{transform-origin:300px 100px;animation:ripple 3s ease-out infinite;stroke-width:2}
    @keyframes ripple{from{transform:scale(1);opacity:.9}to{transform:scale(2.6);opacity:0}}
    .core{transform-origin:300px 100px;animation:breathe 2s ease-in-out infinite}
    @keyframes breathe{50%{transform:scale(1.12)}}
    .dots{animation:blink 1.2s steps(1) infinite}@keyframes blink{50%{opacity:0}}"""
    card("project-jarvis.svg", "Jarvis AI", "Offline personal AI assistant built on local LLMs",
         ["Python", "Mistral", "Whisper", "TTS"], VIOLET, jv_defs + jv_vis, jv_style)

    # Deepfake detection: face mesh + scan + confidence
    random.seed(3)
    pts = []
    for i in range(26):
        a = random.uniform(0, 2 * math.pi)
        rr = random.uniform(0.2, 0.95)
        pts.append((160 + math.cos(a) * 52 * rr, 100 + math.sin(a) * 66 * rr))
    landmarks = [(140, 86), (180, 86), (160, 108), (145, 128), (175, 128), (160, 132)]
    mesh = []
    allp = pts + landmarks
    for i, (x1, y1) in enumerate(allp):
        for (x2, y2) in allp[i + 1:]:
            if math.hypot(x1 - x2, y1 - y2) < 34:
                mesh.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>')
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.2"/>' for x, y in allp)
    frames = "".join(
        f'<rect x="{300 + i * 46}" y="44" width="38" height="38" rx="6" fill="#0f172a" stroke="{PINK}" stroke-opacity=".4" class="fr" style="animation-delay:{i * 0.3:.1f}s"/>'
        for i in range(6))
    df_vis = f"""
      <rect x="14" y="14" width="572" height="172" fill="#070a14"/>
      <ellipse cx="160" cy="100" rx="60" ry="74" fill="none" stroke="{PINK}" stroke-opacity=".5" stroke-dasharray="4 6"/>
      <g stroke="{PINK}" stroke-opacity=".35" stroke-width="1">{''.join(mesh)}</g>
      <g fill="{PINK}">{dots}</g>
      <path d="M92 30h18M92 30v18M228 30h-18M228 30v18M92 170h18M92 170v-18M228 170h-18M228 170v-18" stroke="{CYAN}" stroke-width="2.5" fill="none"/>
      <rect class="scanl" x="92" y="30" width="136" height="3" fill="{CYAN}" filter="url(#glow)"/>
      <text x="300" y="34" class="lbl" style="fill:#64748b">FRAME EXTRACTION</text>
      {frames}
      <text x="300" y="116" class="lbl" style="fill:#64748b">EfficientNet-B4 · CONFIDENCE</text>
      <rect x="300" y="128" width="260" height="14" rx="7" fill="#1e293b"/>
      <rect class="conf" x="300" y="128" width="260" height="14" rx="7" fill="url(#brand)"/>
      <text x="300" y="168" class="lbl" style="fill:{PINK}">MANIPULATION DETECTED</text>
      <text x="560" y="168" text-anchor="end" class="lbl" style="fill:#f8fafc">FAKE</text>"""
    df_style = """
    .scanl{animation:scanv 2.4s ease-in-out infinite alternate}
    @keyframes scanv{to{transform:translateY(137px)}}
    .conf{transform-box:fill-box;transform-origin:left;animation:fill 4s ease-out infinite}
    @keyframes fill{0%{transform:scaleX(0)}60%,90%{transform:scaleX(.96)}100%{transform:scaleX(.96);opacity:.4}}
    .fr{animation:frm 1.8s ease-in-out infinite}
    @keyframes frm{0%,100%{fill:#0f172a;stroke-opacity:.3}30%{fill:#3b0f2b;stroke-opacity:1}}"""
    card("project-deepfake.svg", "Deepfake Detection", "Deep learning system for manipulated facial media",
         ["PyTorch", "EfficientNet", "FaceForensics++"], PINK, df_vis, df_style)

    # AgentOps: live dashboard
    random.seed(11)
    ptsl = [(40 + i * 22, 150 - (40 + 30 * math.sin(i / 2.2) + random.uniform(-12, 12))) for i in range(13)]
    poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in ptsl)
    area = f"M{ptsl[0][0]:.0f} 166 L" + " L".join(f"{x:.0f} {y:.0f}" for x, y in ptsl) + f" L{ptsl[-1][0]:.0f} 166Z"
    agents = []
    states = [("planner", GREEN), ("retriever", GREEN), ("executor", AMBER), ("evaluator", GREEN)]
    for i, (nm, c) in enumerate(states):
        y = 50 + i * 30
        agents.append(f"""
      <rect x="352" y="{y - 16}" width="214" height="24" rx="6" fill="#0f172a"/>
      <circle cx="366" cy="{y - 4}" r="4.5" fill="{c}"><animate attributeName="opacity" values="1;.2;1" dur="{1.2 + i * 0.3:.1f}s" repeatCount="indefinite"/></circle>
      <text x="380" y="{y}" class="lbl">agent.{nm}</text>
      <rect x="514" y="{y - 9}" width="42" height="8" rx="4" fill="#1e293b"/>
      <rect x="514" y="{y - 9}" width="42" height="8" rx="4" fill="{c}" class="load" style="animation-delay:-{i * 0.7:.1f}s"/>""")
    ao_vis = f"""
      <rect x="14" y="14" width="572" height="172" fill="#070a14"/>
      <text x="30" y="38" class="lbl" style="fill:#64748b">TRACE LATENCY · ms</text>
      <g stroke="#ffffff" stroke-opacity=".05">{''.join(f'<line x1="36" x2="320" y1="{y}" y2="{y}"/>' for y in (70, 100, 130, 160))}</g>
      <path d="{area}" fill="{GREEN}" fill-opacity=".08"/>
      <polyline points="{poly}" fill="none" stroke="{GREEN}" stroke-width="2.5" stroke-linejoin="round" class="line"/>
      <circle r="5" fill="{GREEN}" filter="url(#glow)"><animateMotion dur="5s" repeatCount="indefinite" path="M{poly.replace(' ', ' L')}"/></circle>
      {''.join(agents)}
      <text x="352" y="176" class="lbl" style="fill:{GREEN}">● LIVE  <tspan style="fill:#94a3b8">traces · evals · cost</tspan></text>"""
    ao_style = """
    .line{stroke-dasharray:400;animation:draw 5s linear infinite}
    @keyframes draw{from{stroke-dashoffset:400}60%,100%{stroke-dashoffset:0}}
    .load{transform-box:fill-box;transform-origin:left;animation:ld 2.2s ease-in-out infinite alternate}
    @keyframes ld{from{transform:scaleX(.15)}to{transform:scaleX(1)}}"""
    card("project-agentops.svg", "AI AgentOps", "Operating AI agents reliably in production",
         ["Python", "LLMs", "Agents", "Observability"], GREEN, ao_vis, ao_style)


# ---------------------------------------------------------------- DSA traversal
def dsa():
    W, H = 1100, 300
    topics = ["Arrays", "Strings", "Linked Lists", "Stacks &amp; Queues", "Recursion", "Trees",
              "Graphs", "Sorting &amp; Searching", "Dynamic Programming", "System Design"]
    step = 0.7
    T = len(topics) * step + 1.5
    chips = []
    per_row = 5
    for i, t in enumerate(topics):
        r, c = divmod(i, per_row)
        w = 200
        x = 30 + c * (w + 12)
        y = 110 + r * 70
        a = i * step / T
        b = (i * step + 0.6) / T
        chips.append(f"""
    <g>
      <rect x="{x}" y="{y}" width="{w}" height="48" rx="12" fill="#0d1323" stroke="#334155">
        <animate attributeName="stroke" values="#334155;#334155;{CYAN};{VIOLET};{VIOLET}" keyTimes="0;{a:.3f};{b:.3f};{min(b + .05, .99):.3f};1" dur="{T}s" repeatCount="indefinite"/>
        <animate attributeName="fill" values="#0d1323;#0d1323;#0e2a3a;#151036;#151036" keyTimes="0;{a:.3f};{b:.3f};{min(b + .05, .99):.3f};1" dur="{T}s" repeatCount="indefinite"/>
      </rect>
      <text x="{x + 16}" y="{y + 30}" class="idx">{i:02d}</text>
      <text x="{x + 42}" y="{y + 30}" class="chip">{t}</text>
    </g>""")
    write("dsa.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Problem solving in C++: {', '.join(topics)}">
  <defs>{common_defs()}</defs>
  <style>
    .code{{font:600 20px {MONO};fill:#e2e8f0}}
    .chip{{font:600 14.5px {SANS};fill:#e2e8f0}}
    .idx{{font:600 13px {MONO};fill:#64748b}}
    .cur{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
    {REDUCED}
  </style>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#panel)" stroke="url(#brand)" stroke-opacity=".45"/>
  <text x="30" y="56" class="code"><tspan fill="{PINK}">while</tspan> (learning) {{ <tspan fill="{CYAN}">solve</tspan>(problem); <tspan fill="{VIOLET}">improve</tspan>(); }}<tspan class="cur" fill="{CYAN}">▍</tspan></text>
  <text x="{W - 30}" y="56" text-anchor="end" class="idx" style="font-size:14px">C++ · ALGORITHMS · DATA STRUCTURES</text>
  <rect x="30" y="76" width="0" height="3" rx="1.5" fill="url(#brand)">
    <animate attributeName="width" values="0;{W - 60}" dur="{T}s" repeatCount="indefinite"/>
  </rect>
  {''.join(chips)}
</svg>""")


# ---------------------------------------------------------------- DIVIDER + FOOTER
def divider():
    write("divider.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24">
  <defs>{common_defs()}
    <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <mask id="m"><rect width="1200" height="24" fill="url(#fade)"/></mask>
  </defs>
  <style>.c{{animation:run 4s ease-in-out infinite alternate}}@keyframes run{{from{{transform:translateX(-500px)}}to{{transform:translateX(500px)}}}}{REDUCED}</style>
  <g mask="url(#m)">
    <rect x="0" y="11" width="1200" height="2" fill="url(#brand)" opacity=".35"/>
    <g class="c"><rect x="560" y="10" width="80" height="4" rx="2" fill="url(#brand)" filter="url(#glow)"/></g>
  </g>
</svg>""")


def footer():
    W, H = 1200, 200

    def wave(amp, length, y, n=6):
        d = f"M0 {y}"
        for i in range(n * 2):
            x0 = i * length / 2
            d += f" Q{x0 + length / 4} {y - amp if i % 2 == 0 else y + amp} {x0 + length / 2} {y}"
        return d + f" V{H} H0Z"

    write("footer.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Build. Learn. Improve.">
  <defs>{common_defs()}<clipPath id="f"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>
  <style>
    .w1{{animation:wv 9s linear infinite}} .w2{{animation:wv 13s linear infinite reverse}} .w3{{animation:wv 17s linear infinite}}
    @keyframes wv{{to{{transform:translateX(-400px)}}}}
    .m{{font:800 40px {SANS};fill:url(#brand);letter-spacing:4px}}
    .s{{font:500 15px {MONO};fill:#94a3b8;letter-spacing:2px}}
    {REDUCED}
  </style>
  <g clip-path="url(#f)">
    <rect width="{W}" height="{H}" fill="#070b16"/>
    <path class="w3" d="{wave(14, 400, 130, 5)}" fill="{PINK}" opacity=".07"/>
    <path class="w2" d="{wave(18, 400, 145, 5)}" fill="{VIOLET}" opacity=".09"/>
    <path class="w1" d="{wave(12, 400, 160, 5)}" fill="{CYAN}" opacity=".10"/>
    <text x="600" y="82" text-anchor="middle" class="m">BUILD · LEARN · IMPROVE</text>
    <text x="600" y="114" text-anchor="middle" class="s">thanks for stopping by — let's build something together</text>
  </g>
</svg>""")


hero(); terminal(); architecture(); projects(); dsa(); divider(); footer()
