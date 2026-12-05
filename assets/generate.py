#!/usr/bin/env python3
"""
Generates the animated SVG graphics used in this profile README:
  assets/banner-{dark,light}.svg      animated hero banner
  assets/stats-{dark,light}.svg       "at a glance" strip
  assets/cards/<id>-{dark,light}.svg  project cards
Run:  python3 assets/generate.py      (standard library only)

SVGs shown through <img> can't load web fonts or scripts, so everything uses
system fonts and CSS/SMIL animation. Motion turns off for reduced-motion users.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
(OUT / "cards").mkdir(exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg1="#0b1020", bg2="#140d2e", panel="#0f1629", panel2="#151d36", ink="#eef2ff", muted="#9aa6c4",
                 line="#26304d", blob1="#4c63ff", blob2="#9b5cff", blob3="#f5a524", a1="#8b9fff", a2="#c3a4ff", a3="#f5a524",
                 pill="#1b2442", pillInk="#c9d3ff", grid="#ffffff", gridOp=".045", glowOp=".55"),
    "light": dict(bg1="#f7f8ff", bg2="#eef0ff", panel="#ffffff", panel2="#f4f6ff", ink="#0d1426", muted="#55607a",
                  line="#dfe4f3", blob1="#6d83ff", blob2="#b08cff", blob3="#ffc15e", a1="#2747d0", a2="#7c3aed", a3="#c26a00",
                  pill="#eef1ff", pillInk="#2b3fae", grid="#1b2a6b", gridOp=".05", glowOp=".35"),
}

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(cur)
    return lines


def grad_defs(t, uid):
    return f"""
  <linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t['a1']}"/><stop offset=".55" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-0.25 0; 0.25 0; -0.25 0" dur="9s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="b{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t['a1']}"/><stop offset=".5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/>
  </linearGradient>
  <filter id="blur{uid}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="46"/></filter>
  <pattern id="grid{uid}" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{t['grid']}" stroke-opacity="{t['gridOp']}"/></pattern>"""


