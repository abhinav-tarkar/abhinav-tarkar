"""Redraws the pictures in this profile's README from the public repositories.

It reruns every analysis script and the test suites that need no installation, reads how fresh each dataset is, asks
GitHub for the latest check on each repository, and writes the SVG files in assets/ledger/, plus proof.json and
PORTFOLIO.md for people who want the facts without the pictures. A failed script or check is shown as failed.
Needs Python 3 and Node 22. No packages. Usage: python scripts/build_profile.py --repos DIR   (DIR holds the clones)
"""
import argparse, csv, datetime as dt, json, os, pathlib, re, subprocess, sys, urllib.request
from html import escape

OWNER = "abhinav-tarkar"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "ledger"
SITE = f"{OWNER}.github.io"
LAB = f"{SITE}/projects/activation-lab"

ROOT = pathlib.Path(__file__).resolve().parent.parent
PY = sys.executable

SCRIPTS = [  # (label, folder, script), or a list of full commands instead of the script
    ("card-pulse / validate", "card-pulse", "validate.py"), ("card-pulse / analysis", "card-pulse", "analysis.py"),
    ("complaint-radar / validate", "complaint-radar", "validate.py"), ("complaint-radar / analysis", "complaint-radar", "analysis.py"),
    ("upi-credit / analysis", "upi-credit", "analysis.py"), ("payments-data / validate", "india-payments-data", "scripts/validate.py"),
    ("sql-workbench / run", "sql-workbench", "run.py"), ("activation-lab / generate", LAB, "generate.py"), ("activation-lab / analysis", LAB, "analysis.py"),
    # Builds the website twice, compares the results, and checks headers, library fingerprints and app permissions.
    ("pocket-bench / rebuild", "pocket-bench", [[PY, "scripts/build.py"], [PY, "scripts/check.py"]]),
    ("munshi-crm / tests", "munshi-crm", [["node", "--test", "test/crm.test.js", "test/features.test.js", "test/secret.test.js", "test/tenancy.test.js"]]),
    ("gst-credit-desk / tests", f"{SITE}/projects/gst-credit-desk", [["node", "--test", "test/engine.test.js"]]),
    ("openpage-studio / tests", "openpage-studio", [["node", "tests/run.mjs"]]),
]
REPOS = ["pocket-bench", "card-pulse", "complaint-radar", "upi-credit", "india-payments-data", "sql-workbench", "munshi-crm", "expert-copilot-app", SITE, "openpay", "openflow", "buy-me-a-tofu", "openpage-studio"]

# ---------- facts ----------

def rerun(repos):
    """Runs each script. It counts as reproduced only if it exits cleanly and leaves the committed files unchanged.
    Returns the results, and how many tests the test suites reported as passed."""
    results, tests = [], 0
    for label, folder, script in SCRIPTS:
        cwd = repos / folder
        commands = [[PY, script]] if isinstance(script, str) else script
        before, ok = tracked(cwd), cwd.is_dir()
        for command in commands if ok else []:
            try:
                run = subprocess.run(command, cwd=cwd, capture_output=True, text=True, timeout=240)
            except (OSError, subprocess.TimeoutExpired):
                ok = False; break
            if run.returncode:
                ok = False; print(f"FAILED {label}\n{(run.stdout + run.stderr)[-1500:]}", file=sys.stderr); break
            if label.endswith("tests"):
                found = re.search(r"^(?:# pass|\u2139 pass) (\d+)$|^(\d+)/\d+ passed", run.stdout, re.M)
                tests += int(found[1] or found[2]) if found else 0
        results.append((label, ok and tracked(cwd) == before))
    return results, tests


def tracked(cwd):
    return subprocess.run(["git", "diff", "--stat", "--", "."], cwd=cwd, capture_output=True, text=True).stdout if cwd.is_dir() else ""


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def month(text):
    return dt.date.fromisoformat(text + "-01").strftime("%b %Y")


