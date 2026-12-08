# BINF 711 · Cybersecurity Audit Checklist: Banking Sector

GUC · BINF 711 · Winter 2026 · Instructor: Amr Saber
**Live app:** `https://<your-app>.streamlit.app` ← replace after deployment
**Team:** _<team name and members>_

An interactive, bilingual (English / العربية) audit checklist that a team of independent cybersecurity consultants uses to assess a bank's security posture live with the client. It produces a prioritized remediation roadmap at the end.

## Why banking
Banks hold money and sensitive customer data, connect to payment networks, and are targeted by fraudsters and advanced attackers, so they have meaningful security concerns. They also have clear, mature standards:

| Standard | Version | Why it applies |
|---|---|---|
| PCI DSS | v4.0.1 (June 2024) | Mandatory for any bank that issues, acquires or processes payment cards |
| ISO/IEC 27001 | 2022 | International standard for an information security management system |
| NIST Cybersecurity Framework | 2.0 (Feb 2024) | Common language for cyber-risk across Govern, Identify, Protect, Detect, Respond, Recover |
| SWIFT Customer Security Controls Framework | v2026 | Mandatory for every institution on the SWIFT network |

## What's inside
- **38 items in 8 functional domains:** Governance, Risk & Awareness · Access Control & Identity · Network & Infrastructure · Asset & Vulnerability Management · Data Protection & Encryption · Logging, Monitoring & Detection · Incident Response & Business Continuity · Vendor & Supply Chain.
- **Every item has:** Section, TL;DR, Standard & Control, Audit Question, Action Items, Risk (Low/Medium/High), Urgency (Immediate / 1–2 Weeks / 1–3 Months), Owner, Justification.
- **165 control references**, each verified against the official standard (see `VERIFICATION_REPORT.md`).

## Features
- Live status per item (**Compliant ✅ / Partially compliant ⚠️ / Non-compliant ❌ / Not yet assessed**) and notes for outstanding issues
- **Hide completed items** toggle, plus filters by domain, risk, urgency and status, and a search box
- **📖 Standard reference** pop-up on every item: control ID and title, a summary, where to find it, and a link to the official source
- Hover tooltips on the risk/urgency badges and on acronyms (MFA, CDE, SIEM, HSM…)
- Real-time dashboard: progress, open items by risk, open items per domain
- **Prioritized Remediation Roadmap**: every item not marked Compliant, sorted by urgency, then risk, then item number, with an executive summary and urgency bands
- Export the roadmap as **CSV** and as an **HTML report** (print → Save as PDF; Arabic renders right to left correctly)
- Save / load progress as JSON; reset with confirmation
- **Full Arabic version**: all labels and all item content, right-to-left layout

**Bonus criteria:** interactive real-time checklist with hide-completed, pop-ups and hover ✔ · full English + Arabic ✔

## Repository layout
```
app.py                  Streamlit UI
core.py                 pure logic: sorting, roadmap, CSV/HTML/JSON export (unit-tested)
i18n.py                 interface labels + hover glossary (EN/AR)
data/checklist_en.json  38 items, English
data/checklist_ar.json  38 items, Arabic (same IDs and control IDs)
data/standards.json     frameworks, versions, verified URLs, control library
tests/                  pytest: data integrity, sort order, exports, app smoke tests
.streamlit/config.toml  theme
requirements.txt        pinned versions (tested together)
VERIFICATION_REPORT.md  how every citation and link was verified
STUDY_GUIDE.md          per-item explanations and likely TA questions
PRESENTATION_SCRIPT.md  15–20 minute session script
```

## Run locally (also the grading-day backup)
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py               # opens http://localhost:8501
```
Run the tests: `pip install pytest && python -m pytest -q`

Needs Python 3.11 or newer (tested on 3.13).

## Deploy (Streamlit Community Cloud)
1. Create a **public** GitHub repository (e.g. `binf711-bank-audit`) and upload everything in this folder, keeping the folder structure (`data/`, `tests/`, `.streamlit/`).
2. Go to **share.streamlit.io**, sign in with GitHub, click **Create app** → **Deploy a public app from GitHub**.
3. Repository: `<you>/binf711-bank-audit` · Branch: `main` · Main file path: `app.py`.
4. Open **Advanced settings** and choose Python **3.12** or newer, then **Deploy**. The first build takes a few minutes.
5. Copy the `https://….streamlit.app` URL into this README and test it in an incognito window and on a phone.
6. **Grading day:** apps on Community Cloud go to sleep when unused. Open the link 10 minutes before your session (click "Yes, get this app back up" if shown) and keep the tab open.
