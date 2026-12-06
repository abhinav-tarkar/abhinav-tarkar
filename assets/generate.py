#!/usr/bin/env python3
"""
Generates the SVG graphics used in this profile README:
  assets/banner-{dark,light}.svg      minimal hero banner (two small quirks: a wave and a blinking cursor)
  assets/stats-{dark,light}.svg       "at a glance" strip (static)
  assets/cards/<id>-{dark,light}.svg  project cards (static; the live app gets a softly blinking dot)
Run:  python3 assets/generate.py      (standard library only)

Design: transparent background so the graphics sit on GitHub's own page colour,
ink text, hairline borders, no gradients, glows or drifting shapes.
SVGs shown through <img> can't load web fonts or scripts, so everything uses system fonts
and CSS animation. Motion turns off for reduced-motion users.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
(OUT / "cards").mkdir(exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

# Colours follow GitHub's own light and dark palettes so nothing looks pasted on.
THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", line="#d1d9e0", good="#1a7f37", amber="#9a6700"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", line="#3d444d", good="#3fb950", amber="#d29922"),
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


# ───────────────────────────── Banner ─────────────────────────────
def banner(mode):
    t = THEMES[mode]
    W, H = 1200, 250
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="hi, I'm Abhinav Tarkar — payments and cards product, builds free tools">
<style>
  .wave{{transform-box:fill-box; transform-origin:70% 80%; animation:wave 6s ease-in-out infinite}}
  @keyframes wave{{0%,22%,100%{{transform:rotate(0)}}3%,9%{{transform:rotate(14deg)}}6%{{transform:rotate(-8deg)}}12%{{transform:rotate(-4deg)}}15%{{transform:rotate(10deg)}}}}
  .caret{{animation:blink 1.1s steps(1) infinite}} @keyframes blink{{50%{{opacity:0}}}}
  {REDUCED}
</style>
<text x="4" y="46" font-family="{MONO}" font-size="20" fill="{t['muted']}">hi, i'm</text>
<text class="wave" x="98" y="47" font-size="22">👋</text>
<text x="0" y="122" font-family="{SANS}" font-size="68" font-weight="600" letter-spacing="-2" fill="{t['ink']}">abhinav tarkar<tspan class="caret" fill="{t['muted']}" font-weight="400">_</tspan></text>
<text x="2" y="166" font-family="{SANS}" font-size="25" fill="{t['muted']}">payments &amp; cards product · builds free tools that cost ₹0 to run</text>
<line x1="0" y1="200.5" x2="{W}" y2="200.5" stroke="{t['line']}"/>
<circle cx="8" cy="229" r="5" fill="{t['good']}"/>
<text x="22" y="235" font-family="{MONO}" font-size="16" fill="{t['ink']}">open to product analyst · apm · product ops</text>
<text x="{W}" y="235" text-anchor="end" font-family="{MONO}" font-size="16" fill="{t['muted']}">ex-axis bank · noida, india</text>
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
    W, H = 1200, 112
    cw = W / 4
    cols = []
    for i, (big, label, sub) in enumerate(STATS):
        x = i * cw + (0 if i == 0 else 28)
        sep = f'<line x1="{i*cw:.1f}" y1="14" x2="{i*cw:.1f}" y2="{H-10}" stroke="{t["line"]}"/>' if i else ""
        cols.append(f"""{sep}