# ───────────────────────────── Banner ─────────────────────────────
def banner(mode):
    t = THEMES[mode]
    W, H = 1200, 360
    phrases = ["I build payments products", "I ship free tools people actually use", "I back decisions with public RBI &amp; NPCI data"]
    phr = "\n".join(
        f'<text class="phr p{i}" x="72" y="262" font-family="{MONO}" font-size="21" font-weight="600" fill="{t["ink"]}">'
        f'<tspan fill="{t["a1"]}">›</tspan> {p}</text>'
        for i, p in enumerate(phrases)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Abhinav Kumar Tarkar — Payments and Cards Product, builder of free tools">
<defs>{grad_defs(t, "B")}
  <linearGradient id="card" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#2747d0"/><stop offset=".55" stop-color="#6d28d9"/><stop offset="1" stop-color="#b45309"/>
  </linearGradient>
  <linearGradient id="chip" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fde68a"/><stop offset="1" stop-color="#d97706"/></linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <clipPath id="cardclip"><rect x="0" y="0" width="330" height="208" rx="22"/></clipPath>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
</defs>
<style>
  .blob{{animation:drift 14s ease-in-out infinite alternate; transform-box:fill-box; transform-origin:center}}
  .b2{{animation-duration:18s; animation-delay:-4s}} .b3{{animation-duration:22s; animation-delay:-8s}}
  @keyframes drift{{0%{{transform:translate(0,0) scale(1)}}100%{{transform:translate(60px,-30px) scale(1.18)}}}}
  .phr{{animation:cycle 9s infinite both}} .p1,.p2{{opacity:0}} .p1{{animation-delay:3s}} .p2{{animation-delay:6s}}
  @keyframes cycle{{0%{{opacity:0; transform:translateY(8px)}}4%,30%{{opacity:1; transform:none}}34%,100%{{opacity:0; transform:translateY(-8px)}}}}
  /* static renderers ignore animations: phrase 0 shows, 1 and 2 stay hidden */
  .float{{animation:float 6s ease-in-out infinite}} @keyframes float{{50%{{transform:translateY(-10px)}}}}
  .f2{{animation-duration:7s; animation-delay:-2s}} .f3{{animation-duration:8s; animation-delay:-4s}}
  .shine{{animation:shine 4.5s ease-in-out infinite}} @keyframes shine{{0%{{transform:translateX(-360px)}}60%,100%{{transform:translateX(380px)}}}}
  .caret{{animation:blink 1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
  {REDUCED}
</style>
<rect width="{W}" height="{H}" rx="24" fill="url(#bg)"/>
<g opacity="{t['glowOp']}" filter="url(#blurB)">
  <circle class="blob" cx="180" cy="80" r="140" fill="{t['blob1']}"/>
  <circle class="blob b2" cx="1000" cy="90" r="150" fill="{t['blob2']}"/>
  <circle class="blob b3" cx="760" cy="330" r="120" fill="{t['blob3']}"/>
</g>
<rect width="{W}" height="{H}" rx="24" fill="url(#gridB)"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="{t['line']}"/>

<g class="in d1"><rect x="72" y="62" width="300" height="34" rx="17" fill="{t['pill']}"/>
  <circle cx="92" cy="79" r="5" fill="#22c55e"><animate attributeName="r" values="5;7;5" dur="2s" repeatCount="indefinite"/></circle>
  <text x="106" y="84" font-family="{MONO}" font-size="14" font-weight="600" fill="{t['pillInk']}">Open to PA · APM · Product Ops</text></g>
<text class="in d2" x="70" y="160" font-family="{SANS}" font-size="56" font-weight="800" letter-spacing="-1.5" fill="url(#gB)">Abhinav Kumar Tarkar</text>
<text class="in d3" x="72" y="204" font-family="{SANS}" font-size="23" font-weight="600" fill="{t['ink']}">Payments &amp; Cards Product <tspan fill="{t['muted']}">·</tspan> Builder of free tools</text>
<g class="in d4">{phr}</g>
<text class="in d4" x="72" y="306" font-family="{SANS}" font-size="16" fill="{t['muted']}">Ex-Axis Bank credit-card operations · 500+ customer conversations/month · Noida, India</text>

<!-- the credit card: the theme of the whole portfolio -->
<g transform="translate(810 70) rotate(-8 165 104)"><g class="float">
  <rect x="6" y="14" width="330" height="208" rx="22" fill="#000" opacity=".25" filter="url(#blurB)"/>
  <g clip-path="url(#cardclip)">
    <rect width="330" height="208" rx="22" fill="url(#card)"/>
    <circle cx="300" cy="10" r="120" fill="#fff" opacity=".08"/><circle cx="20" cy="220" r="110" fill="#fff" opacity=".06"/>
    <rect class="shine" x="0" y="-40" width="120" height="300" fill="url(#shine)" transform="skewX(-20)"/>
  </g>
  <rect x="26" y="66" width="46" height="36" rx="7" fill="url(#chip)"/>
  <path d="M26 84h46M49 66v36" stroke="#92400e" stroke-opacity=".5"/>
  <g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"><path d="M92 72a16 16 0 0 1 0 24"/><path d="M101 66a26 26 0 0 1 0 36"/><path d="M110 60a36 36 0 0 1 0 48"/></g>
  <text x="26" y="40" font-family="{SANS}" font-size="16" font-weight="800" fill="#fff" letter-spacing="2">PRODUCT</text>
  <text x="26" y="146" font-family="{MONO}" font-size="21" fill="#fff" letter-spacing="3">•••• •••• •••• 2026</text>
  <text x="26" y="184" font-family="{SANS}" font-size="13" font-weight="700" fill="#fff" opacity=".9" letter-spacing="1.5">ABHINAV TARKAR</text>
  <text x="230" y="184" font-family="{MONO}" font-size="12" fill="#fff" opacity=".8">NEXT · PM</text>
  <circle cx="276" cy="40" r="16" fill="#ef4444" opacity=".9"/><circle cx="296" cy="40" r="16" fill="#f59e0b" opacity=".9"/>
</g></g>
<g class="float f2"><rect x="760" y="56" width="92" height="34" rx="17" fill="{t['panel']}" stroke="{t['line']}"/><text x="806" y="78" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['a1']}">UPI ⚡</text></g>
<g class="float f3"><rect x="1050" y="262" width="118" height="34" rx="17" fill="{t['panel']}" stroke="{t['line']}"/><text x="1109" y="284" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['a3']}">₹0 hosting</text></g>
<g class="float"><rect x="1056" y="160" width="112" height="34" rx="17" fill="{t['panel']}" stroke="{t['line']}"/><text x="1112" y="182" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{t['a2']}">RBI data</text></g>
</svg>
"""


# ───────────────────────────── Stats strip ─────────────────────────────
STATS = [
    ("5", "products shipped", "4 open source"),
    ("98", "automated tests", "across my products"),
    ("3", "payments projects", "on RBI &amp; NPCI data"),
    ("₹0", "hosting &amp; API bills", "free tiers only"),
]


def stats(mode):
    t = THEMES[mode]
    W, H, gap = 1200, 150, 16
    tw = (W - gap * 3) / 4
    tiles = []
    for i, (big, label, sub) in enumerate(STATS):
        x = i * (tw + gap)
        tiles.append(f"""<g class="in" style="animation-delay:{.12*i:.2f}s">
  <rect x="{x+.5:.1f}" y=".5" width="{tw-1:.1f}" height="{H-1}" rx="20" fill="{t['panel']}" stroke="{t['line']}"/>
  <rect class="bar" x="{x+20:.1f}" y="22" width="36" height="4" rx="2" fill="url(#bS)" style="animation-delay:{-.7*i:.1f}s"/>
  <text x="{x+20:.1f}" y="88" font-family="{SANS}" font-size="50" font-weight="800" letter-spacing="-1.5" fill="url(#gS)">{big}</text>
  <text x="{x+20:.1f}" y="116" font-family="{SANS}" font-size="17" font-weight="600" fill="{t['ink']}">{label}</text>
  <text x="{x+20:.1f}" y="136" font-family="{SANS}" font-size="13.5" fill="{t['muted']}">{sub}</text>
</g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="5 products shipped, 98 automated tests, 3 payments projects, 0 rupees in hosting and API bills">
<defs>{grad_defs(t, "S")}</defs>
<style>.bar{{animation:grow 3.5s ease-in-out infinite alternate; transform-box:fill-box; transform-origin:left}} @keyframes grow{{from{{transform:scaleX(.55)}}to{{transform:scaleX(1.6)}}}} {REDUCED}</style>
{''.join(tiles)}
</svg>
"""


# ───────────────────────────── Project cards ─────────────────────────────
PROJECTS = [
    # id, monogram, title, status, tagline, tags, stat, stat label, wide?
    ("expert-copilot", "EC", "Expert Copilot", "LIVE APP", "Lets a $15-an-hour operator audit GST invoices, rental agreements and insurance claims like an expert. Every rule: PASS, WARNING or FAIL, with the exact line cited.",
     ["Next.js", "Rule engine", "Free AI fallback", "17 tests"], "16", "GST &amp; MSME rules / invoice", True),
    ("openflow", "OF", "OpenFlow", "OPEN SOURCE · MIT", "Voice typing for any app: hold a key, speak, and clean text appears at your cursor. Self-hosted, no paid APIs.",
     ["Python", "Whisper", "vLLM"], "200", "concurrent speakers tested", False),
    ("munshi-crm", "MC", "Munshi CRM", "OPEN SOURCE · MIT", "Turns every website signup into a lead, follows up automatically and tracks deals to the end.",
     ["Node.js", "SQLite", "0 deps"], "26", "automated tests", False),
    ("openpage-studio", "OP", "OpenPage Studio", "OPEN SOURCE · MIT", "A free website builder with no paywall: click-to-edit sections, free AI writing help, export anywhere.",
     ["JavaScript", "Free AI", "No account"], "10", "responsive sections", False),
    ("gifkeep", "GK", "GIF Keep", "OPEN SOURCE · GPL-3.0", "Turn X videos into GIFs right in your browser, keep a library and send them from any chat.",
     ["PWA", "FFmpeg.wasm", "No backend"], "₹0", "for 100,000 users", False),
    ("card-pulse", "CP", "Card Pulse", "PAYMENTS PRODUCT", "Banks issue cards faster than people use them: cards +7.4%, spend per card −5%. A 90-day activation plan.",
     ["RBI data", "Python", "Discovery plan"], "+7.4%", "cards outstanding, 2026", False),
    ("upi-credit", "UC", "UPI × Credit", "PAYMENTS PRODUCT", "UPI hit 25.47 bn transactions a month. Where should a premium card issuer meet small-ticket spending?",
     ["NPCI data", "Strategy", "Fake-door test"], "25.47bn", "UPI txns, Oct 2026", False),
    ("complaint-radar", "CR", "Complaint Radar", "PAYMENTS PRODUCT", "Credit-card complaints at the RBI Ombudsman rose 20%. A clickable dispute tracker to keep them away.",
     ["Prototype", "Usability test", "RBI report"], "+20%", "card complaints, FY25", False),
    ("india-payments-data", "PD", "India Payments Data", "OPEN DATA", "Clean, source-linked CSVs of India's card and UPI statistics, with a validator that runs on every push.",
     ["CSV", "GitHub Actions", "Sourced rows"], "100%", "rows linked to a source", False),
    ("sql-workbench", "SQ", "SQL Workbench", "LEARN SQL", "Practise SQL on real Indian payments data: worked examples and exercises with joins, CTEs and window functions.",
     ["SQLite", "CTEs", "Window functions"], "8", "exercises", False),
]


def card(p, mode):
    pid, mono, title, status, tagline, tags, stat, stat_label, wide = p
    t = THEMES[mode]
    W, H = (1200, 300) if wide else (600, 300)
    uid = pid.replace("-", "")[:6] + mode[0]
    text_w = 70 if wide else 46
    lines = wrap(tagline, text_w)[:3]
    tag_x, tag_svg = 32, []
    for tg in tags:
        w = 18 + len(tg) * 8.6
        tag_svg.append(f'<rect x="{tag_x:.0f}" y="{H-56}" width="{w:.0f}" height="30" rx="15" fill="{t["pill"]}"/>'
                       f'<text x="{tag_x + w/2:.0f}" y="{H-36}" text-anchor="middle" font-family="{MONO}" font-size="13.5" font-weight="600" fill="{t["pillInk"]}">{tg}</text>')
        tag_x += w + 8
    status_w = 22 + len(status.replace("&amp;", "&")) * 8.2
    tagline_svg = "".join(
        f'<text x="32" y="{150 + i*27}" font-family="{SANS}" font-size="{19 if wide else 17.5}" fill="{t["muted"]}">{ln}</text>'
        for i, ln in enumerate(lines)
    )
    stat_size = 54 if len(stat) <= 4 else 40
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}: {escape(tagline)}">
<defs>{grad_defs(t, uid)}
  <linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['panel']}"/><stop offset="1" stop-color="{t['panel2']}"/></linearGradient>
  <clipPath id="c{uid}"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>
<style>
  .glow{{animation:pulse 6s ease-in-out infinite; transform-box:fill-box; transform-origin:center}}
  @keyframes pulse{{50%{{transform:scale(1.25); opacity:.75}}}}
  {REDUCED}
</style>
<g clip-path="url(#c{uid})">
  <rect width="{W}" height="{H}" fill="url(#bg{uid})"/>
  <g filter="url(#blur{uid})" opacity="{t['glowOp']}"><circle class="glow" cx="{W-40}" cy="20" r="{120 if wide else 90}" fill="{t['blob2']}"/><circle class="glow" cx="{W-150}" cy="{H}" r="80" fill="{t['blob1']}" style="animation-delay:-3s"/></g>
  <rect width="{W}" height="{H}" fill="url(#grid{uid})"/>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="23" fill="none" stroke="url(#b{uid})" stroke-width="2" opacity=".75"/>
<g class="in">
  <rect x="32" y="30" width="56" height="56" rx="16" fill="url(#b{uid})"/>
  <text x="60" y="66" text-anchor="middle" font-family="{SANS}" font-size="21" font-weight="800" fill="#fff">{mono}</text>
  <text x="104" y="68" font-family="{SANS}" font-size="{34 if wide else 27}" font-weight="800" letter-spacing="-.8" fill="{t['ink']}">{title}</text>
  <rect x="{W - 32 - status_w:.0f}" y="40" width="{status_w:.0f}" height="30" rx="15" fill="none" stroke="url(#b{uid})" stroke-width="1.5"/>
  <text x="{W - 32 - status_w/2:.0f}" y="60" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t['a1']}">{status}</text>
  {tagline_svg}
  {''.join(tag_svg)}
  <text x="{W-32}" y="{H-60}" text-anchor="end" font-family="{SANS}" font-size="{stat_size}" font-weight="800" letter-spacing="-1.5" fill="url(#g{uid})">{stat}</text>
  <text x="{W-32}" y="{H-34}" text-anchor="end" font-family="{SANS}" font-size="13.5" fill="{t['muted']}">{stat_label}</text>
</g>
</svg>
"""


def main():
    for mode in THEMES:
        (OUT / f"banner-{mode}.svg").write_text(banner(mode), encoding="utf-8")
        (OUT / f"stats-{mode}.svg").write_text(stats(mode), encoding="utf-8")
        for p in PROJECTS:
            (OUT / "cards" / f"{p[0]}-{mode}.svg").write_text(card(p, mode), encoding="utf-8")
    print("Generated", 4 + 2 * len(PROJECTS), "SVGs in", OUT)


if __name__ == "__main__":
    main()
