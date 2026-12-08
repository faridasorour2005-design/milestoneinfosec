# VERIFICATION REPORT

Every control ID cited in the checklist was checked against the named version of its standard **before** the app was built. Nothing in this list is unverified. Method and sources below; per-item table after.

## Sources used for verification

| Standard | Version | Source checked | Official link used in the app |
|---|---|---|---|
| PCI DSS | v4.0.1 (June 2024) | Full text of PCI DSS v4.0.1 (public copy hosted by Middlebury College: https://www.middlebury.edu/sites/default/files/2025-01/PCI-DSS-v4_0_1.pdf), read section by section for every requirement number and timeframe | https://www.pcisecuritystandards.org/document_library/ (PCI SSC Document Library, confirmed loading) |
| ISO/IEC 27001 | 2022 | Annex A titles cross-checked against several published Annex A listings (ISMS.online, Advisera, NordLayer, BIS/DIN tables of contents); clause titles 6.1.2 / 8.2 against the published table of contents | https://www.iso.org/standard/27001 (ISO catalogue page, confirmed) |
| NIST CSF | 2.0, NIST CSWP 29 (Feb 2024) | Official PDF; every subcategory text checked word for word | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf (confirmed; https://doi.org/10.6028/NIST.CSWP.29 redirects here) |
| SWIFT CSCF | v2026 | Control numbering/titles from the CSCF v2026 customer guide (Bottomline) and CSCF control lists; programme and KYC-SA description from swift.com | https://www.swift.com/myswift/customer-security-programme-csp/security-controls (Swift 'Understand Controls' page, confirmed loading; full CSCF text needs a Swift login) |

**Links:** the app uses only these four URLs. Each was opened and confirmed to load the right official page. Deep links into the NIST CSF reference tool (CPRT) were **not** used, because they rely on in-page routing that could not be confirmed to open the right control.

## Factual claims in justifications

| Where | Claim | Result |
|---|---|---|
| Item 15 | Bangladesh Bank 2016: ≈ US$81 million stolen via the bank's compromised SWIFT environment | Confirmed: US$101m transferred, US$81m to the Philippines (lost), US$20m to Sri Lanka (recovered). Sources: Wikipedia 'Bangladesh Bank robbery', ISACA Journal 2023 vol. 6, Reuters/Fortune 2016. |
| Item 38 | Target 2013 breach began with credentials stolen from an HVAC contractor | Confirmed: network credentials stolen from Fazio Mechanical Services (HVAC/refrigeration contractor), first access 15 Nov 2013. Sources: KrebsOnSecurity (5 Feb 2014), NPR, Computerworld. |
| Items 5, 14, 29, 20 | PCI DSS 8.4.2, 6.4.2, 10.4.1.1, 5.4.1 mandatory since 31 March 2025 | Confirmed in PCI DSS v4.0.1 applicability notes (best practice until 31 March 2025). |

## Per-item results

| # | Item | Controls cited (all verified ✅) | Source | Change made |
|---|---|---|---|---|
| 1 | Approved security policy with clear accountability | PCI 12.1.1, PCI 12.1.2, PCI 12.1.4, ISO A.5.1, ISO A.5.2, CSF GV.PO-01, CSF GV.RR-02 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 2 | Formal cybersecurity risk assessment | ISO Clause 6.1.2, ISO Clause 8.2, CSF ID.RA-05, CSF GV.RM-02 | ISO Annex A/clause listings, NIST CSWP 29 | Clauses 6.1.2/8.2 verified. Note for the team: ISO does not fix 'annually'; it says 'at planned intervals'. 'At least annually' is our recommendation. |
| 3 | Security awareness & phishing training | PCI 12.6.1, PCI 12.6.3, PCI 12.6.3.1, ISO A.6.3, CSF PR.AT-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 4 | Unique user IDs & strong passwords | PCI 8.2.1, PCI 8.2.2, PCI 8.3.4, PCI 8.3.6, ISO A.5.16, ISO A.5.17, CSF PR.AA-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | Audit question: "shared accounts prohibited" → "used only by documented, time-limited exception" (PCI DSS 8.2.2 allows exceptions; saying 'prohibited' overstates it). |
| 5 | Multi-factor authentication (MFA) | PCI 8.4.1, PCI 8.4.2, PCI 8.4.3, PCI 8.5.1, ISO A.8.5, CSF PR.AA-03 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | Audit question: "all access into the CDE" → "all **non-console** access into the CDE" (exact scope of PCI DSS 8.4.2). Justification now notes 8.4.2 applies to every user since 31 Mar 2025. |
| 6 | Least privilege & role-based access | PCI 7.2.1, PCI 7.2.2, ISO A.5.15, ISO A.8.3, CSF PR.AA-05 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 7 | Joiners, movers, leavers & access reviews | PCI 7.2.4, PCI 8.2.5, PCI 8.2.6, ISO A.5.18, CSF PR.AA-05 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 8 | Privileged access management | ISO A.8.2, PCI 7.2.2, PCI 8.4.1, PCI 10.2.1.2, CSF PR.AA-05 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 9 | Segregation of duties (maker-checker) | ISO A.5.3, PCI 6.5.4, CSF PR.AA-05 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | No change to citations; pop-up summary makes clear PCI DSS 6.5.4 covers only the pre-production/production split (the developer part). Payment maker-checker rests on ISO A.5.3 and CSF PR.AA-05. |
| 10 | Physical access to data centres & server rooms | PCI 9.2.1, PCI 9.2.1.1, PCI 9.3.1, ISO A.7.1, ISO A.7.2, ISO A.7.4, CSF PR.AA-06 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 11 | Network segmentation | PCI 1.3.1, PCI 1.3.2, PCI 1.4.1, PCI 11.4.5, ISO A.8.22, CSF PR.IR-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 12 | Firewall rule review | PCI 1.2.1, PCI 1.2.7, ISO A.8.20, CSF PR.IR-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 13 | Secure configuration & vendor defaults | PCI 2.2.1, PCI 2.2.2, ISO A.8.9, CSF PR.PS-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 14 | Protecting online banking web apps | PCI 6.4.2, ISO A.8.26, CSF PR.IR-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | Removed PCI DSS **6.4.1**: it was superseded by **6.4.2** on 31 March 2025 (verified in the v4.0.1 text). Item now cites 6.4.2 only. |
| 15 | SWIFT environment protection | SWIFT 1.1, SWIFT 2.9, ISO A.8.22, CSF PR.IR-01 | CSCF v2026 lists + swift.com, ISO Annex A/clause listings, NIST CSWP 29 | SWIFT CSCF 1.1 and 2.9 confirmed for CSCF **v2026** (2.9 was the advisory '2.9A' in older versions such as v2021; it is now the mandatory 2.9). KYC-SA wording confirmed on swift.com. |
| 16 | Asset inventory | PCI 12.5.1, PCI 6.3.2, ISO A.5.9, CSF ID.AM-01, CSF ID.AM-02 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 17 | Patch management | PCI 6.3.1, PCI 6.3.3, ISO A.8.8, CSF PR.PS-02 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | Audit question: "critical security patches" → "patches for critical vulnerabilities" (v4.0.1 wording of 6.3.3). |
| 18 | Vulnerability scanning | PCI 11.3.1, PCI 11.3.2, ISO A.8.8, CSF ID.RA-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 19 | Penetration testing | PCI 11.4.1, PCI 11.4.2, PCI 11.4.3, ISO A.8.8, CSF ID.IM-02 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 20 | Anti-malware / EDR & anti-phishing | PCI 5.2.1, PCI 5.3.1, PCI 5.3.5, PCI 5.4.1, ISO A.8.7, CSF DE.CM-09 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | Added PCI DSS **5.3.5** (users cannot disable anti-malware) to support the action item "verify users can't disable protection". |
| 21 | Secure development & change management | PCI 6.2.1, PCI 6.5.1, ISO A.8.25, ISO A.8.28, ISO A.8.32, CSF PR.PS-06 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 22 | Data classification | ISO A.5.12, ISO A.5.13, CSF ID.AM-07, CSF ID.AM-05 | ISO Annex A/clause listings, NIST CSWP 29 | None |
| 23 | Encryption of data at rest | PCI 3.5.1, ISO A.8.24, CSF PR.DS-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 24 | Encryption of data in transit | PCI 4.2.1, ISO A.8.24, ISO A.5.14, CSF PR.DS-02 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | Audit question: "TLS 1.2 or higher" → "e.g. TLS 1.2 or higher": PCI DSS 4.2.1 requires strong cryptography but does not name a TLS version. |
| 25 | Cryptographic key management | PCI 3.6.1, PCI 3.7.1, PCI 3.7.2, PCI 3.7.3, PCI 3.7.4, PCI 3.7.5, PCI 3.7.6, ISO A.8.24, CSF PR.DS-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | "3.7.1–3.7.6" expanded into the six individual requirements; each verified. |
| 26 | Data retention & sensitive authentication data | PCI 3.2.1, PCI 3.3.1, ISO A.8.10, CSF PR.DS-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 27 | Card number masking & data loss prevention (DLP) | PCI 3.4.1, ISO A.8.11, ISO A.8.12, CSF PR.DS-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | Masking: "first six and last four" → "the BIN and last four digits" (PCI DSS 3.4.1 wording; BINs are now 6 or 8 digits). |
| 28 | Audit logging | PCI 10.2.1, PCI 10.3.2, PCI 10.5.1, PCI 10.6.1, ISO A.8.15, ISO A.8.17, CSF PR.PS-04 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 29 | Log review / SIEM / SOC | PCI 10.4.1, PCI 10.4.1.1, ISO A.8.16, CSF DE.AE-02, CSF DE.AE-03 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 30 | Intrusion detection & file integrity monitoring | PCI 11.5.1, PCI 11.5.2, ISO A.8.16, CSF DE.CM-01 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 31 | Incident response plan & testing | PCI 12.10.1, PCI 12.10.2, PCI 12.10.6, ISO A.5.24, ISO A.5.26, ISO A.5.27, CSF RS.MA-01, CSF ID.IM-04 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 32 | Incident notification | ISO A.5.24, ISO A.5.31, ISO A.6.8, CSF RS.CO-02, CSF RS.CO-03, PCI 12.10.1 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 33 | Backups | ISO A.8.13, CSF PR.DS-11, CSF RC.RP-03, PCI 9.4.1.1 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 34 | Business continuity & disaster recovery | ISO A.5.29, ISO A.5.30, CSF PR.IR-03, CSF RC.RP-01 | ISO Annex A/clause listings, NIST CSWP 29 | None |
| 35 | Vendor inventory & due diligence | PCI 12.8.1, PCI 12.8.3, ISO A.5.19, CSF GV.SC-04, CSF GV.SC-06 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 36 | Security clauses in vendor contracts | PCI 12.8.2, PCI 12.8.5, ISO A.5.20, CSF GV.SC-05 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 37 | Ongoing vendor monitoring | PCI 12.8.4, ISO A.5.22, CSF GV.SC-07 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |
| 38 | Third-party remote access | PCI 8.2.7, PCI 8.4.3, ISO A.5.19, CSF PR.AA-05 | ISO Annex A/clause listings, NIST CSWP 29, PCI DSS v4.0.1 text | None |

## Things the team should know (not errors, but likely TA probes)

- **ISO 27001 clause 8.2 vs Annex A 8.2.** Clause 8.2 = information security risk assessment (item 2). Annex A control 8.2 = privileged access rights (item 8). The app labels them `ISO 27001 Clause 8.2` and `ISO 27001 A.8.2`.
- **Low risk.** The team's source data has no Low-rated items. That is a judgment call, not an error; be ready to defend why each item is Medium or High.
- **PCI / ISO / SWIFT wording.** These standards are copyrighted or login-protected. Pop-ups show the official number and title, a summary **in our own words** (labelled as such), and a link to the official source. NIST CSF text is shown word for word (U.S. government work, public domain) and labelled 'Official wording'.
- **Arabic.** CSF subcategory text in Arabic mode is our translation of the official English wording.