def datasets(repos):
    d = repos / "india-payments-data" / "data"
    upi, cards = rows(d / "upi_monthly.csv"), rows(d / "card_monthly.csv")
    issuers, cases = rows(d / "card_issuers_monthly.csv") + rows(d / "card_issuers_apr2026.csv"), rows(d / "ombudsman_complaints_fy25.csv")
    every = upi + cards + issuers + cases
    table = [("UPI, monthly", "NPCI", month(max(r["month"] for r in upi)), len(upi)), ("Cards, monthly", "RBI", month(max(r["month"] for r in cards)), len(cards)),
             ("Card issuers", "RBI", month(max(r["month"] for r in rows(d / "card_issuers_monthly.csv"))), len(issuers)), ("Ombudsman cases", "RBI", "FY2024-25", len(cases))]
    return table, len(every), sum(r["source_url"].startswith("http") for r in every)


def queries(repos):
    return sum(len(re.findall(r"^-- *(?:Q|Exercise |E)?\d", (repos / "sql-workbench" / f).read_text(encoding="utf-8"), re.M)) for f in ("queries.sql", "solutions.sql"))


def checks():
    """Latest finished push check on main for each repository: 'pass', 'fail', 'none' or 'unknown'."""
    out, token = {}, os.environ.get("GITHUB_TOKEN")
    for repo in REPOS:
        req = urllib.request.Request(f"https://api.github.com/repos/{OWNER}/{repo}/actions/runs?branch=main&event=push&status=completed&per_page=20", headers={"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {token}"} if token else {})})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                runs = json.load(r)["workflow_runs"]
        except (OSError, KeyError, ValueError):
            out[repo] = "unknown"; continue
        latest = {}
        for run in runs:
            latest.setdefault(run["name"], run["conclusion"])
        latest = {k: v for k, v in latest.items() if v not in ("cancelled", "skipped")}
        out[repo] = "none" if not latest else "pass" if all(v == "success" for v in latest.values()) else "fail"
    return out

# ---------- drawing ----------

# Gold is money received (Dr), emerald is money paid out or settled (Cr), coral is a problem.
BG, PANEL, RULE, INK, SOFT, GREEN, BRASS, RED = "#1b2120", "#262e2c", "#414c48", "#f6f8f5", "#b6c2bc", "#34d399", "#f4c152", "#ff8a70"
DEEP = "#0f1a16"  # text on gold and emerald
STYLE = """text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono','Liberation Mono',monospace}
.p{animation:p var(--t,6s) linear infinite;opacity:0}.b{animation:b var(--t,6s) linear infinite}
@keyframes p{0%{transform:translate(0,0);opacity:0}4%{opacity:1}70%{opacity:1}76%,100%{transform:translate(var(--dx,0),var(--dy,0));opacity:0}}
@keyframes b{0%,100%{opacity:.35}8%,60%{opacity:1}}
@media (prefers-reduced-motion:reduce){.p{display:none;animation:none}.b{animation:none;opacity:1}}"""


def T(x, y, s, size=16, fill=INK, anchor="start", weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(s))}</text>'


