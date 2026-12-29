"""Draws every picture in the profile README, in the style of sammo.vercel.app.

    python3 assets/make.py FONTS

FONTS is a folder holding display.ttf, sans.ttf, sans-bold.ttf and mono.ttf (Bricolage Grotesque 800,
IBM Plex Sans 450 and 600, IBM Plex Mono 500). Needs fontTools and HarfBuzz's hb-shape.
Text becomes outlines because GitHub won't load a font inside a picture.
"""
import functools, json, math, pathlib, random, subprocess, sys
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE, FONTS = pathlib.Path(__file__).parent, pathlib.Path(sys.argv[1])
INK, WHITE = "#15120F", "#FFFFFF"
SUN, PINK, MINT, SKY, CORAL, CREAM = "#FFD02F", "#FFB0CF", "#8FE3C0", "#A9C8FF", "#FF7A5C", "#FFF4DE"
BLUE, MUTED = "#2B3FF2", "#443E37"
BEADS = [BLUE, "#FF5B35", WHITE, "#FF8FBF", BLUE, INK, "#FF5B35", "#3CCB97"]
n1 = lambda v: f"{v:.1f}".rstrip("0").rstrip(".").replace("-0", "0") if abs(v) < 0.05 else f"{v:.1f}".rstrip("0").rstrip(".")


# ---------- text ----------
@functools.cache
def font(name):
    f = TTFont(FONTS / f"{name}.ttf")
    return f, f.getGlyphSet()

@functools.cache
def shape(name, text):
    out = subprocess.run(["hb-shape", "--output-format=json", str(FONTS / f"{name}.ttf"), text], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)

def width(name, text, size, track=0):
    return sum(g["ax"] for g in shape(name, text)) * size / 1000 + track * len(text)

def outline(name, text, size, x, y, track=0):
    glyphs, k, d = font(name)[1], size / 1000, []
    for g in shape(name, text):
        pen = SVGPathPen(glyphs, ntos=n1)
        glyphs[g["g"]].draw(TransformPen(pen, (k, 0, 0, -k, x + g["dx"] * k, y - g["dy"] * k)))
        d.append(pen.getCommands()); x += g["ax"] * k + track
    return "".join(d)

def wrap(name, text, size, limit):
    lines = [""]
    for word in text.split():
        trial = f"{lines[-1]} {word}".strip()
        if width(name, trial, size) > limit and lines[-1]: lines.append(word)
        else: lines[-1] = trial
    return lines

def svg(path, w, h, label, body):
    path = HERE / path; path.parent.mkdir(exist_ok=True)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">{body}</svg>\n')

def panel(w, h, fill, r=20, drop=6, line=3):
    a = line / 2
    box = f'width="{n1(w - drop - line)}" height="{n1(h - drop - line)}" rx="{r}"'
    return f'<rect x="{a + drop}" y="{a + drop}" {box} fill="{INK}" stroke="{INK}" stroke-width="{line}"/><rect x="{a}" y="{a}" {box} fill="{fill}" stroke="{INK}" stroke-width="{line}"/>'


# ---------- the toy ----------
def shades():
    out = ""
    for i, c in enumerate(dict.fromkeys(BEADS)):
        dark = {INK: "#000", WHITE: "#BDB6AA"}.get(c) or "#" + "".join(f"{int(int(c[j:j+2], 16) * .62):02x}" for j in (1, 3, 5))
        shine = "#6b645c" if c == INK else "#fff"
        out += f'<radialGradient id="b{i}" cx=".36" cy=".28" r=".8"><stop offset="0" stop-color="{shine}"/><stop offset=".22" stop-color="{c}"/><stop offset=".62" stop-color="{c}"/><stop offset="1" stop-color="{dark}"/></radialGradient>'
    return f"<defs>{out}</defs>"

def bead(i): return list(dict.fromkeys(BEADS)).index(BEADS[(i * 7 + (i >> 3)) % len(BEADS)])

def project(p, yaw, pitch, cx, cy, unit, depth=9):
    x, y, z = p
    x, z = x * math.cos(yaw) + z * math.sin(yaw), z * math.cos(yaw) - x * math.sin(yaw)
    y, z = y * math.cos(pitch) - z * math.sin(pitch), y * math.sin(pitch) + z * math.cos(pitch)
    k = depth / (depth - z)
    return cx + x * k * unit, cy - y * k * unit, k, z