<text x="{x:.1f}" y="54" font-family="{MONO}" font-size="40" fill="{t['ink']}" letter-spacing="-1">{big}</text>
<text x="{x:.1f}" y="82" font-family="{SANS}" font-size="17" fill="{t['ink']}">{label}</text>
<text x="{x:.1f}" y="104" font-family="{SANS}" font-size="14" fill="{t['muted']}">{sub}</text>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="5 products shipped, 98 automated tests, 3 payments projects, 0 rupees in hosting and API bills">
{''.join(cols)}
</svg>
"""


# ───────────────────────────── Project cards ─────────────────────────────
PROJECTS = [
    # id, title, status, tagline, tags, stat, stat label, wide?
    ("expert-copilot", "Expert Copilot", "live app", "Lets a $15-an-hour operator audit GST invoices, rental agreements and insurance claims like an expert. Every rule: PASS, WARNING or FAIL, with the exact line cited.",
     ["Next.js", "Rule engine", "Free AI fallback", "17 tests"], "16", "GST &amp; MSME rules / invoice", True),
    ("openflow", "OpenFlow", "open source · MIT", "Voice typing for any app: hold a key, speak, and clean text appears at your cursor. Self-hosted, no paid APIs.",
     ["Python", "Whisper", "vLLM"], "200", "concurrent speakers tested", False),
    ("munshi-crm", "Munshi CRM", "open source · MIT", "Turns every website signup into a lead, follows up automatically and tracks deals to the end.",
     ["Node.js", "SQLite", "0 deps"], "26", "automated tests", False),
    ("openpage-studio", "OpenPage Studio", "open source · MIT", "A free website builder with no paywall: click-to-edit sections, free AI writing help, export anywhere.",
     ["JavaScript", "Free AI", "No account"], "10", "responsive sections", False),
    ("gifkeep", "GIF Keep", "open source · GPL-3.0", "Turn X videos into GIFs right in your browser, keep a library and send them from any chat.",
     ["PWA", "FFmpeg.wasm", "No backend"], "₹0", "for 100,000 users", False),
    ("card-pulse", "Card Pulse", "payments product", "Banks issue cards faster than people use them: cards +7.4%, spend per card −5%. A 90-day activation plan.",
     ["RBI data", "Python", "Discovery plan"], "+7.4%", "cards outstanding, 2026", False),
    ("upi-credit", "UPI × Credit", "payments product", "UPI hit 25.47 bn transactions a month. Where should a premium card issuer meet small-ticket spending?",
     ["NPCI data", "Strategy", "Fake-door test"], "25.47bn", "UPI txns, Oct 2026", False),
    ("complaint-radar", "Complaint Radar", "payments product", "Credit-card complaints at the RBI Ombudsman rose 20%. A clickable dispute tracker to keep them away.",
     ["Prototype", "Usability test", "RBI report"], "+20%", "card complaints, FY25", False),
    ("india-payments-data", "India Payments Data", "open data", "Clean, source-linked CSVs of India's card and UPI statistics, with a validator that runs on every push.",
     ["CSV", "GitHub Actions", "Sourced rows"], "100%", "rows linked to a source", False),
    ("sql-workbench", "SQL Workbench", "learn sql", "Practise SQL on real Indian payments data: worked examples and exercises with joins, CTEs and window functions.",
     ["SQLite", "CTEs", "Window functions"], "8", "exercises", False),
]


def card(p, mode):
    pid, title, status, tagline, tags, stat, stat_label, wide = p
    t = THEMES[mode]
    W, H = (1200, 230) if wide else (600, 230)
    lines = wrap(tagline, 92 if wide else 50)[:3]
    tagline_svg = "".join(
        f'<text x="28" y="{98 + i*25}" font-family="{SANS}" font-size="16.5" fill="{t["muted"]}">{ln}</text>'
        for i, ln in enumerate(lines)
    )
    live = status == "live app"
    dot = (f'<circle class="live" cx="{W - 28 - len(status) * 7.6 - 14:.0f}" cy="42" r="4" fill="{t["good"]}"/>' if live else "")
    style = (f"<style>.live{{animation:pulse 2.4s ease-in-out infinite}} @keyframes pulse{{50%{{opacity:.25}}}} {REDUCED}</style>"
             if live else "")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}: {escape(tagline)}">
{style}
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="{t['line']}"/>
<text x="28" y="54" font-family="{SANS}" font-size="{30 if wide else 26}" font-weight="600" letter-spacing="-.6" fill="{t['ink']}">{title}</text>
{dot}<text x="{W-28}" y="47" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t['good'] if live else t['muted']}">{status}</text>
{tagline_svg}
<text x="28" y="{H-28}" font-family="{MONO}" font-size="13" fill="{t['muted']}">{' · '.join(tags)}</text>
<text x="{W-28}" y="{H-50}" text-anchor="end" font-family="{MONO}" font-size="{32 if len(stat) <= 5 else 26}" letter-spacing="-1" fill="{t['ink']}">{stat}</text>
<text x="{W-28}" y="{H-28}" text-anchor="end" font-family="{SANS}" font-size="13" fill="{t['muted']}">{stat_label}</text>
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
