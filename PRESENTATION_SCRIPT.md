# PRESENTATION SCRIPT (15–20 minutes)

**Roles:** one *lead consultant* drives the app and opens/closes; all four members ask the questions for their own items (Member 1 → items 1–10, Member 2 → 11–21, Member 3 → 22–30, Member 4 → 31–38). The TA plays the bank's security team.

**Before the session**
- Open the live app link **10 minutes early** (Streamlit Community Cloud apps sleep when idle; the first load can take a minute).
- Have the local backup ready (`streamlit run app.py`), plus the exported HTML report from a practice run.
- Type the team name in the header; set the audit date; leave all items "Not yet assessed".
- Keep the **📖 Standard reference** pop-up in mind for every "show me the section" question.

---

## 0:00–2:00 · Opening (lead)

> "Good morning. We are [team name], independent cybersecurity consultants. Today we're assessing your bank's cybersecurity posture against four frameworks: **PCI DSS v4.0.1** for card data, **ISO/IEC 27001:2022** for your security management system, **NIST CSF 2.0** for overall cyber-risk management, and the **SWIFT Customer Security Controls Framework** for your SWIFT connection.
> Our checklist has 38 items across 8 domains. For each one we'll ask a question, look at evidence, and agree with you whether it's met. Anything not met goes into a prioritized remediation roadmap you can take to your next strategy meeting. Shall we begin?"

## 2:00–3:00 · App walk-through (lead, 60 seconds)

Show, don't explain at length:
1. **Header:** client, team, date, the four standards (clickable).
2. **Dashboard:** progress bar and open items by risk.
3. **Domains:** each one expands; each item shows its risk/urgency badges, the audit question, action items, owner and justification.
4. **📖 Standard reference:** "Every item links to the exact control and the official source."
5. **Status buttons and notes:** "We'll record your answers here live."
6. **عربي:** one click switches everything to Arabic, right to left (switch and switch back).

## 3:00–16:00 · Interview (all members)

**Time plan (we can't cover 38 items in depth in 13 minutes):**
- **Deep-dive (≈ 1 minute each), High risk and Immediate first:** 5 MFA, 7 Leavers, 14 WAF, 15 SWIFT, 17 Patching, 23 Encryption at rest, 26 CVV/retention, 33 Backups, 38 Vendor remote access.
- **One deep-dive per remaining domain:** 2 Risk assessment, 11 Segmentation, 29 SIEM/SOC, 31 IR plan, 35 Vendor due diligence.
- **Rapid confirmation (≈ 10 seconds each)** for the rest: read the TL;DR, ask "Is this in place? Can you show evidence?", and mark it.
- Tip: set the **Urgency = Immediate** filter for the first block, then clear it.

**How to ask each question (pattern)**
1. Name the owner: *"This one is for your IAM team."*
2. Read the audit question exactly as written (it's the highlighted box).
3. Probe with the action items: *"Can you show us…?"*, *"How often…?"*, *"Who approves…?"*, *"What happens when…?"*
4. Agree a status aloud: *"So VPN has MFA but the card-system jump host doesn't: we'll record that as **Partially compliant**."*
5. Type the key fact in **Notes** (e.g. "Jump host CDE-JMP01 accepts password only").

**Good probing follow-ups**
- *Evidence:* "When was that last done? Can we see the report or ticket?"
- *Coverage:* "Does that include ATMs / mobile banking APIs / vendor accounts?"
- *Exceptions:* "Are there any systems where that isn't the case? Who approved the exception and when does it expire?"
- *Effectiveness:* "How do you know it works: has it been tested?"

**When the client asks "Which section of the standard is that from?"**
1. Click **📖 Standard reference** on the item.
2. Read the control: *"PCI DSS requirement 8.4.2, under Requirement 8, Identify Users and Authenticate Access."*
3. Say what it requires in one sentence (the pop-up text).
4. Be precise about wording: *"This is our summary; the official text is in PCI DSS v4.0.1, requirement 8.4.2. Here's the official document."* Click **Open official source**. For NIST CSF: *"This is NIST's exact wording."*

**When the client pushes back**
- *"We don't think that applies to us."* → "Understood. Can you tell us why? If it's out of scope we'll document that; if it's in scope we'll record it as a gap with a remediation date."
- *"It's on our roadmap."* → "Good. It's still open today, so we'll mark it Non-compliant or Partial and note the planned date in your roadmap."
- *"We do it, but nothing's documented."* → "Without evidence we can't mark it compliant; we'll record Partially compliant with 'document the process' as the action."

## 16:00–19:00 · Closing: the roadmap (lead)

1. Switch to **🗺️ Prioritized Remediation Roadmap**.
2. Read the executive summary: *"You have X open items: Y need immediate action, mostly High risk."*
3. Walk the **Immediate** band top to bottom: item, owner, first action.
4. Mention the 1–2 Weeks and 1–3 Months bands briefly.
5. Click **Download HTML report** (and CSV): *"This is the roadmap for your strategy meeting."*

> "Our recommendation: start this week with the Immediate items, especially [top 2–3]. They're current PCI DSS requirements or the routes attackers use most. Assign each owner a date, and we suggest re-assessing the High-risk items in 90 days. Thank you; any questions?"

## 19:00–20:00 · Buffer for questions

---

### Checklist for the day
- [ ] Live link opened 10 minutes before; backup running locally
- [ ] Each member has read their STUDY_GUIDE section and can answer the three likely probes per item
- [ ] Practised the Arabic switch and the pop-ups
- [ ] Know the corrections in VERIFICATION_REPORT (8.4.2 "non-console", 6.4.1→6.4.2, BIN + last four, ISO clause 8.2 vs A.8.2)