def drawing(strokes, n, cx, cy, unit, r):
    """One of the website's line drawings, filled with n evenly spaced beads."""
    parts = [(a, b, math.dist(a, b)) for s in strokes for a, b in zip(s, s[1:])]
    total, beads = sum(p[2] for p in parts), []
    for i in range(n):
        s = (i + .5) / n * total
        for a, b, length in parts:
            if s <= length: break
            s -= length
        t = min(s / length, 1)
        beads.append((*project((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 0), .2, .1, cx, cy, unit), i))
    return "".join(f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(r * k)}" fill="url(#b{bead(i)})"/>' for x, y, k, _, i in sorted(beads, key=lambda b: b[3]))

def arc(cx, cy, rx, ry, a=0, b=2):
    return [(cx + math.cos(math.pi * (a + (b - a) * i / 32)) * rx, cy + math.sin(math.pi * (a + (b - a) * i / 32)) * ry) for i in range(33)]
def box(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]

def hub(cx, cy):
    spots = [(-40, -30, 14, 1), (42, -26, 14, 3), (2, 44, 14, 4), (0, 0, 21, 0)]
    rods = "".join(f'<path d="M{cx} {cy}l{x} {y}"/>' for x, y, _, _ in spots[:3])
    return f'<g stroke="{INK}" stroke-width="5">{rods}</g>' + "".join(f'<circle cx="{cx + x}" cy="{cy + y}" r="{r}" fill="url(#b{b})"/>' for x, y, r, b in spots)

# From lib/formations.ts on the website.
SHAPES = {
    "pages": [box(-1.9, -2.2, 1, 1.5), [(-1, 1.5), (-1, 2.3), (1.9, 2.3), (1.9, -1.4), (1, -1.4)], [(-1.2, .6), (.3, .6)], [(-1.2, -.3), (.3, -.3)], [(-1.2, -1.2), (-.3, -1.2)]],
    "bubble": [[(-.9, -.9), (-1.5, -2), (.1, -.9), (2.3, -.9), (2.3, 1.8), (-2.3, 1.8), (-2.3, -.9), (-.9, -.9)], [(-1.4, .45), (-1, .45)], [(-.2, .45), (.2, .45)], [(1, .45), (1.4, .45)]],
    "bars": [box(-2.2, -2, -1.2, -.6), box(-.5, -2, .5, .6), box(1.2, -2, 2.2, 2)],
    "coin": [arc(0, 0, 2.2, 2.2), arc(0, .5, .75, .5, .25, 1.5), arc(0, -.5, .75, .5, -.75, .5), [(0, 1.4), (0, -1.4)]],
    "lock": [box(-1.7, -2.1, 1.7, .4), arc(0, .4, 1.1, 1.7, 0, 1), [(0, -.5), (0, -1.2)]],
    "rack": [box(-1.6, -2.3, 1.6, 2.3), [(-1.6, .77), (1.6, .77)], [(-1.6, -.77), (1.6, -.77)], [(.4, 1.5), (.9, 1.5)], [(.4, 0), (.9, 0)], [(.4, -1.5), (.9, -1.5)]],
    "clock": [arc(0, 0, 2.2, 2.2), [(0, 1.4), (0, 0), (1, -.6)]],
    "chain": [arc(-1.1, 0, 1.4, .95), arc(1.1, 0, 1.4, .95)],
    "arrow": [[(-2.4, 0), (2.3, 0)], [(.8, 1.6), (2.4, 0), (.8, -1.6)]],
    "cap": [[(-2.6, .6), (0, 1.7), (2.6, .6), (0, -.5), (-2.6, .6)], [(-1.4, .1), (-1.4, -1.2), (0, -1.7), (1.4, -1.2), (1.4, .1)], [(2.6, .6), (2.6, -1.2)]],
}


# ---------- pictures ----------
def header():
    """The website's opening: a system that is built, comes apart and is built again. It stops after two rounds."""
    W, H, cx, cy, unit, keys, secs = 900, 400, 700, 194, 62, 60, 12
    rnd, side = random.Random(11), 3
    home = [((i % 3 - 1) * 1.45, (i // 3 % 3 - 1) * 1.45, (i // 9 - 1) * 1.45) for i in range(27)]
    rods = [(i, j) for i in range(27) for j in (i + 1, i + 3, i + 9) if j < 27 and ((j == i + 1 and i % 3 < 2) or (j == i + 3 and i // 3 % 3 < 2) or j == i + 9)]
    push = []
    for x, y, z in home:
        d = math.dist((x, y, z), (0, 0, 0)) or 1
        push.append([c / d * rnd.uniform(.9, 2.1) + rnd.uniform(-.7, .7) for c in (x, y, z)])
    delay = [rnd.uniform(0, .07) for _ in home]
    ease = lambda t: (t := min(max(t, 0), 1)) * t * (3 - 2 * t)
    BREAK, HEAL = .36, .56
    def out(i, t):  # how far bead i is from home: 0 built, 1 scattered
        if t < BREAK: return 0
        if t < HEAL: return 1 - (1 - min((t - BREAK) / .09, 1)) ** 3
        return 1 - ease((t - HEAL - delay[i]) / .17)
    frames = []
    for f in range(keys + 1):
        t = f / keys; yaw, row = .62 + .3 * math.sin(2 * math.pi * t), []
        for i, p in enumerate(home):
            k = out(i, t); fall = -1.1 * k * max(0, min((t - BREAK) / .3, 1))
            row.append(project((p[0] + push[i][0] * k, p[1] + push[i][1] * k + fall, p[2] + push[i][2] * k), yaw, .42, cx, cy, unit))
        frames.append(row)
    move = lambda name, vals: f'<animate attributeName="{name}" dur="{secs}s" repeatCount="2" values="{";".join(vals)}"/>'
    whole = lambda i, j, t: out(i, t) < .02 and out(j, t) < .02
    def toy(live):
        items, first = [], frames[0]
        for a, b in rods:
            s = f'<line x1="{n1(first[a][0])}" y1="{n1(first[a][1])}" x2="{n1(first[b][0])}" y2="{n1(first[b][1])}"'
            if live:
                s += ">" + "".join(move(nm, [n1(fr[q][c]) for fr in frames]) for nm, q, c in (("x1", a, 0), ("y1", a, 1), ("x2", b, 0), ("y2", b, 1)))
                s += move("opacity", ["1" if whole(a, b, f / keys) else "0" for f in range(keys + 1)]).replace("<animate ", '<animate calcMode="discrete" ', 1) + "</line>"
            else: s += "/>"
            items.append((min(first[a][3], first[b][3]) - .1, s))
        for i in range(27):
            x, y, k, z = first[i]
            s = f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(17 * k)}" fill="url(#b{bead(i)})"'
            if live: s += ">" + "".join(move(nm, v) for nm, v in (("cx", [n1(fr[i][0]) for fr in frames]), ("cy", [n1(fr[i][1]) for fr in frames]), ("r", [n1(17 * fr[i][2]) for fr in frames]))) + "</circle>"
            else: s += "/>"
            items.append((z, s))
        return f'<g stroke="{INK}" stroke-width="4" stroke-linecap="round">' + "".join(s if s.startswith("<line") else s.replace("<circle", '<circle stroke="none"', 1) for _, s in sorted(items, key=lambda q: q[0])) + "</g>"
    def words(live):
        d, x, y, size = outline("display", "I build systems.", 66, 44, 152, -1.6) + outline("display", "Then I try to", 66, 44, 222, -1.6), 44, 292, 66
        s = f'<path d="{d}" fill="{INK}"/>'
        for ch, turn, dy in zip("break", (-8, 7, -5, 9, -14), (0, 5, 1, 7, 3)):
            w = width("display", ch, size, -1.6)
            glyph = f'<path d="{outline("display", ch, size, -w / 2, 22)}" fill="{INK}" transform="rotate({turn})"/>'
            drop = [0 if t < BREAK else 13 * math.sin(math.pi * min((t - BREAK) / .22, 1)) * (1 + abs(turn) / 20) for t in (f / keys for f in range(keys + 1))]
            hop = f'<animateTransform attributeName="transform" type="translate" additive="sum" dur="{secs}s" repeatCount="2" values="{";".join("0 " + n1(v) for v in drop)}"/>' if live else ""
            s += f'<g transform="translate({n1(x + w / 2)} {n1(y - 22 + dy)})">{hop}{glyph}</g>'; x += w
        return s + f'<path d="{outline("display", "them.", size, x + 14, y, -1.6)}" fill="{INK}"/>'
    name = f'<path d="{outline("display", "Nazmus Salehin Sammo", 25, 46, 78)}" fill="{INK}"/>'
    foot = f'<path d="{outline("sans-bold", "IT Manager and AI Engineer in Melbourne", 21, 46, 345)}" fill="{INK}"/>'
    css = "<style>.still{display:none}@media (prefers-reduced-motion:reduce){.live{display:none}.still{display:inline}}</style>"
    clip = f'<clipPath id="c"><rect x="3" y="3" width="{W - 13}" height="{H - 13}" rx="26"/></clipPath>'
    body = css + shades() + clip + panel(W, H, SUN, 28, 8, 4) + '<g clip-path="url(#c)">'
    body += f'<g class="live">{toy(True)}</g><g class="still">{toy(False)}</g></g>' + name
    svg("header.svg", W, H, "I build systems. Then I try to break them.", body + f'<g class="live">{words(True)}</g><g class="still">{words(False)}</g>' + foot)

CARDS = [
    ("student-systems", SUN, "hub", "Monitoring live", "Connecting student records, Moodle and Microsoft 365", "It's built to record every change before sending it and hold anything uncertain for a person. So far only the hourly read-only check is live.", "Python, Microsoft Graph"),
    ("document-pipeline", PINK, "pages", "Delivered", "Document extraction that knows when to ask", "It sorts PDFs, pulls out the fields and sends uncertain files to a reviewer. Files needing no manual review rose from 60% to 90%.", "Azure AI Document Intelligence"),
    ("tilt", SKY, "bubble", "Live", "Tilt, a student lead platform on Azure", "Students ask questions, advisors answer and an AI assistant passes complaints and refunds to a person. I was the only developer.", ".NET 9, Next.js, Terraform"),
    ("crm", MINT, "bars", "In production", "A CRM that replaced a firm's spreadsheets", "Built with one other engineer. I did the commission engine, the document readers, most of the front end and the AWS hosting.", ".NET, Next.js, AWS"),
    ("invoice-checker", CORAL, "coin", "Demo", "An invoice checker where the AI can't approve", "An agent gathers the order, the delivery record and the policy. Ordinary code makes the decision. All the data is invented.", "Microsoft Foundry, MCP"),
    ("pqcanary", CREAM, "lock", "Prototype", "pqcanary, which finds cryptography at risk", "It checks code, servers and DNS for cryptography a quantum computer could break, then gives a letter grade. It isn't released yet.", "Python, CycloneDX"),
]
# The last item is where the paper is or will be. Findings come from the papers or their pages on the website.
RESEARCH = [
    ("slow-signatures", CORAL, "rack", "Published", "Forcing a server to use its slowest signature", "It took up to 14,272 times the processor work of a common one. We attacked our own test server and built a filter that stopped every slow request.", "Electronics, July 2026"),
    ("quantum-comparison", SKY, "bars", "Published", "Quantum against ordinary AI, compared fairly", "Matching the two models by size wasn't enough. The same small correction to both removed 61% to 76% of the gap between them.", "Electronics, October 2026"),
    ("agent-collusion", PINK, "bubble", "Accepted", "Would a monitor notice AI agents colluding?", "In one benchmark, the records match a monitor that never saw the final replies. In another, agents could write where the judge can't see.", "AISC, February 2027"),
    ("tls-promises", SUN, "lock", "Accepted", "When should a client drop a security promise?", "Only once the opening handshake completes. Even then, two overlapping connections could wipe out the newest promise in our tests.", "ICETE, February 2027"),
    ("tls-gateways", MINT, "arrow", "Accepted", "When only half of a connection is post-quantum", "A scanner found the new encryption at both ends of a gateway, yet every restricted request broke the rule. Our audit tracks each one.", "ICETE, February 2027"),
    ("instant-payments", CREAM, "clock", "Preprint", "Can Australia's instant payments go post-quantum?", "We simulated 80 million. Six of seven new signature setups fit easily inside the two-second limit. The other couldn't keep up at a big bank.", "arXiv, May 2026"),
    ("bitcoin", SUN, "chain", "Preprint", "Moving Bitcoin to post-quantum signatures", "I set out six stages and what to check before each one. On a private test chain, a weak rule let coins move where nobody could spend them.", "arXiv, December 2026"),
    ("thesis", SKY, "cap", "In progress", "My master's thesis on post-quantum TLS", "What it costs to run old and new credentials together, how it can go wrong and what can be proven. Findings follow once it's examined.", "Due in 2027"),
]
def cards(folder, rows):
    W, H = 410, 272
    for file, fill, form, status, title, text, stack in rows:
        pw = width("mono", status, 13) + 24
        d = outline("mono", status, 13, 36, 45); y = 100
        lines = wrap("display", title, 24, 250)
        assert len(lines) <= 3, (title, lines)
        y = 91
        for ln in lines: d += outline("display", ln, 24, 24, y, -.3); y += 26
        y = max(y + 3, 175)
        body = wrap("sans", text, 15.5, W - 60)
        assert len(body) <= 4, (text, body)
        for ln in body: d += outline("sans", ln, 15.5, 24, y); y += 21
        assert y <= 240, (title, y)
        d += outline("sans-bold", stack, 14, 24, 246)
        pill = f'<rect x="24" y="26" width="{n1(pw)}" height="28" rx="14" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>'
        svg(f"{folder}/{file}.svg", W, H, title.replace("&", "&amp;"), shades() + panel(W, H, fill) + pill + (hub(338, 88) if form == "hub" else drawing(SHAPES[form], 46, 336, 88, 22, 6)) + f'<path d="{d}" fill="{INK}"/>')

ROWS = [("AWS Graviton3", 14272), ("Apple M3 Max", 12255), ("Intel Ice Lake", 4389), ("Intel Cascade Lake", 4165), ("AMD EPYC Milan", 3904)]
def chart():
    W, H, left, full = 640, 372, 218, 262
    d = outline("display", "One slow signature costs a server", 25, 28, 52, -.3) + outline("display", "as much as thousands of fast ones", 25, 28, 82, -.3)
    bars, y = "", 112
    for name, v in ROWS:
        d += outline("sans-bold", name, 18, 28, y + 20); w = v / ROWS[0][1] * full
        bars += f'<path d="M{left} {y}h{n1(w - 5)}q5 0 5 5v18q0 5-5 5h-{n1(w - 5)}z" fill="{BLUE}"/>'
        d += outline("mono", f"{v:,} times", 17, left + w + 10, y + 20); y += 40
    note = "Work to make one SLH-DSA-SHA2-128s signature against one ECDSA P-256 signature on the same machine. Median signing time, Table A1 of the paper."
    small = "".join(outline("sans", ln, 15, 28, 330 + 20 * i) for i, ln in enumerate(wrap("sans", note, 15, W - 70)))
    svg("signatures.svg", W, H, "; ".join(f"{n}, {v:,} times" for n, v in ROWS), panel(W, H, WHITE) + bars + f'<path d="{d}" fill="{INK}"/><path d="{small}" fill="{MUTED}"/>')

BUTTONS = [("website", "See my website", SUN, INK), ("linkedin", "LinkedIn", WHITE, INK), ("email", "Email me", CORAL, INK)]
CHIPS = {  # the same tools and groups as the website's home page
    PINK: ["Microsoft 365", "Entra ID", "Microsoft Graph", "Intune", "PowerShell", "Jira Service Management"],
    SUN: ["Microsoft Foundry", "Azure OpenAI", "Azure AI Search", "Document Intelligence", "MCP", "RAG"],
    MINT: ["Python", "TypeScript", ".NET 9", "Next.js", "PostgreSQL"],
    SKY: ["Azure", "AWS", "Terraform", "Docker", "Cloudflare"],
    CORAL: ["Post-quantum cryptography", "Tamarin"],
    CREAM: ["AI-500 Multi-Agent AI Solutions Expert", "AZ-305 Azure Solutions Architect Expert", "AB-100 Agentic AI Business Solutions Architect", "AI-103 AI Apps and Agents Developer Associate", "AZ-104 Azure Administrator Associate", "CCNA Cisco Certified Network Associate"],
}
slug = lambda t: "".join(c if c.isalnum() else "-" for c in t.lower().replace(".net", "dotnet")).strip("-")
def pills():
    for file, text, fill, ink in BUTTONS:
        w = round(width("display", text, 18) + 46)
        svg(f"{file}.svg", w, 48, text, panel(w, 48, fill, 21, 4, 2.5) + f'<path d="{outline("display", text, 18, 21, 28.5)}" fill="{ink}"/>')
    for fill, names in CHIPS.items():
        for text in names:
            w = round(width("sans-bold", text, 14.5) + 28)
            svg(f"chips/{slug(text)}.svg", w, 34, text, panel(w, 34, fill, 14.5, 2.5, 2) + f'<path d="{outline("sans-bold", text, 14.5, 12.75, 20.8)}" fill="{INK}"/>')

if __name__ == "__main__":
    header(); cards("cards", CARDS); cards("research", RESEARCH); chart(); pills()
    files = sorted(HERE.rglob("*.svg")); print(len(files), "pictures,", sum(f.stat().st_size for f in files) // 1024, "KB")
