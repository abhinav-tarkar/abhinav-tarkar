#!/usr/bin/env python3
"""
Generates the profile banner: assets/banner-light.svg and assets/banner-dark.svg.
Run:  python3 assets/generate.py      (standard library only)

Design: transparent background so the banner sits on GitHub's own page colour; text in
GitHub's light/dark ink colours; one accent gradient (cobalt -> violet -> amber, the
portfolio's colours) on the name and the card. System fonts only, because SVGs shown
through <img> can't load web fonts. Motion is gentle and turns off for reduced-motion users.
"""
from pathlib import Path

OUT = Path(__file__).parent
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", pill="#f6f8fa", pill_line="#d1d9e0", good="#1a7f37", shadow="0.18"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", pill="#151b23", pill_line="#3d444d", good="#3fb950", shadow="0.55"),
}


def banner(t):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="330" viewBox="0 0 1200 330" role="img" aria-label="Abhinav Tarkar. I find what's broken in how India pays, and build simple products to fix it. Open to APM, Product Analyst and Product Ops roles.">
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="0.35">
    <stop offset="0" stop-color="#2747d0"/><stop offset="0.55" stop-color="#6d28d9"/><stop offset="1" stop-color="#c26a00"/>
  </linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0.28"/><stop offset="0.5" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <filter id="shadow" x="-30%" y="-30%" width="160%" height="170%">
    <feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#1b1f5e" flood-opacity="{t['shadow']}"/>
  </filter>
</defs>
<style>
  .wave{{transform-box:fill-box;transform-origin:70% 80%;animation:wave 6s ease-in-out infinite}}
  @keyframes wave{{0%,22%,100%{{transform:rotate(0)}}3%,9%{{transform:rotate(14deg)}}6%{{transform:rotate(-8deg)}}12%{{transform:rotate(-4deg)}}15%{{transform:rotate(10deg)}}}}
  .float{{animation:float 7s ease-in-out infinite}}
  @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
  .dot{{animation:pulse 2.4s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
  @media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>

<text x="4" y="52" font-family="{MONO}" font-size="20" fill="{t['muted']}">hi, i'm</text>
<text class="wave" x="96" y="53" font-size="22">👋</text>
<text x="0" y="128" font-family="{SANS}" font-size="70" font-weight="700" letter-spacing="-2.5" fill="url(#g)">Abhinav Tarkar</text>
<text x="2" y="176" font-family="{SANS}" font-size="26" fill="{t['ink']}">I find what's broken in how India pays,</text>
<text x="2" y="210" font-family="{SANS}" font-size="26" fill="{t['muted']}">and build simple products to fix it.</text>

<rect x="0.5" y="250.5" width="500" height="44" rx="22" fill="{t['pill']}" stroke="{t['pill_line']}"/>
<circle class="dot" cx="26" cy="272.5" r="6" fill="{t['good']}"/>
<text x="42" y="278.5" font-family="{SANS}" font-size="17" fill="{t['ink']}">Open to work  ·  APM  ·  Product Analyst  ·  Product Ops</text>

<g class="float">
  <g transform="translate(860 62) rotate(-8 160 100)" filter="url(#shadow)">
    <rect width="320" height="200" rx="20" fill="url(#g)"/>
    <rect width="320" height="200" rx="20" fill="url(#shine)"/>
    <rect x="28" y="62" width="50" height="38" rx="7" fill="#f2c94c"/>
    <path d="M28 81h50M53 62v38" stroke="#c9a227" stroke-width="1.5"/>
    <path d="M100 70a14 14 0 0 1 0 22M110 64a24 24 0 0 1 0 34" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="2.5" stroke-linecap="round"/>
    <text x="28" y="140" font-family="{MONO}" font-size="20" fill="#fff" letter-spacing="2">•••• •••• •••• 2026</text>
    <text x="28" y="176" font-family="{SANS}" font-size="14" font-weight="600" fill="#fff" fill-opacity=".92" letter-spacing="1.5">PAYMENTS · CARDS · UPI</text>
    <text x="292" y="38" text-anchor="end" font-family="{SANS}" font-size="15" font-weight="700" fill="#fff" fill-opacity=".9">product</text>
  </g>
</g>
</svg>
"""


for name, theme in THEMES.items():
    (OUT / f"banner-{name}.svg").write_text(banner(theme))
    print(f"wrote assets/banner-{name}.svg")
