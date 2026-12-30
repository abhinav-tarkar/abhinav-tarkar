<!-- The pictures come from scripts/build_profile.py, run weekly by .github/workflows/profile-sync.yml. Edit the text here. -->
<picture><source media="(max-width: 640px)" srcset="assets/ledger/banner-m.svg"><img src="assets/ledger/banner.svg" alt="Ledger entry. Dr: banking operations received. Cr: payments product paid out. Below it, a simplified UPI payment moves from payer to payee. Open to APM, Associate PM and Product Analyst roles." width="100%"></picture>

**I ran credit card EMI operations at Axis Bank. Now I turn that work into payments products and analytics.**

Noida / Delhi NCR, hybrid or remote · can join immediately

[**CV (PDF)**](https://abhinav-tarkar.github.io/cv/Abhinav-Tarkar-CV.pdf) &nbsp;·&nbsp; [**LinkedIn**](https://www.linkedin.com/in/abhinavtarkar/) &nbsp;·&nbsp; [**Email**](https://abhinav-tarkar.github.io/#contact) &nbsp;·&nbsp; [Case studies](https://abhinav-tarkar.github.io/?from=github)

| Folio | Dr · what ops taught me | Cr · what I made of it |
|:--|:--|:--|
| `01` | **Axis Bank, credit card operations.** About 50 calls a day on EMIs and new cards, plus the EMI exception queue | [A PRD for one-tap EMI conversion](https://abhinav-tarkar.github.io/case-studies/credit-line-upi.html) |
| `02` | **iEnergizer, customer care.** 500+ tickets a month, response time cut by 30% | [A dispute tracker](https://abhinav-tarkar.github.io/complaint-radar/prototype.html) and [the ops queue behind it](https://abhinav-tarkar.github.io/complaint-radar/ops.html) |
| `03` | **SQL, Python, RBI and NPCI data** | [Source-linked datasets](https://github.com/abhinav-tarkar/india-payments-data) and a [SQL workbench](https://github.com/abhinav-tarkar/sql-workbench) |

### <picture><source media="(max-width: 640px)" srcset="assets/ledger/rule-1-m.svg"><img src="assets/ledger/rule-1.svg" alt="01 Rails and risk" width="100%"></picture>

| Project | The question | Data |
|:--|:--|:--|
| [**credit-line-on-upi**](https://abhinav-tarkar.github.io/case-studies/credit-line-upi.html) | Why did UPI credit lines stall? Two PRDs and a pilot P&L | `public` NPCI · `assumed` P&L |
| [card-pulse](https://github.com/abhinav-tarkar/card-pulse) | Are banks issuing cards faster than people use them? | `public` RBI |
| [complaint-radar](https://github.com/abhinav-tarkar/complaint-radar) | Where does a card dispute get stuck? | `public` RBI · `prototype` sample cases |
| [upi-credit](https://github.com/abhinav-tarkar/upi-credit) | How does a premium card get onto a UPI QR? | `public` NPCI, RBI |
| [activation-lab](https://github.com/abhinav-tarkar/abhinav-tarkar.github.io/tree/main/projects/activation-lab) | Did a first-spend nudge work, and was it safe? | `synthetic` 19,900 made-up cards |

<picture><source media="(max-width: 640px)" srcset="assets/ledger/dispute-m.svg"><img src="assets/ledger/dispute.svg" alt="Card dispute, simplified: raised, review, merchant reply, decision, customer told each date. The times are demo targets." width="100%"></picture>

### <picture><source media="(max-width: 640px)" srcset="assets/ledger/rule-2-m.svg"><img src="assets/ledger/rule-2.svg" alt="02 Shipped systems" width="100%"></picture>

| System | What it does | Runs on |
|:--|:--|:--|
| [munshi-crm](https://github.com/abhinav-tarkar/munshi-crm) `released` | Turns website signups into leads | Node.js, SQLite, no npm packages. Self-hosted |
| [expert-copilot](https://github.com/abhinav-tarkar/expert-copilot-app) `live` | Checks GST invoices, rent agreements and insurance claims | Next.js, TypeScript. [Open it](https://abhinav-tarkar.github.io/expert-copilot-app/) |
| [pocket-bench](https://github.com/abhinav-tarkar/pocket-bench) `live` | 219 tools for PDFs, photos, money and study, on the person's own device | JavaScript, works offline. Android build not released yet. [Open it](https://abhinav-tarkar.github.io/pocket-bench/) |
| [datapath](https://github.com/abhinav-tarkar/abhinav-tarkar.github.io/tree/main/datapath) `live` | Teaches data analysis in the browser | JavaScript, SQLite and Python in the page. [Open it](https://abhinav-tarkar.github.io/datapath/) |

### <picture><source media="(max-width: 640px)" srcset="assets/ledger/rule-3-m.svg"><img src="assets/ledger/rule-3.svg" alt="03 Reproducible labs" width="100%"></picture>

<picture><source media="(max-width: 640px)" srcset="assets/ledger/status-m.svg"><img src="assets/ledger/status.svg" alt="Weekly check: scripts rerun, data freshness and repository checks. Open the full check below for each result." width="100%"></picture>

Every Monday a free GitHub Action reruns my analysis scripts and four test suites, rebuilds Pocket Bench, and redraws this. A failure would show here too.

<details>
<summary><b>Open the full check</b></summary>
<br>

<picture><source media="(max-width: 640px)" srcset="assets/ledger/telemetry-m.svg"><img src="assets/ledger/telemetry.svg" alt="Each script, dataset and repository with its latest result." width="100%"></picture>

</details>

**What this does and doesn't prove.** A pass means the scripts ran, the tests passed and no committed file changed. It does not mean real users, payments or companies have tested it. [PORTFOLIO.md](PORTFOLIO.md) lists the limits of each project in one printable table, and [proof.json](assets/ledger/proof.json) has the same facts as data.

**Experimental rails:** [openpay](https://github.com/abhinav-tarkar/openpay) `prototype` payment gateway on simulated banks · [buy-me-a-tofu](https://github.com/abhinav-tarkar/buy-me-a-tofu) `not launched` UPI support for creators · [openflow](https://github.com/abhinav-tarkar/openflow) `experiment` self-hosted voice typing

### <picture><source media="(max-width: 640px)" srcset="assets/ledger/rule-4-m.svg"><img src="assets/ledger/rule-4.svg" alt="04 Ops to product proof" width="100%"></picture>

- **Where I'd stop.** The [UPI credit line pilot](https://abhinav-tarkar.github.io/case-studies/credit-line-upi.html#pilot-economics) ends if losses pass about 4.6% of balances, on my assumptions.
- **What a test couldn't prove.** My [A/B test](https://abhinav-tarkar.github.io/projects/activation-lab/) lifted activation, but was too small to rule out a small rise in late payments. I say so in the decision.
- **What isn't done.** User interviews and usability tests are planned, not run.