def R(x, y, w, h, fill=PANEL, stroke=RULE, r=6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'


def H(x1, x2, y, stroke=RULE, w=1, extra=""):
    return f'<path d="M{x1} {y}H{x2}" stroke="{stroke}" stroke-width="{w}" fill="none" {extra}/>'


def V(x, y1, y2, stroke=RULE, w=1, extra=""):
    return f'<path d="M{x} {y1}V{y2}" stroke="{stroke}" stroke-width="{w}" fill="none" {extra}/>'


def save(name, w, h, title, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><style>{STYLE}</style><clipPath id="c"><rect width="{w}" height="{h}" rx="12"/></clipPath><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/>{"".join(body)}</g><rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="11.5" fill="none" stroke="{RULE}"/></svg>\n'
    (OUT / name).write_text(svg, encoding="utf-8")


def F(x, y, w, h, fill):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'


def rail(stations, x, y, step, vertical=False, size=15, t="6s", colors=None):
    """Stations joined by a line in the stations' own colours. Each lights up as a pulse passes."""
    n, out = len(stations), []
    span, colors = step * (n - 1), colors or [GREEN] * len(stations)
    gid = f"g{x}{y}"
    stops = "".join(f'<stop offset="{i / (n - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(colors))
    end = f'x2="{x}" y2="{y + span}"' if vertical else f'x2="{x + span}" y2="{y}"'
    out.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x}" y1="{y}" {end}>{stops}</linearGradient>')
    out.append(V(x, y, y + span, f"url(#{gid})", 4) if vertical else H(x, x + span, y, f"url(#{gid})", 4))
    for i, (name, note) in enumerate(stations):
        cx, cy = (x, y + i * step) if vertical else (x + i * step, y)
        delay = float(t[:-1]) * .7 * i / max(1, n - 1)
        out.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="{BG}" stroke="{colors[i]}" stroke-width="3"/><circle class="b" style="--t:{t};animation-delay:{delay - .3:.2f}s" cx="{cx}" cy="{cy}" r="5" fill="{colors[i]}"/>')
        if vertical:
            out += [T(cx + 30, cy + 6, name, size, INK, weight=600), T(cx + 30, cy + 6 + size + 5, note, size - 3, SOFT)]
        else:
            a = "start" if i == 0 else "end" if i == n - 1 else "middle"
            ax = cx - 11 if i == 0 else cx + 11 if i == n - 1 else cx
            out += [T(ax, cy + 38, name, size, INK, a, 600), T(ax, cy + 38 + size + 4, note, size - 2, SOFT, a)]
    out.append(f'<g class="p" style="--t:{t};--d{"y" if vertical else "x"}:{span}px"><circle cx="{x}" cy="{y}" r="15" fill="#fff" opacity=".22"/><circle cx="{x}" cy="{y}" r="7" fill="#fff"/></g>')
    return out


UPI = [("Payer app", "PIN entered"), ("NPCI", "routes"), ("Payer bank", "debits"), ("Payee bank", "credits"), ("Payee app", "₹ received")]
DISPUTE = [("Raised", "reply in 1 day"), ("Review", "3 days"), ("Merchant", "about 18 days"), ("Decision", "2 days"), ("Customer", "told each date")]


UPI_C, DISPUTE_C = [BRASS, BRASS, BRASS, GREEN, GREEN], [RED, RED, BRASS, BRASS, GREEN]


def pills(items, x, y, size, gap=10):
    out = []
    for label, color in items:
        w = round(len(label) * size * .605) + 36
        out += [R(x, y, w, size + 18, PANEL, RULE, (size + 18) / 2), f'<circle cx="{x + 15}" cy="{y + (size + 18) / 2}" r="4" fill="{color}"/>', T(x + 26, y + size + 7, label, size, INK)]
        x += w + gap
    return out


def draw(facts):
    runs, table, nrows, nlinks, nq, health, day = (facts[k] for k in ("runs", "table", "rows", "links", "queries", "health", "day"))
    ok, total = sum(v for _, v in runs), len(runs)
    have = [r for r, v in health.items() if v in ("pass", "fail")]
    good = [r for r in have if health[r] == "pass"]
    scripts = (f"{ok} of {total} scripts rerun clean", GREEN if ok == total else RED)
    checks_ = (f"{len(good)} of {len(have)} repo checks passing", GREEN if len(good) == len(have) else RED) if have else ("repo checks not read", BRASS)
    fresh = (f"UPI data to {table[0][2]}", GREEN)
    title = "Ledger entry. Debit: banking operations. Credit: payments product and analytics. A simplified UPI payment runs below it"

    # banner
    title += ". Open to APM, Associate PM and Product Analyst roles"
    roles = "APM · Associate PM · Product Analyst"
    b = [T(32, 38, "₹", 22, BRASS, "middle", 700), T(64, 37, "Abhinav Kumar Tarkar", 18, INK, weight=600), T(936, 37, roles, 18, INK, "end", 600), F(0, 58, 480, 122, BRASS), F(480, 58, 480, 122, GREEN),
         T(24, 90, "Dr", 18, DEEP, weight=700), T(456, 90, "received", 15, DEEP, "end"), T(24, 134, "Banking operations", 34, DEEP, weight=700), T(24, 161, "card EMI, exceptions, customer care", 15.5, DEEP),
         T(504, 90, "Cr", 18, DEEP, weight=700), T(936, 90, "paid out", 15, DEEP, "end"), T(504, 134, "Payments product", 34, DEEP, weight=700), T(504, 161, "PRDs, SQL, A/B tests, prototypes", 15.5, DEEP)]
    save("banner.svg", 960, 292, title, b + rail(UPI, 40, 218, 220, colors=UPI_C))
    m = [T(24, 42, "₹", 24, BRASS, weight=700), T(52, 41, "Abhinav Kumar Tarkar", 22, INK, weight=600), T(24, 78, "APM · Associate PM", 21, INK), T(24, 106, "Product Analyst", 21, INK),
         F(0, 126, 480, 118, BRASS), T(24, 160, "Dr", 21, DEEP, weight=700), T(456, 160, "received", 18, DEEP, "end"), T(24, 200, "Banking operations", 34, DEEP, weight=700), T(24, 228, "card EMI, exceptions, care", 19, DEEP),
         F(0, 244, 480, 118, GREEN), T(24, 278, "Cr", 21, DEEP, weight=700), T(456, 278, "paid out", 18, DEEP, "end"), T(24, 318, "Payments product", 34, DEEP, weight=700), T(24, 346, "PRDs, SQL, tests, prototypes", 19, DEEP)]
    save("banner-m.svg", 480, 682, title, m + rail(UPI, 42, 398, 58, True, 20, colors=UPI_C))

    # card dispute rail
    title = "Card dispute, simplified: raised, review, merchant reply, decision, customer told each date. The times are demo targets"
    save("dispute.svg", 960, 148, title, [T(24, 36, "Card dispute", 17, INK, weight=700), T(936, 36, "demo targets from Complaint Radar, not a bank's rules", 14, SOFT, "end"), *rail(DISPUTE, 40, 72, 220, t="9s", colors=DISPUTE_C)])
    save("dispute-m.svg", 480, 398, title, [T(24, 40, "Card dispute", 22, INK, weight=700), *rail(DISPUTE, 42, 80, 58, True, 20, "9s", DISPUTE_C), T(24, 378, "Demo targets, not a bank's rules", 17, SOFT)])

    # one-line status
    title = f"Weekly check, {day}: {scripts[0]}, {facts['tests']} tests passed, {fresh[0]}, {checks_[0]}"
    save("status.svg", 960, 64, title, pills([scripts, fresh, checks_], 16, 16, 14) + [T(936, 38, day, 14, SOFT, "end")])
    m = [x for i, (label, color) in enumerate([scripts, fresh, checks_]) for x in (f'<circle cx="34" cy="{34 + i * 38}" r="6" fill="{color}"/>', T(56, 41 + i * 38, label, 20))]
    save("status-m.svg", 480, 172, title, m + [T(56, 154, f"Checked {day}", 17, SOFT)])

    # telemetry
    title = f"{ok} of {total} analysis scripts reran without changing a committed file. {nrows} data rows, {nlinks} with a source link. {len(good)} of {len(have)} repositories with automated checks are passing"
    def col(x, w, head, big, note, color=GREEN):
        return [T(x, 40, head, 15, SOFT), T(x, 84, big, 36, color, weight=700), T(x, 108, note, 14, SOFT), H(x, x + w, 126)]
    b = [V(320, 0, 440), V(640, 0, 440)] + col(24, 272, "Scripts rerun", f"{ok}/{total}", "no committed file changed", scripts[1])
    b += [x for i, (n, v) in enumerate(runs) for x in (T(24, 152 + i * 21.5, n, 13.5), T(296, 152 + i * 21.5, "pass" if v else "fail", 14, GREEN if v else RED, "end"))]
    b += col(344, 272, "Data freshness", f"{nlinks}/{nrows}", "rows link to a source", GREEN if nlinks == nrows else BRASS)
    for i, (n, src, upto, k) in enumerate(table):
        b += [T(344, 154 + i * 48, n, 15), T(616, 154 + i * 48, upto, 15, GREEN, "end"), T(344, 173 + i * 48, f"{src}, {k} rows", 13, SOFT)]
    b += [H(344, 616, 344), T(344, 370, f"{nq} SQL queries and answers", 14, SOFT), T(344, 392, f"{facts['tests']} tests passed in this run", 14, SOFT), T(344, 414, "limits: PORTFOLIO.md", 14, BRASS)]
    b += col(664, 272, "Repo health", f"{len(good)}/{len(have)}", "repos with checks pass", checks_[1])
    word = {"pass": ("pass", GREEN), "fail": ("fail", RED), "none": ("no checks", BRASS), "unknown": ("not read", BRASS)}
    b += [x for i, (n, v) in enumerate(health.items()) for x in (T(664, 152 + i * 21.5, n.replace(SITE, "website"), 13.5), T(936, 152 + i * 21.5, word[v][0], 13, word[v][1], "end"))]
    save("telemetry.svg", 960, 440, title, b)
    m, y = [], 0
    for head, big, note, color, lines in [("Scripts rerun", f"{ok}/{total}", "no committed file changed", scripts[1], [(n, "pass" if v else "fail", GREEN if v else RED) for n, v in runs]),
                                          ("Data freshness", f"{nlinks}/{nrows}", "rows link to a source", GREEN, [(n, u, GREEN) for n, _, u, _ in table] + [("SQL queries and answers", nq, GREEN), ("Tests passed in this run", facts["tests"], GREEN)]),
                                          ("Repo health", f"{len(good)}/{len(have)}", "repos with checks pass", checks_[1], [(n.replace(SITE, "website"), *word[v]) for n, v in health.items()])]:
        m += [T(24, y + 44, head, 22, INK, weight=700), T(456, y + 52, big, 38, color, "end", 700), T(24, y + 70, note, 17, SOFT), H(24, 456, y + 88)]
        m += [x for i, (n, v, c) in enumerate(lines) for x in (T(24, y + 118 + i * 28, n, 18), T(456, y + 118 + i * 28, v, 18, c, "end"))]
        y += 118 + len(lines) * 28 + 4
        m.append(H(0, 480, y))
    save("telemetry-m.svg", 480, y, title, m)

    # section headings
    for i, name in enumerate(["Rails and risk", "Shipped systems", "Reproducible labs", "Ops to product proof"], 1):
        for w, size, suffix in ((960, 20, ""), (480, 25, "-m")):
            save(f"rule-{i}{suffix}.svg", w, 48, f"{i:02d} {name}", [F(0, 0, 56, 48, BRASS), F(56, 0, 4, 48, GREEN), T(28, 24 + size * .35, f"{i:02d}", size * .95, DEEP, "middle", 700), T(80, 24 + size * .35, name, size, INK, weight=700)])


def export(facts):
    """The same facts as data and as plain text, for a recruiter, a script or a printer."""
    info = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    listed = {p["repo"] for p in info["projects"]}
    if listed != set(REPOS):
        sys.exit(f"projects.json and REPOS differ: {sorted(listed ^ set(REPOS))}")
    me, day = info["person"], facts["utc"]
    for p in info["projects"]:
        p["latest_check"] = facts["health"].get(p["repo"], "unknown")
    proof = {"verified_on": day, "scripts": {k: "pass" if v else "fail" for k, v in facts["runs"]}, "tests_passed_in_this_run": facts["tests"],
             "data": {"rows": facts["rows"], "rows_with_source_link": facts["links"], "series": [{"name": n, "publisher": s, "up_to": u, "rows": k} for n, s, u, k in facts["table"]]},
             "person": me, "projects": info["projects"]}
    (OUT / "proof.json").write_text(json.dumps(proof, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    word = {"pass": "passing", "fail": "FAILING", "none": "no checks", "unknown": "not read"}
    t = [f"# {me['name']}: project summary", "", f"{' · '.join(me['roles'])}. {me['location']}.", "", f"[Website]({me['site']}) · [CV]({me['cv']}) · [LinkedIn]({me['linkedin']})", "",
         f"Written by a weekly check. Last verified {day} (UTC): {sum(v for _, v in facts['runs'])} of {len(facts['runs'])} scripts passed, {facts['tests']} tests passed in that run, {facts['links']} of {facts['rows']} data rows link to a source.", "",
         "| Project | What it is | Status | Checked automatically | Not proven |", "| --- | --- | --- | --- | --- |"]
    t += [f"| [{p['name']}]({p['url']}) | {p['what']} | {p['status']}, checks {word[p['latest_check']]} | {p['checked']} | {p['limits']} |" for p in info["projects"]]
    (ROOT / "PORTFOLIO.md").write_text("\n".join(t) + "\n", encoding="utf-8")


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--repos", required=True, type=pathlib.Path); a.add_argument("--health", type=pathlib.Path, help="read check results from a JSON file instead of GitHub")
    args = a.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    table, nrows, nlinks = datasets(args.repos)
    runs, tests = rerun(args.repos)
    facts = dict(runs=runs, tests=tests, utc=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"), table=table, rows=nrows, links=nlinks, queries=queries(args.repos), health=json.loads(args.health.read_text()) if args.health else checks(), day=dt.datetime.now(dt.timezone(dt.timedelta(hours=5.5))).strftime("%-d %b %Y"))
    draw(facts)
    export(facts)
    print(json.dumps(facts, indent=1, default=str))
