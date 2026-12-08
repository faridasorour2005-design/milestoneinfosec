# STUDY GUIDE

This guide is for the team, not the client. The TA will probe your understanding, so each member should know their items well enough to explain them without reading.

**Split:** Member 1 → items 1–10 · Member 2 → items 11–21 · Member 3 → items 22–30 · Member 4 → items 31–38.

**How to answer "show me the exact section":** open the item, click **📖 Standard reference**, read the control ID and title aloud, summarise what it requires, and click **Open official source**. For NIST CSF the pop-up shows the official wording; for PCI, ISO and SWIFT say "this is our summary; the official text is in the linked document, requirement X".

## Rating scales (memorise)

- **Risk:** High = likely and seriously damaging; Medium = significant but contained or partly mitigated; Low = minor.
- **Urgency:** Immediate = start now, days; 1–2 Weeks = next sprint; 1–3 Months = within the quarter.
- **Roadmap order:** urgency, then risk, then item number.

## Core acronyms

- **ASV**: Approved Scanning Vendor: company approved by the PCI Council to run external scans.
- **BIA**: Business impact analysis: works out which services are critical and how fast they must recover.
- **BIN**: Bank identification number: the first 6 or 8 digits of a card number.
- **CDE**: Cardholder data environment: systems that store, process or transmit card data, plus anything connected to them.
- **CIS**: Center for Internet Security, publisher of the CIS Benchmarks hardening guides.
- **CISO**: Chief Information Security Officer.
- **CVV**: Card verification value: the 3–4 digit code on the card.
- **DLP**: Data loss prevention: tools that detect and block sensitive data leaving the organisation.
- **DMARC**: Email authentication policy that stops others sending mail as your domain (works with SPF and DKIM).
- **EDR**: Endpoint detection and response: security agent that detects and stops attacks on laptops and servers.
- **FIM**: File integrity monitoring: alerts when critical files change unexpectedly.
- **HSM**: Hardware security module: tamper-resistant device that stores and uses cryptographic keys.
- **IDS**: Intrusion detection system: spots attack patterns in network traffic.
- **IPS**: Intrusion prevention system: like an IDS but can block the traffic.
- **KYC-SA**: Know Your Customer – Security Attestation: Swift's annual self-attestation of compliance with the CSCF.
- **MFA**: Multi-factor authentication: login needs two or more different factor types (e.g. password + phone).
- **NTP**: Network Time Protocol: keeps system clocks in sync.
- **PAN**: Primary account number: the long card number.
- **RPO**: Recovery point objective: maximum acceptable data loss, measured in time.
- **RTO**: Recovery time objective: maximum acceptable downtime.
- **SAST**: Static application security testing: scans source code for security flaws.
- **SIEM**: Security information and event management: central system that collects and correlates logs and raises alerts.
- **SOC**: Security operations centre: team that monitors alerts and responds to incidents.
- **TLS**: Transport Layer Security: the protocol that encrypts web and API traffic.
- **VPN**: Virtual private network: encrypted tunnel for remote access.
- **WAF**: Web application firewall: filters and blocks attacks against web apps.
- **PCI DSS**: Payment Card Industry Data Security Standard.
- **ISO/IEC 27001**: international standard for an information security management system (ISMS).
- **NIST CSF**: U.S. National Institute of Standards and Technology Cybersecurity Framework.
- **SWIFT CSCF**: Swift Customer Security Controls Framework.

---
# Member 1: items 1–10

## 1. Approved security policy with clear accountability

*Governance, Risk & Awareness · Risk: Medium · Urgency: 1–3 Months · Owner: CISO / Board*

**Audit question:** Do you have an information security policy approved by senior management, reviewed at least every 12 months, with security responsibility formally assigned to the CISO or another executive?

**In plain language:** The bank needs one top-level security policy that management has signed, that is reviewed every year, and a named executive (usually the CISO) who is accountable for security.

**Acronyms:** CISO = Chief Information Security Officer.

**What the cited controls require:**

- **PCI DSS 12.1.1** (Requirement 12: Support Information Security with Organizational Policies and Programs): An overall information security policy is established, published, maintained and shared with relevant staff and partners.
- **PCI DSS 12.1.2** (Requirement 12: Support Information Security with Organizational Policies and Programs): The security policy is reviewed at least every 12 months and updated as needed.
- **PCI DSS 12.1.4** (Requirement 12: Support Information Security with Organizational Policies and Programs): Responsibility for information security is formally assigned to a CISO or another security-knowledgeable executive.
- **ISO 27001 A.5.1** (Policies for information security): Management approves a security policy and topic-specific policies, which are published, communicated, acknowledged and reviewed at planned intervals.
- **ISO 27001 A.5.2** (Information security roles and responsibilities): Security roles and responsibilities are defined and allocated.
- **NIST CSF GV.PO-01** (GOVERN function, subcategory GV.PO-01): Policy for managing cybersecurity risks is established based on organizational context, cybersecurity strategy, and priorities and is communicated and enforced *(official wording)*
- **NIST CSF GV.RR-02** (GOVERN function, subcategory GV.RR-02): Roles, responsibilities, and authorities related to cybersecurity risk management are established, communicated, understood, and enforced *(official wording)*

**Why this rating:** Medium / 1–3 Months: a missing or stale policy does not by itself let an attacker in, but it undermines every other control; fixing it is a governance task that takes weeks, not days.

**Likely TA follow-ups:**

- *Q: Is an annual review really required, or is that your opinion?*  
  A: PCI DSS 12.1.2 requires review at least once every 12 months. ISO A.5.1 requires review at planned intervals, so ISO lets the bank choose the interval; PCI fixes it at 12 months.
- *Q: Who must be accountable?*  
  A: PCI DSS 12.1.4 says responsibility is formally assigned to a CISO or another security-knowledgeable executive. NIST CSF GV.RR-02 says roles and authorities are established, communicated, understood and enforced.
- *Q: What evidence would satisfy you?*  
  A: The signed policy with approval date, minutes or sign-off from senior management, staff acknowledgment records, and a job description or board resolution naming the CISO.

**Sounds compliant:** "Here's the policy approved by the board in March; HR has acknowledgment records for all staff; the CISO reports to the Audit & Risk Committee."  
**Sounds non-compliant:** "We have a policy from 2021 on the intranet; IT owns security in general." (outdated, no named accountable executive)

## 2. Formal cybersecurity risk assessment

*Governance, Risk & Awareness · Risk: High · Urgency: 1–3 Months · Owner: CISO / Chief Risk Officer*

**Audit question:** Do you perform a formal risk assessment at least annually and after major changes, with a risk register, risk owners and treatment plans?

**In plain language:** A formal, repeatable process to find, rate and treat the bank's cyber risks, written down in a risk register with an owner and deadline per risk.

**What the cited controls require:**

- **ISO 27001 Clause 6.1.2** (Information security risk assessment): The organisation defines a risk assessment process with acceptance criteria, identifies risks and risk owners, and analyses and evaluates them.
- **ISO 27001 Clause 8.2** (Information security risk assessment (operation)): Risk assessments are performed at planned intervals and when significant changes occur, and results are documented.
- **NIST CSF ID.RA-05** (IDENTIFY function, subcategory ID.RA-05): Threats, vulnerabilities, likelihoods, and impacts are used to understand inherent risk and inform risk response prioritization *(official wording)*
- **NIST CSF GV.RM-02** (GOVERN function, subcategory GV.RM-02): Risk appetite and risk tolerance statements are established, communicated, and maintained *(official wording)*

**Why this rating:** High / 1–3 Months: without it the bank cannot prioritise; it is a planning activity, so it is not 'Immediate', but it drives every other investment.

**Likely TA follow-ups:**

- *Q: Does ISO 27001 say 'annually'?*  
  A: No. Clause 8.2 says at planned intervals and when significant changes occur; the bank sets the interval. Annually is common banking practice and what we recommend.
- *Q: What is risk appetite and where is it required?*  
  A: The amount of risk the bank is willing to accept to meet its objectives. NIST CSF GV.RM-02 requires risk appetite and tolerance statements to be established, communicated and maintained.
- *Q: What's the difference between clause 6.1.2 and 8.2?*  
  A: 6.1.2 defines the method (criteria, how to identify, analyse and evaluate risks); 8.2 is actually performing it on schedule and keeping the results.

**Sounds compliant:** "Our last assessment was in September; every risk in the register has an owner and due date; the board approved the risk appetite statement."  
**Sounds non-compliant:** "We did an assessment for a project two years ago; there's no central register."

## 3. Security awareness & phishing training

*Governance, Risk & Awareness · Risk: High · Urgency: 1–3 Months · Owner: HR + CISO*

**Audit question:** Do all staff receive security awareness training on hire and at least annually, including phishing and social engineering?

**In plain language:** Everyone in the bank is trained to recognise phishing and social engineering when they join and at least once a year, with extra training for high-risk roles.

**What the cited controls require:**

- **PCI DSS 12.6.1** (Requirement 12: Support Information Security with Organizational Policies and Programs): A formal security awareness programme makes all staff aware of the policy and their role in protecting cardholder data.
- **PCI DSS 12.6.3** (Requirement 12: Support Information Security with Organizational Policies and Programs): Staff are trained on hire and at least every 12 months, and acknowledge the security policy at least every 12 months.
- **PCI DSS 12.6.3.1** (Requirement 12: Support Information Security with Organizational Policies and Programs): Training covers threats that could affect the CDE, including phishing and social engineering.
- **ISO 27001 A.6.3** (Information security awareness, education and training): Staff receive appropriate awareness, education and training, with regular updates.
- **NIST CSF PR.AT-01** (PROTECT function, subcategory PR.AT-01): Personnel are provided with awareness and training so that they possess the knowledge and skills to perform general tasks with cybersecurity risks in mind *(official wording)*

**Why this rating:** High / 1–3 Months: phishing is a top entry route into banks; a full programme (content, simulations, tracking) takes weeks to roll out.

**Likely TA follow-ups:**

- *Q: How often is training required?*  
  A: PCI DSS 12.6.3: on hire and at least once every 12 months. 12.6.3.1 requires the content to cover phishing and social engineering.
- *Q: Why role-specific training for tellers and call centres?*  
  A: They are targeted with fake customer calls and fake transfer requests. ISO A.6.3 asks for training appropriate to the role.
- *Q: Is a phishing simulation mandatory?*  
  A: Not explicitly in PCI DSS, but it is the best way to measure whether training works; 5.4.1 separately requires technical anti-phishing mechanisms.

**Sounds compliant:** "Completion is 98%; quarterly simulations show click rate fell from 14% to 4%; tellers have a fraud-call module."  
**Sounds non-compliant:** "We send a security email once a year."

## 4. Unique user IDs & strong passwords

*Access Control & Identity Management · Risk: High · Urgency: 1–2 Weeks · Owner: IAM*

**Audit question:** Does every user have a unique ID, are shared accounts used only by documented, time-limited exception, and do passwords have at least 12 characters with lockout after no more than 10 failed attempts?

**In plain language:** Each person logs in with their own ID so every action can be traced, and passwords are long enough and lock after repeated wrong guesses.

**What the cited controls require:**

- **PCI DSS 8.2.1** (Requirement 8: Identify Users and Authenticate Access): Every user gets a unique ID before accessing system components or cardholder data.
- **PCI DSS 8.2.2** (Requirement 8: Identify Users and Authenticate Access): Shared, group or generic accounts are used only when necessary, as a documented, time-limited, management-approved exception with individual identity confirmed.
- **PCI DSS 8.3.4** (Requirement 8: Identify Users and Authenticate Access): Failed logins are limited: the ID is locked after no more than 10 attempts, for at least 30 minutes or until identity is confirmed.
- **PCI DSS 8.3.6** (Requirement 8: Identify Users and Authenticate Access): Passwords are at least 12 characters (8 if the system cannot support 12) and contain both letters and numbers.
- **ISO 27001 A.5.16** (Identity management): The full life cycle of identities is managed.
- **ISO 27001 A.5.17** (Authentication information): Allocation and management of authentication information such as passwords is controlled.
- **NIST CSF PR.AA-01** (PROTECT function, subcategory PR.AA-01): Identities and credentials for authorized users, services, and hardware are managed by the organization *(official wording)*

**Why this rating:** High / 1–2 Weeks: shared IDs destroy accountability for fraud; fixing settings and removing shared accounts is quick.

**Likely TA follow-ups:**

- *Q: Are shared accounts ever allowed?*  
  A: PCI DSS 8.2.2 allows them only when necessary, as a documented, time-limited, management-approved exception with individual identity confirmed before use.
- *Q: What exactly are the password rules?*  
  A: PCI DSS 8.3.6: at least 12 characters (8 if the system can't support 12), letters and numbers. 8.3.4: lock after no more than 10 failed attempts, for at least 30 minutes or until identity is confirmed.
- *Q: What does ISO add?*  
  A: A.5.16 manages the whole identity life cycle; A.5.17 controls how authentication information such as passwords is issued and handled.

**Sounds compliant:** "Every user has a personal ID; the only shared account is a break-glass admin in a vault with approval; GPO enforces 12 characters and lockout after 6 tries for 30 minutes."  
**Sounds non-compliant:** "Branch tellers share 'teller1' on the night shift; minimum password length is 8."

## 5. Multi-factor authentication (MFA)

*Access Control & Identity Management · Risk: High · Urgency: Immediate · Owner: IAM*

**Audit question:** Is MFA enforced for all non-console access into the cardholder data environment, all administrative access, and all remote access?

**In plain language:** Logging in needs a second factor (token, app, biometric) on top of the password, for card-system access, admin access and remote access.

**Acronyms:** MFA = Multi-factor authentication: login needs two or more different factor types (e.g. password + phone).; VPN = Virtual private network: encrypted tunnel for remote access.

**What the cited controls require:**

- **PCI DSS 8.4.1** (Requirement 8: Identify Users and Authenticate Access): MFA is required for all non-console access into the CDE by personnel with administrative access.
- **PCI DSS 8.4.2** (Requirement 8: Identify Users and Authenticate Access): MFA is required for all non-console access into the CDE, for every user (mandatory since 31 March 2025).
- **PCI DSS 8.4.3** (Requirement 8: Identify Users and Authenticate Access): MFA is required for all remote network access from outside the entity's network that could reach or affect the CDE.
- **PCI DSS 8.5.1** (Requirement 8: Identify Users and Authenticate Access): MFA systems resist replay, cannot be bypassed (except documented, approved, time-limited exceptions), use at least two different factor types and need all factors to succeed.
- **ISO 27001 A.8.5** (Secure authentication): Secure authentication technologies and procedures are implemented.
- **NIST CSF PR.AA-03** (PROTECT function, subcategory PR.AA-03): Users, services, and hardware are authenticated *(official wording)*

**Why this rating:** High / Immediate: stolen passwords are the most common way in, and PCI DSS 8.4.2 has been mandatory for every user since 31 March 2025, so a gap is a current compliance failure.

**Likely TA follow-ups:**

- *Q: Does PCI require MFA for everyone or only admins?*  
  A: 8.4.1 covers admins; 8.4.2 (since 31 March 2025) covers all non-console access into the CDE for every user; 8.4.3 covers all remote access from outside the network.
- *Q: What does 'non-console' mean?*  
  A: Access over a network, as opposed to sitting physically at the machine's own keyboard and screen.
- *Q: What makes MFA strong enough?*  
  A: PCI DSS 8.5.1: resistant to replay, cannot be bypassed without a documented approved exception, at least two different factor types, and all factors must succeed.

**Sounds compliant:** "All VPN and CDE logins use password + authenticator app; admins can't bypass it; the one exception expires next month."  
**Sounds non-compliant:** "MFA is on VPN only; inside the office, card-system users log in with a password."

## 6. Least privilege & role-based access

*Access Control & Identity Management · Risk: High · Urgency: 1–2 Weeks · Owner: IAM*

**Audit question:** Is access granted by job role (teller, loan officer, branch manager) on a least-privilege basis, with documented approval?

**In plain language:** People only get the access their job needs (teller vs loan officer vs manager), and every access grant is approved.

**What the cited controls require:**

- **PCI DSS 7.2.1** (Requirement 7: Restrict Access by Business Need to Know): An access-control model grants access by business need, job function and least privilege.
- **PCI DSS 7.2.2** (Requirement 7: Restrict Access by Business Need to Know): Access, including privileged access, is assigned by job classification and function with the least privileges needed.
- **ISO 27001 A.5.15** (Access control): Rules for physical and logical access are set and applied based on business and security requirements.
- **ISO 27001 A.8.3** (Information access restriction): Access to information is restricted according to the access-control policy.
- **NIST CSF PR.AA-05** (PROTECT function, subcategory PR.AA-05): Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties *(official wording)*

**Why this rating:** High / 1–2 Weeks: excess privilege multiplies fraud and breach damage; a role review and clean-up can be done within weeks.

**Likely TA follow-ups:**

- *Q: Where does PCI require least privilege?*  
  A: 7.2.1 requires an access-control model based on job function and least privilege; 7.2.2 assigns access by job classification with least privileges.
- *Q: Why transaction limits per role?*  
  A: They cap the damage a single user (or stolen account) can do; this supports PR.AA-05 (least privilege).
- *Q: What's the ISO equivalent?*  
  A: A.5.15 access-control rules and A.8.3 information access restriction.

**Sounds compliant:** "Our role matrix maps each banking role to system roles; all 10 samples matched and had manager approval."  
**Sounds non-compliant:** "New staff get a copy of a colleague's access." (access cloning)

## 7. Joiners, movers, leavers & access reviews

*Access Control & Identity Management · Risk: High · Urgency: Immediate · Owner: IAM + HR*

**Audit question:** Is access removed immediately when staff leave, are inactive accounts disabled within 90 days, and is all access reviewed at least every six months?

**In plain language:** Access is added, changed and removed as people join, move and leave, and is reviewed regularly.

**What the cited controls require:**

- **PCI DSS 7.2.4** (Requirement 7: Restrict Access by Business Need to Know): All user accounts and privileges, including third-party accounts, are reviewed at least every six months and management confirms they remain appropriate.
- **PCI DSS 8.2.5** (Requirement 8: Identify Users and Authenticate Access): Access for users who leave is revoked immediately.
- **PCI DSS 8.2.6** (Requirement 8: Identify Users and Authenticate Access): Inactive user accounts are removed or disabled within 90 days of inactivity.
- **ISO 27001 A.5.18** (Access rights): Access rights are granted, reviewed, changed and removed in line with the access-control policy.
- **NIST CSF PR.AA-05** (PROTECT function, subcategory PR.AA-05): Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties *(official wording)*

**Why this rating:** High / Immediate: active accounts of people who have left are an open door right now; disabling them is fast.

**Likely TA follow-ups:**

- *Q: How fast must leavers lose access?*  
  A: PCI DSS 8.2.5: immediately.
- *Q: What about inactive accounts?*  
  A: PCI DSS 8.2.6: removed or disabled within 90 days of inactivity.
- *Q: How often are reviews required?*  
  A: PCI DSS 7.2.4: all user accounts and privileges, including third-party accounts, at least once every six months.

**Sounds compliant:** "HR leavers feed IAM automatically; the leaver-vs-active report is empty; the last access review was signed off in October."  
**Sounds non-compliant:** "We remove access when the manager raises a ticket." (found 4 leavers still active)

## 8. Privileged access management

*Access Control & Identity Management · Risk: High · Urgency: 1–2 Weeks · Owner: IAM*

**Audit question:** How are privileged accounts (domain admins, DBAs, core banking admins) controlled, and are all their actions logged?

**In plain language:** Admin accounts are few, justified, separate from everyday accounts, protected (vault, recording) and everything they do is logged.

**What the cited controls require:**

- **ISO 27001 A.8.2** (Privileged access rights): Allocation and use of privileged access rights are restricted and managed.
- **PCI DSS 7.2.2** (Requirement 7: Restrict Access by Business Need to Know): Access, including privileged access, is assigned by job classification and function with the least privileges needed.
- **PCI DSS 8.4.1** (Requirement 8: Identify Users and Authenticate Access): MFA is required for all non-console access into the CDE by personnel with administrative access.
- **PCI DSS 10.2.1.2** (Requirement 10: Log and Monitor All Access): Audit logs record every action taken by anyone with administrative access.
- **NIST CSF PR.AA-05** (PROTECT function, subcategory PR.AA-05): Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties *(official wording)*

**Why this rating:** High / 1–2 Weeks: one compromised admin can take over the bank; reducing and vaulting admin accounts can start immediately.

**Likely TA follow-ups:**

- *Q: Which PCI requirement logs admin actions?*  
  A: 10.2.1.2: audit logs capture all actions by anyone with administrative access.
- *Q: Why separate admin and daily accounts?*  
  A: So that a phishing email opened while browsing can't directly use admin rights; supports ISO A.8.2 privileged access rights.
- *Q: Does PCI require a password vault?*  
  A: Not by name. A vault and session recording are good practice to meet A.8.2 and least privilege (7.2.2).

**Sounds compliant:** "We have 14 domain admins, each justified; they use separate -adm accounts via a PAM vault with session recording."  
**Sounds non-compliant:** "About 60 people are domain admins, mostly IT staff using their normal account."

## 9. Segregation of duties (maker-checker)

*Access Control & Identity Management · Risk: High · Urgency: 1–2 Weeks · Owner: IAM + Operations*

**Audit question:** Are conflicting duties separated? For example, can the same person create and approve a payment, and can developers deploy to production?

**In plain language:** No single person can complete a sensitive process alone: one creates a payment, another approves; developers can't push code to production themselves.

**What the cited controls require:**

- **ISO 27001 A.5.3** (Segregation of duties): Conflicting duties and areas of responsibility are separated.
- **PCI DSS 6.5.4** (Requirement 6: Develop and Maintain Secure Systems and Software): Roles and functions are separated between pre-production and production so only reviewed, approved changes reach production.
- **NIST CSF PR.AA-05** (PROTECT function, subcategory PR.AA-05): Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties *(official wording)*

**Why this rating:** High / 1–2 Weeks: segregation of duties is the main defence against insider fraud.

**Likely TA follow-ups:**

- *Q: Which PCI requirement covers this?*  
  A: Only partly: PCI DSS 6.5.4 separates roles between pre-production and production so only reviewed changes reach production. The payment maker-checker part comes from ISO A.5.3 and NIST PR.AA-05.
- *Q: What is maker-checker?*  
  A: A control where one person enters a transaction (maker) and a different person approves it (checker).
- *Q: What if the bank is too small to separate duties?*  
  A: Use compensating controls: supervisory review, detailed logging and after-the-fact reconciliation.

**Sounds compliant:** "Payments above zero need a second approver in a different role; developers have read-only production access."  
**Sounds non-compliant:** "Branch managers can create and approve their own transfers."

## 10. Physical access to data centres & server rooms

*Access Control & Identity Management · Risk: Medium · Urgency: 1–3 Months · Owner: Facilities + IT Ops*

**Audit question:** Is access to data centres and server rooms controlled by badge, logged, and monitored by CCTV with footage kept for at least 3 months?

**In plain language:** Data centres and server rooms are locked, entry is by personal badge and logged, CCTV watches entry points and footage is kept long enough to investigate.

**What the cited controls require:**

- **PCI DSS 9.2.1** (Requirement 9: Restrict Physical Access to Cardholder Data): Facility entry controls restrict physical access to systems in the CDE.
- **PCI DSS 9.2.1.1** (Requirement 9: Restrict Physical Access to Cardholder Data): Individual physical access to sensitive areas is monitored by cameras or access-control mechanisms, protected from tampering, reviewed, and the data kept for at least three months.
- **PCI DSS 9.3.1** (Requirement 9: Restrict Physical Access to Cardholder Data): Procedures authorise and manage staff physical access to the CDE: identifying personnel, changing access, revoking badges.
- **ISO 27001 A.7.1** (Physical security perimeters): Security perimeters protect areas holding information and assets.
- **ISO 27001 A.7.2** (Physical entry): Secure areas are protected by entry controls.
- **ISO 27001 A.7.4** (Physical security monitoring): Premises are continuously monitored for unauthorised physical access.
- **NIST CSF PR.AA-06** (PROTECT function, subcategory PR.AA-06): Physical access to assets is managed, monitored, and enforced commensurate with risk *(official wording)*

**Why this rating:** Medium / 1–3 Months: important, but banks usually have basic physical security; improvements (CCTV retention, badge clean-up) take weeks.

**Likely TA follow-ups:**

- *Q: Where does the 3-month CCTV figure come from?*  
  A: PCI DSS 9.2.1.1: individual physical access to sensitive areas is monitored by cameras or access controls, and the data is stored for at least three months.
- *Q: What about visitors?*  
  A: PCI DSS 9.3.1 covers procedures for authorising and managing physical access; visitors should be logged, escorted and badged.
- *Q: Which NIST CSF subcategory?*  
  A: PR.AA-06: physical access to assets is managed, monitored and enforced commensurate with risk.

**Sounds compliant:** "Badge plus PIN at the data centre, CCTV kept 90 days, quarterly badge-list review."  
**Sounds non-compliant:** "CCTV overwrites after 14 days; the server room key is with the receptionist."

---
# Member 2: items 11–21

## 11. Network segmentation

*Network & Infrastructure Security · Risk: High · Urgency: 1–2 Weeks · Owner: NetSec*

**Audit question:** Are the cardholder data environment, core banking, the ATM network and SWIFT separated from the corporate network and the internet, with only necessary traffic allowed?

**In plain language:** Card systems, core banking, ATMs and SWIFT each sit in their own network zone, and only the traffic they need is allowed in or out.

**What the cited controls require:**

- **PCI DSS 1.3.1** (Requirement 1: Install and Maintain Network Security Controls): Inbound traffic to the cardholder data environment (CDE) is limited to what is necessary; everything else is explicitly denied.
- **PCI DSS 1.3.2** (Requirement 1: Install and Maintain Network Security Controls): Outbound traffic from the CDE is limited to what is necessary; everything else is explicitly denied.
- **PCI DSS 1.4.1** (Requirement 1: Install and Maintain Network Security Controls): Network security controls are placed between trusted and untrusted networks.
- **PCI DSS 11.4.5** (Requirement 11: Test Security of Systems and Networks Regularly): If segmentation is used to isolate the CDE, it is penetration-tested at least every 12 months and after changes to it.
- **ISO 27001 A.8.22** (Segregation of networks): Groups of services, users and systems are separated within the network.
- **NIST CSF PR.IR-01** (PROTECT function, subcategory PR.IR-01): Networks and environments are protected from unauthorized logical access and usage *(official wording)*

**Why this rating:** High / 1–2 Weeks: a flat network turns any phishing click into a path to payments; quick wins (blocking any-any rules) are possible within weeks.

**Likely TA follow-ups:**

- *Q: Is segmentation mandatory under PCI DSS?*  
  A: Not strictly, but without it the whole network is in PCI scope. 1.3.1/1.3.2 restrict inbound/outbound CDE traffic; if segmentation is used, 11.4.5 requires testing it at least every 12 months.
- *Q: Why isolate ATMs?*  
  A: ATMs are physically exposed and often run older operating systems; isolating them limits malware spread.
- *Q: Which ISO control?*  
  A: A.8.22 segregation of networks.

**Sounds compliant:** "The CDE, SWIFT and ATM networks are separate VLANs behind firewalls; last segmentation test in June passed."  
**Sounds non-compliant:** "Everything is on one internal network; we rely on the internet firewall."

## 12. Firewall rule review

*Network & Infrastructure Security · Risk: Medium · Urgency: 1–3 Months · Owner: NetSec*

**Audit question:** Are firewall and router rulesets documented, justified, and reviewed at least every six months?

**In plain language:** Firewall rules are written down, each has a reason, and they are cleaned up at least twice a year.

**What the cited controls require:**

- **PCI DSS 1.2.1** (Requirement 1: Install and Maintain Network Security Controls): Configuration standards for network security control (NSC) rulesets are defined, implemented and maintained.
- **PCI DSS 1.2.7** (Requirement 1: Install and Maintain Network Security Controls): NSC configurations are reviewed at least once every six months to confirm they are still relevant and effective.
- **ISO 27001 A.8.20** (Networks security): Networks and network devices are secured, managed and controlled.
- **NIST CSF PR.IR-01** (PROTECT function, subcategory PR.IR-01): Networks and environments are protected from unauthorized logical access and usage *(official wording)*

**Why this rating:** Medium / 1–3 Months: stale rules are a real but slower-burning risk; a review cycle can be set up within the quarter.

**Likely TA follow-ups:**

- *Q: How often must rules be reviewed?*  
  A: PCI DSS 1.2.7: at least once every six months.
- *Q: What does 1.2.1 add?*  
  A: Configuration standards for network security control rulesets must be defined, implemented and maintained.
- *Q: What's an any-any rule?*  
  A: A rule allowing any source to reach any destination: effectively no filtering.

**Sounds compliant:** "Rule reviews were done in May and November; each rule has a ticket and owner."  
**Sounds non-compliant:** "We don't remove rules in case something breaks."

## 13. Secure configuration & vendor defaults

*Network & Infrastructure Security · Risk: High · Urgency: 1–2 Weeks · Owner: IT Ops*

**Audit question:** Are all systems hardened to a configuration standard (e.g. CIS Benchmarks), with vendor default accounts and passwords removed or changed?

**In plain language:** Every server, device and ATM is built from a hardened template, and default vendor passwords are changed or the accounts disabled.

**Acronyms:** CIS = Center for Internet Security, publisher of the CIS Benchmarks hardening guides.

**What the cited controls require:**

- **PCI DSS 2.2.1** (Requirement 2: Apply Secure Configurations to All System Components): Configuration (hardening) standards are developed, applied and kept current for all system components, consistent with industry-accepted benchmarks.
- **PCI DSS 2.2.2** (Requirement 2: Apply Secure Configurations to All System Components): Vendor default accounts are either disabled/removed or, if used, their default password is changed.
- **ISO 27001 A.8.9** (Configuration management): Security configurations of hardware, software, services and networks are set, documented, monitored and reviewed.
- **NIST CSF PR.PS-01** (PROTECT function, subcategory PR.PS-01): Configuration management practices are established and applied *(official wording)*

**Why this rating:** High / 1–2 Weeks: default credentials are trivially exploited; checking and changing them is fast.

**Likely TA follow-ups:**

- *Q: What does PCI say about defaults?*  
  A: 2.2.2: vendor default accounts are removed/disabled, or if used their default password is changed.
- *Q: Is CIS mandatory?*  
  A: No. PCI DSS 2.2.1 requires standards consistent with industry-accepted hardening guidance; CIS Benchmarks are a common example.
- *Q: What is configuration drift?*  
  A: Systems slowly moving away from the approved baseline; detection tools alert when that happens (supports ISO A.8.9).

**Sounds compliant:** "We use CIS Level 1 baselines; our scanner shows 96% compliance; no default credentials found."  
**Sounds non-compliant:** "ATMs still use the vendor's maintenance password."

## 14. Protecting online banking web apps

*Network & Infrastructure Security · Risk: High · Urgency: Immediate · Owner: NetSec + AppDev*

**Audit question:** Are online banking and other internet-facing web apps and APIs protected by an automated solution such as a web application firewall (WAF) in blocking mode with alerting?

**In plain language:** Internet-facing banking apps and APIs sit behind a web application firewall that actively blocks attacks and alerts the SOC.

**Acronyms:** SOC = Security operations centre: team that monitors alerts and responds to incidents.; WAF = Web application firewall: filters and blocks attacks against web apps.

**What the cited controls require:**

- **PCI DSS 6.4.2** (Requirement 6: Develop and Maintain Secure Systems and Software): Public-facing web applications are protected by an automated technical solution (e.g. a WAF) that continuously detects and prevents web attacks, is kept current, logs and blocks or alerts (mandatory since 31 March 2025; replaced 6.4.1).
- **ISO 27001 A.8.26** (Application security requirements): Security requirements are identified and approved when developing or acquiring applications.
- **NIST CSF PR.IR-01** (PROTECT function, subcategory PR.IR-01): Networks and environments are protected from unauthorized logical access and usage *(official wording)*

**Why this rating:** High / Immediate: online banking is the most exposed surface, and PCI DSS 6.4.2 has been mandatory since 31 March 2025.

**Likely TA follow-ups:**

- *Q: Why not cite 6.4.1?*  
  A: 6.4.1 allowed either annual app reviews or an automated solution; it was superseded by 6.4.2 on 31 March 2025, which requires the automated solution.
- *Q: Is monitor-only mode enough?*  
  A: No. 6.4.2 requires the solution to detect and prevent attacks, so it must block (or be configured to block) and alert.
- *Q: Which ISO control?*  
  A: A.8.26 application security requirements: security requirements are set when building or buying applications.

**Sounds compliant:** "All public apps and mobile APIs are behind the WAF in blocking mode; alerts go to the SIEM."  
**Sounds non-compliant:** "The WAF is in learning mode on internet banking; the mobile API isn't behind it."

## 15. SWIFT environment protection

*Network & Infrastructure Security · Risk: High · Urgency: Immediate · Owner: Treasury Ops + NetSec*

**Audit question:** Is the SWIFT infrastructure in a secure zone separated from general IT, are transaction business controls in place, and has the annual SWIFT security attestation (KYC-SA) been submitted?

**In plain language:** SWIFT systems are isolated in a secure zone, payment transactions have business controls (limits, out-of-hours checks, reconciliation), and the bank attests its compliance to SWIFT each year.

**Acronyms:** KYC-SA = Know Your Customer – Security Attestation: Swift's annual self-attestation of compliance with the CSCF.

**What the cited controls require:**

- **SWIFT CSCF 1.1** (Swift Environment Protection): Mandatory control: the local Swift infrastructure is placed in a secure zone, segregated from the general IT environment and the internet, with restricted and controlled connections in and out.
- **SWIFT CSCF 2.9** (Transaction Business Controls): Mandatory control: business controls (e.g. limits, out-of-hours and unusual-activity checks, reconciliation) restrict Swift transaction activity to what is validated and expected, so fraudulent payments are detected or stopped.
- **ISO 27001 A.8.22** (Segregation of networks): Groups of services, users and systems are separated within the network.
- **NIST CSF PR.IR-01** (PROTECT function, subcategory PR.IR-01): Networks and environments are protected from unauthorized logical access and usage *(official wording)*

**Why this rating:** High / Immediate: SWIFT is where large-value fraud happens; the Bangladesh Bank case shows the impact.

**Likely TA follow-ups:**

- *Q: What are CSCF 1.1 and 2.9?*  
  A: 1.1 Swift Environment Protection: segregate the local Swift infrastructure in a secure zone. 2.9 Transaction Business Controls: restrict transaction activity to validated, expected patterns. Both are mandatory in CSCF v2026.
- *Q: What is KYC-SA?*  
  A: The KYC Security Attestation: the application where Swift users attest each year to their compliance with the CSCF mandatory controls; counterparties can see it.
- *Q: What happened at Bangladesh Bank?*  
  A: In February 2016, attackers used the bank's compromised SWIFT environment to send fraudulent instructions; about US$81 million reached accounts in the Philippines.

**Sounds compliant:** "SWIFT runs in a dedicated zone with jump servers; our KYC-SA was submitted in July with all mandatory controls compliant."  
**Sounds non-compliant:** "SWIFT operators use their normal email PCs; we haven't checked the attestation status."

## 16. Asset inventory

*Asset & Vulnerability Management · Risk: Medium · Urgency: 1–3 Months · Owner: IT Ops*

**Audit question:** Is there a complete, current inventory of hardware, software and in-house applications, including ATMs, POS terminals and cloud assets, with a named owner for each?

**In plain language:** A complete list of every device, application and cloud asset, each with an owner and criticality.

**What the cited controls require:**

- **PCI DSS 12.5.1** (Requirement 12: Support Information Security with Organizational Policies and Programs): An inventory of in-scope system components, with a description of each one's function, is kept current.
- **PCI DSS 6.3.2** (Requirement 6: Develop and Maintain Secure Systems and Software): An inventory of bespoke/custom software and its third-party components is kept to support vulnerability and patch management.
- **ISO 27001 A.5.9** (Inventory of information and other associated assets): An inventory of information and related assets, with owners, is built and maintained.
- **NIST CSF ID.AM-01** (IDENTIFY function, subcategory ID.AM-01): Inventories of hardware managed by the organization are maintained *(official wording)*
- **NIST CSF ID.AM-02** (IDENTIFY function, subcategory ID.AM-02): Inventories of software, services, and systems managed by the organization are maintained *(official wording)*

**Why this rating:** Medium / 1–3 Months: foundational rather than directly exploitable; building a full inventory takes weeks.

**Likely TA follow-ups:**

- *Q: Which PCI requirements?*  
  A: 12.5.1 inventory of in-scope system components; 6.3.2 inventory of bespoke and custom software and its third-party components.
- *Q: Which NIST CSF subcategories?*  
  A: ID.AM-01 (hardware) and ID.AM-02 (software, services and systems).
- *Q: What is shadow IT?*  
  A: Technology used without IT approval (e.g. a team's own cloud app); it is unmanaged and unpatched.

**Sounds compliant:** "Our CMDB is fed by automated discovery; every asset has an owner and criticality."  
**Sounds non-compliant:** "Each department keeps its own spreadsheet."

## 17. Patch management

*Asset & Vulnerability Management · Risk: High · Urgency: Immediate · Owner: IT Ops*

**Audit question:** Are patches for critical vulnerabilities installed within one month of release, and are vulnerabilities ranked by risk?

**In plain language:** Security patches are applied fast, with the most critical within a month, and vulnerabilities are ranked by risk.

**What the cited controls require:**

- **PCI DSS 6.3.1** (Requirement 6: Develop and Maintain Secure Systems and Software): Security vulnerabilities are identified from recognised sources and given a risk ranking that at least flags high-risk and critical ones.
- **PCI DSS 6.3.3** (Requirement 6: Develop and Maintain Secure Systems and Software): Patches for critical vulnerabilities are installed within one month of release; other patches within a timeframe set by the entity's risk assessment.
- **ISO 27001 A.8.8** (Management of technical vulnerabilities): Information on technical vulnerabilities is obtained, exposure evaluated and action taken.
- **NIST CSF PR.PS-02** (PROTECT function, subcategory PR.PS-02): Software is maintained, replaced, and removed commensurate with risk *(official wording)*

**Why this rating:** High / Immediate: unpatched known vulnerabilities are the most common cause of breaches.

**Likely TA follow-ups:**

- *Q: What exactly does PCI 6.3.3 require?*  
  A: Patches for critical vulnerabilities installed within one month of release; others within a timeframe the bank sets based on risk.
- *Q: How are vulnerabilities ranked?*  
  A: PCI DSS 6.3.1: identified from recognised sources and given a risk ranking that at least flags high-risk and critical ones.
- *Q: What if a system can't be patched?*  
  A: Document the exception and apply compensating controls (isolation, extra monitoring) and plan replacement.

**Sounds compliant:** "Critical patches average 9 days; two exceptions have compensating controls."  
**Sounds non-compliant:** "Some ATMs still run an unsupported Windows version."

## 18. Vulnerability scanning

*Asset & Vulnerability Management · Risk: High · Urgency: 1–2 Weeks · Owner: CISO / Vulnerability Mgmt*

**Audit question:** Are internal scans performed at least every three months and external scans quarterly by a PCI Approved Scanning Vendor (ASV), with high/critical findings fixed and rescanned?

**In plain language:** Automated scans for known weaknesses run internally every quarter and externally every quarter by an approved scanning vendor, and findings are fixed and rescanned.

**Acronyms:** ASV = Approved Scanning Vendor: company approved by the PCI Council to run external scans.

**What the cited controls require:**

- **PCI DSS 11.3.1** (Requirement 11: Test Security of Systems and Networks Regularly): Internal vulnerability scans run at least every three months; high-risk and critical findings are fixed and confirmed by rescans.
- **PCI DSS 11.3.2** (Requirement 11: Test Security of Systems and Networks Regularly): External vulnerability scans run at least every three months by a PCI SSC Approved Scanning Vendor (ASV), with passing results.
- **ISO 27001 A.8.8** (Management of technical vulnerabilities): Information on technical vulnerabilities is obtained, exposure evaluated and action taken.
- **NIST CSF ID.RA-01** (IDENTIFY function, subcategory ID.RA-01): Vulnerabilities in assets are identified, validated, and recorded *(official wording)*

**Why this rating:** High / 1–2 Weeks: missed scans hide exploitable weaknesses; getting scans back on schedule is quick.

**Likely TA follow-ups:**

- *Q: Who may run external scans?*  
  A: PCI DSS 11.3.2 requires a PCI SSC Approved Scanning Vendor (ASV).
- *Q: How often?*  
  A: At least once every three months, for both internal (11.3.1) and external (11.3.2) scans.
- *Q: Why authenticated internal scans?*  
  A: A scan that logs in sees missing patches and settings an unauthenticated scan misses; PCI DSS 11.3.1.2 has required authenticated internal scanning since 31 March 2025.

**Sounds compliant:** "Four passing ASV scans this year; internal authenticated scans quarterly with rescans."  
**Sounds non-compliant:** "We missed Q2 because the scanner licence expired."

## 19. Penetration testing

*Asset & Vulnerability Management · Risk: Medium · Urgency: 1–3 Months · Owner: CISO*

**Audit question:** Are internal and external penetration tests done at least every 12 months and after significant changes, by independent qualified testers, including the online and mobile banking apps?

**In plain language:** Ethical hackers attack the bank's network and apps at least yearly and after big changes, to prove whether controls hold up.

**What the cited controls require:**

- **PCI DSS 11.4.1** (Requirement 11: Test Security of Systems and Networks Regularly): A documented penetration-testing methodology covers the CDE perimeter and critical systems, with qualified and organisationally independent testers.
- **PCI DSS 11.4.2** (Requirement 11: Test Security of Systems and Networks Regularly): Internal penetration testing is done at least every 12 months and after significant changes.
- **PCI DSS 11.4.3** (Requirement 11: Test Security of Systems and Networks Regularly): External penetration testing is done at least every 12 months and after significant changes.
- **ISO 27001 A.8.8** (Management of technical vulnerabilities): Information on technical vulnerabilities is obtained, exposure evaluated and action taken.
- **NIST CSF ID.IM-02** (IDENTIFY function, subcategory ID.IM-02): Improvements are identified from security tests and exercises, including those done in coordination with suppliers and relevant third parties *(official wording)*

**Why this rating:** Medium / 1–3 Months: important assurance, but scanning and patching cover the most urgent exposure; scheduling a test takes weeks.

**Likely TA follow-ups:**

- *Q: How often?*  
  A: PCI DSS 11.4.2 (internal) and 11.4.3 (external): at least once every 12 months and after significant changes.
- *Q: Who can do it?*  
  A: 11.4.1: qualified testers who are organisationally independent from the systems tested (internal or external).
- *Q: Why ID.IM-02?*  
  A: NIST CSF ID.IM-02: improvements are identified from security tests and exercises; pentest findings feed improvements.

**Sounds compliant:** "External firm tested in August including mobile banking; all highs retested and closed."  
**Sounds non-compliant:** "Our network team tests its own firewalls." (not independent)

## 20. Anti-malware / EDR & anti-phishing

*Asset & Vulnerability Management · Risk: High · Urgency: 1–2 Weeks · Owner: SOC + IT Ops*

**Audit question:** Is anti-malware or EDR (endpoint detection and response) installed on all at-risk systems and kept updated, and does email have anti-phishing protection?

**In plain language:** Every at-risk system runs up-to-date anti-malware/EDR that users can't switch off, and email is protected against phishing and spoofing.

**Acronyms:** DMARC = Email authentication policy that stops others sending mail as your domain (works with SPF and DKIM).; EDR = Endpoint detection and response: security agent that detects and stops attacks on laptops and servers.

**What the cited controls require:**

- **PCI DSS 5.2.1** (Requirement 5: Protect All Systems and Networks from Malicious Software): Anti-malware is deployed on all system components, except those shown by periodic evaluation to be not at risk.
- **PCI DSS 5.3.1** (Requirement 5: Protect All Systems and Networks from Malicious Software): The anti-malware solution is kept current through automatic updates.
- **PCI DSS 5.3.5** (Requirement 5: Protect All Systems and Networks from Malicious Software): Users cannot disable or alter anti-malware unless management documents and approves a time-limited exception.
- **PCI DSS 5.4.1** (Requirement 5: Protect All Systems and Networks from Malicious Software): Processes and automated mechanisms detect phishing and protect staff from it (mandatory since 31 March 2025).
- **ISO 27001 A.8.7** (Protection against malware): Malware protection is implemented and backed by user awareness.
- **NIST CSF DE.CM-09** (DETECT function, subcategory DE.CM-09): Computing hardware and software, runtime environments, and their data are monitored to find potentially adverse events *(official wording)*

**Why this rating:** High / 1–2 Weeks: ransomware and banking trojans are top threats; extending coverage is quick.

**Likely TA follow-ups:**

- *Q: Which systems need anti-malware?*  
  A: PCI DSS 5.2.1: all system components, except those shown by periodic evaluation not to be at risk.
- *Q: Can users disable it?*  
  A: 5.3.5: no, unless management documents and approves a time-limited exception.
- *Q: What are SPF/DKIM/DMARC?*  
  A: Email authentication records that stop attackers sending mail that appears to come from the bank's domain; they support 5.4.1 anti-phishing.

**Sounds compliant:** "EDR is on 99.6% of endpoints; agents are tamper-protected; DMARC is at p=reject."  
**Sounds non-compliant:** "EDR is missing on servers; DMARC is monitor-only."

## 21. Secure development & change management

*Asset & Vulnerability Management · Risk: Medium · Urgency: 1–3 Months · Owner: AppDev*

**Audit question:** Is in-house software such as the mobile banking app built with secure coding practices and code review, and do all production changes go through approved change control?

**In plain language:** In-house software (like the mobile app) is built securely and reviewed, and every production change is approved, tested and reversible.

**Acronyms:** SAST = Static application security testing: scans source code for security flaws.

**What the cited controls require:**

- **PCI DSS 6.2.1** (Requirement 6: Develop and Maintain Secure Systems and Software): Bespoke and custom software is developed securely, following industry standards, with security considered at every stage of the lifecycle.
- **PCI DSS 6.5.1** (Requirement 6: Develop and Maintain Secure Systems and Software): Production changes follow documented procedures: reason and impact, approval, testing, and a way back to a secure state if the change fails.
- **ISO 27001 A.8.25** (Secure development life cycle): Rules for secure development of software and systems are set and applied.
- **ISO 27001 A.8.28** (Secure coding): Secure coding principles are applied to software development.
- **ISO 27001 A.8.32** (Change management): Changes to information processing facilities and systems follow change-management procedures.
- **NIST CSF PR.PS-06** (PROTECT function, subcategory PR.PS-06): Secure software development practices are integrated, and their performance is monitored throughout the software development life cycle *(official wording)*

**Why this rating:** Medium / 1–3 Months: important but programme-level; improvements roll out over a quarter.

**Likely TA follow-ups:**

- *Q: What does PCI 6.5.1 require?*  
  A: Production changes follow procedures covering reason and impact, approval, testing and a rollback to a secure state.
- *Q: What is SAST?*  
  A: Static application security testing: scanning source code for vulnerabilities before release.
- *Q: Which ISO controls?*  
  A: A.8.25 secure development life cycle, A.8.28 secure coding, A.8.32 change management.

**Sounds compliant:** "Every merge needs peer review and passes SAST; CAB approves production changes with rollback plans."  
**Sounds non-compliant:** "Urgent fixes are pushed straight to production by the developer."

---
# Member 3: items 22–30

## 22. Data classification

*Data Protection & Encryption · Risk: Medium · Urgency: 1–3 Months · Owner: DPO*

**Audit question:** Is customer and bank data classified (e.g. Public, Internal, Confidential, Restricted) and labelled, with handling rules for each level?

**In plain language:** Data is labelled by sensitivity (public to restricted) with rules for how each level is handled, and the bank knows where its sensitive data is.

**What the cited controls require:**

- **ISO 27001 A.5.12** (Classification of information): Information is classified according to its security needs.
- **ISO 27001 A.5.13** (Labelling of information): Procedures label information in line with the classification scheme.
- **NIST CSF ID.AM-07** (IDENTIFY function, subcategory ID.AM-07): Inventories of data and corresponding metadata for designated data types are maintained *(official wording)*
- **NIST CSF ID.AM-05** (IDENTIFY function, subcategory ID.AM-05): Assets are prioritized based on classification, criticality, resources, and impact on the mission *(official wording)*

**Why this rating:** Medium / 1–3 Months: a foundation for other data controls; a classification programme takes time.

**Likely TA follow-ups:**

- *Q: Which ISO controls?*  
  A: A.5.12 classification of information and A.5.13 labelling of information.
- *Q: Which NIST CSF subcategories?*  
  A: ID.AM-07: inventories of data and metadata for designated data types; ID.AM-05: assets prioritised by classification and criticality.
- *Q: Why run data discovery?*  
  A: To find sensitive data in unexpected places (file shares, emails, logs) that the policy alone wouldn't reveal.

**Sounds compliant:** "Four-level scheme, enforced labels in email and documents, quarterly discovery scans."  
**Sounds non-compliant:** "We have a policy but nothing is labelled."

## 23. Encryption of data at rest

*Data Protection & Encryption · Risk: High · Urgency: Immediate · Owner: DPO + IT Ops*

**Audit question:** Are card numbers (PAN) and other sensitive customer data unreadable wherever stored (databases, backups, logs) through encryption, tokenization, hashing or truncation?

**In plain language:** Card numbers and sensitive data are unreadable wherever stored: encrypted, tokenized, hashed or truncated.

**Acronyms:** PAN = Primary account number: the long card number.

**What the cited controls require:**

- **PCI DSS 3.5.1** (Requirement 3: Protect Stored Account Data): The PAN is unreadable wherever it is stored, using strong cryptography with key management, tokenization, truncation or keyed hashing.
- **ISO 27001 A.8.24** (Use of cryptography): Rules for using cryptography, including key management, are defined and applied.
- **NIST CSF PR.DS-01** (PROTECT function, subcategory PR.DS-01): The confidentiality, integrity, and availability of data-at-rest are protected *(official wording)*

**Why this rating:** High / Immediate: clear-text card data turns any breach into mass card fraud.

**Likely TA follow-ups:**

- *Q: What methods does PCI accept?*  
  A: 3.5.1: one-way keyed hashes of the full PAN, truncation, index tokens, or strong cryptography with key management.
- *Q: Is full-disk encryption enough?*  
  A: Only on removable media; on servers PCI DSS 3.5.1.2 needs another mechanism too. Laptop full-disk encryption is still good practice.
- *Q: Which NIST CSF subcategory?*  
  A: PR.DS-01: confidentiality, integrity and availability of data at rest are protected.

**Sounds compliant:** "PAN is tokenized everywhere except the HSM-protected vault; log scans find no PANs."  
**Sounds non-compliant:** "The data warehouse holds full card numbers in clear text."

## 24. Encryption of data in transit

*Data Protection & Encryption · Risk: High · Urgency: 1–2 Weeks · Owner: NetSec*

**Audit question:** Is sensitive data encrypted in transit with strong cryptography (e.g. TLS 1.2 or higher), with weak protocols disabled and certificates valid?

**In plain language:** Sensitive data is encrypted whenever it travels, using strong, current protocols and valid certificates.

**Acronyms:** TLS = Transport Layer Security: the protocol that encrypts web and API traffic.

**What the cited controls require:**

- **PCI DSS 4.2.1** (Requirement 4: Protect Cardholder Data with Strong Cryptography During Transmission): Strong cryptography protects the PAN when it travels over open, public networks: only trusted keys/certificates, no insecure protocol versions, valid certificates.
- **ISO 27001 A.8.24** (Use of cryptography): Rules for using cryptography, including key management, are defined and applied.
- **ISO 27001 A.5.14** (Information transfer): Rules, procedures or agreements protect information transferred inside the organisation and with external parties.
- **NIST CSF PR.DS-02** (PROTECT function, subcategory PR.DS-02): The confidentiality, integrity, and availability of data-in-transit are protected *(official wording)*

**Why this rating:** High / 1–2 Weeks: interception exposes credentials and card data; disabling weak protocols is quick.

**Likely TA follow-ups:**

- *Q: Does PCI require TLS 1.2?*  
  A: PCI DSS 4.2.1 requires strong cryptography and no insecure protocol versions; it doesn't name a version. TLS 1.2+ is the accepted practice, which is why the question says 'e.g.'.
- *Q: Why check internal links?*  
  A: ATM-to-switch and branch links may cross shared or carrier networks; ISO A.5.14 covers protecting information in transfer.
- *Q: What is a certificate inventory for?*  
  A: To track every certificate and its expiry so services don't fail or fall back to insecure settings.

**Sounds compliant:** "TLS 1.2+ only, scans show grade A; ATM links use IPsec; certificates tracked with 30-day alerts."  
**Sounds non-compliant:** "Internet banking still accepts TLS 1.0 for old browsers."

## 25. Cryptographic key management

*Data Protection & Encryption · Risk: High · Urgency: 1–3 Months · Owner: CISO + IT Ops*

**Audit question:** Are encryption keys generated, stored, rotated and retired under documented procedures, using HSMs (hardware security modules) and split knowledge / dual control for manual key operations?

**In plain language:** Encryption keys are created, stored, changed and retired under strict procedures, kept in tamper-resistant HSMs, and no one person ever holds a whole key.

**What the cited controls require:**

- **PCI DSS 3.6.1** (Requirement 3: Protect Stored Account Data): Procedures protect the cryptographic keys that protect stored account data against disclosure and misuse (few custodians, separate key-encrypting keys, few storage locations).
- **PCI DSS 3.7.1** (Requirement 3: Protect Stored Account Data): Key-management procedures cover generating strong cryptographic keys.
- **PCI DSS 3.7.2** (Requirement 3: Protect Stored Account Data): Key-management procedures cover distributing keys securely.
- **PCI DSS 3.7.3** (Requirement 3: Protect Stored Account Data): Key-management procedures cover storing keys securely.
- **PCI DSS 3.7.4** (Requirement 3: Protect Stored Account Data): Keys are changed at the end of their defined cryptoperiod.
- **PCI DSS 3.7.5** (Requirement 3: Protect Stored Account Data): Keys are retired, replaced or destroyed at the end of their cryptoperiod or when weakened or compromised, and retired keys are not used to encrypt.
- **PCI DSS 3.7.6** (Requirement 3: Protect Stored Account Data): Manual clear-text key operations are done under split knowledge and dual control.
- **ISO 27001 A.8.24** (Use of cryptography): Rules for using cryptography, including key management, are defined and applied.
- **NIST CSF PR.DS-01** (PROTECT function, subcategory PR.DS-01): The confidentiality, integrity, and availability of data-at-rest are protected *(official wording)*

**Why this rating:** High / 1–3 Months: key compromise defeats all encryption; procedure improvements take weeks to plan.

**Likely TA follow-ups:**

- *Q: What is split knowledge and dual control?*  
  A: Split knowledge: each person holds only part of a key. Dual control: two people must act together. PCI DSS 3.7.6 requires both for manual clear-text key operations.
- *Q: What is a cryptoperiod?*  
  A: The time a key may be used before it must be changed (3.7.4).
- *Q: What happens to old keys?*  
  A: 3.7.5: retired, replaced or destroyed at end of cryptoperiod or if compromised; retired keys aren't used to encrypt.

**Sounds compliant:** "Keys live in HSMs; key ceremonies need two custodians each holding a component; rotation is annual."  
**Sounds non-compliant:** "The database encryption key is in a config file on the server."

## 26. Data retention & sensitive authentication data

*Data Protection & Encryption · Risk: High · Urgency: Immediate · Owner: DPO*

**Audit question:** Is data kept only as long as needed and then securely deleted, and is sensitive authentication data (CVV, full track data, PIN) never stored after authorization?

**In plain language:** Data is deleted when no longer needed, and sensitive authentication data (CVV, track data, PIN) is never kept after a card payment is authorised.

**Acronyms:** CVV = Card verification value: the 3–4 digit code on the card.

**What the cited controls require:**

- **PCI DSS 3.2.1** (Requirement 3: Protect Stored Account Data): Stored account data is kept to a minimum through retention and disposal rules, with a check at least every three months that expired data has been securely deleted.
- **PCI DSS 3.3.1** (Requirement 3: Protect Stored Account Data): Sensitive authentication data (full track data, card verification code, PIN/PIN block) is not kept after authorization, even if encrypted.
- **ISO 27001 A.8.10** (Information deletion): Information is deleted when it is no longer required.
- **NIST CSF PR.DS-01** (PROTECT function, subcategory PR.DS-01): The confidentiality, integrity, and availability of data-at-rest are protected *(official wording)*

**Why this rating:** High / Immediate: stored CVV or track data lets attackers clone cards directly, and storing it is prohibited.

**Likely TA follow-ups:**

- *Q: Is it OK to store CVV encrypted?*  
  A: No. PCI DSS 3.3.1: sensitive authentication data is not retained after authorization, even if encrypted.
- *Q: Where does the three-month purge come from?*  
  A: PCI DSS 3.2.1 requires verification at least every three months that data past its retention period has been securely deleted.
- *Q: Which ISO control?*  
  A: A.8.10 information deletion.

**Sounds compliant:** "Retention is 13 months for PAN, quarterly purge job verified, discovery scans find no CVV."  
**Sounds non-compliant:** "Call-centre recordings capture customers reading out CVV codes."

## 27. Card number masking & data loss prevention (DLP)

*Data Protection & Encryption · Risk: Medium · Urgency: 1–3 Months · Owner: DPO + SOC*

**Audit question:** Are card numbers masked on screens and reports (showing at most the BIN and last four digits) unless there is a business need, and do DLP controls stop customer data leaving via email, USB or cloud?

**In plain language:** Card numbers are masked on screens unless someone truly needs the full number, and DLP stops customer data leaving by email, USB or cloud.

**Acronyms:** BIN = Bank identification number: the first 6 or 8 digits of a card number.; DLP = Data loss prevention: tools that detect and block sensitive data leaving the organisation.

**What the cited controls require:**

- **PCI DSS 3.4.1** (Requirement 3: Protect Stored Account Data): The card number (PAN) is masked when displayed: the BIN and last four digits are the most shown, unless a person has a documented business need to see more.
- **ISO 27001 A.8.11** (Data masking): Data masking is used according to access-control policy and business needs.
- **ISO 27001 A.8.12** (Data leakage prevention): Measures prevent leakage of sensitive information from systems, networks and devices.
- **NIST CSF PR.DS-01** (PROTECT function, subcategory PR.DS-01): The confidentiality, integrity, and availability of data-at-rest are protected *(official wording)*

**Why this rating:** Medium / 1–3 Months: reduces insider and accidental leaks; tuning DLP takes time.

**Likely TA follow-ups:**

- *Q: How much of the card number can be shown?*  
  A: PCI DSS 3.4.1: at most the BIN and last four digits, unless there's a documented business need. The BIN is 6 or 8 digits.
- *Q: Which ISO controls?*  
  A: A.8.11 data masking and A.8.12 data leakage prevention.
- *Q: Why test by emailing a card number?*  
  A: It proves the DLP rule actually blocks or alerts instead of only existing on paper.

**Sounds compliant:** "Agents see BIN + last 4; DLP blocked our test email and alerted the SOC."  
**Sounds non-compliant:** "Agents see full card numbers; USB drives work on all PCs."

## 28. Audit logging

*Logging, Monitoring & Detection · Risk: High · Urgency: 1–2 Weeks · Owner: SOC + IT Ops*

**Audit question:** Are audit logs enabled on all critical systems, protected from modification, time-synchronised, and kept for at least 12 months (3 months immediately available)?

**In plain language:** Logs are switched on for all critical systems, protected from tampering, time-synchronised and kept for a year.

**Acronyms:** NTP = Network Time Protocol: keeps system clocks in sync.

**What the cited controls require:**

- **PCI DSS 10.2.1** (Requirement 10: Log and Monitor All Access): Audit logs are enabled and active for all system components and cardholder data.
- **PCI DSS 10.3.2** (Requirement 10: Log and Monitor All Access): Audit log files are protected so individuals cannot modify them.
- **PCI DSS 10.5.1** (Requirement 10: Log and Monitor All Access): Audit log history is kept for at least 12 months, with the most recent three months immediately available.
- **PCI DSS 10.6.1** (Requirement 10: Log and Monitor All Access): System clocks are synchronised using time-synchronisation technology.
- **ISO 27001 A.8.15** (Logging): Logs of activities, exceptions and events are produced, stored, protected and analysed.
- **ISO 27001 A.8.17** (Clock synchronization): System clocks are synchronised to approved time sources.
- **NIST CSF PR.PS-04** (PROTECT function, subcategory PR.PS-04): Log records are generated and made available for continuous monitoring *(official wording)*

**Why this rating:** High / 1–2 Weeks: without logs there is no detection or investigation; enabling and centralising is quick.

**Likely TA follow-ups:**

- *Q: How long must logs be kept?*  
  A: PCI DSS 10.5.1: at least 12 months, with the most recent three months immediately available.
- *Q: Why time sync?*  
  A: PCI DSS 10.6.1 and ISO A.8.17: without synchronised clocks, events from different systems can't be put in order during an investigation.
- *Q: How are logs protected?*  
  A: 10.3.2: protected so individuals can't modify them (e.g. central SIEM, write-once storage).

**Sounds compliant:** "All critical systems send logs to the SIEM; 400-day retention; NTP from internal stratum-1 servers."  
**Sounds non-compliant:** "Logs are local on each server and overwrite after 30 days."

## 29. Log review / SIEM / SOC

*Logging, Monitoring & Detection · Risk: High · Urgency: 1–2 Weeks · Owner: SOC*

**Audit question:** Are security logs reviewed at least daily using automated tools (SIEM), with a 24/7 SOC (security operations centre) and defined escalation?

**In plain language:** Logs are reviewed every day by automated tools (SIEM) and a 24/7 SOC that escalates real incidents.

**Acronyms:** SIEM = Security information and event management: central system that collects and correlates logs and raises alerts.; SOC = Security operations centre: team that monitors alerts and responds to incidents.

**What the cited controls require:**

- **PCI DSS 10.4.1** (Requirement 10: Log and Monitor All Access): Security events and logs of critical and CDE systems are reviewed at least once daily.
- **PCI DSS 10.4.1.1** (Requirement 10: Log and Monitor All Access): Automated mechanisms are used to review audit logs (mandatory since 31 March 2025).
- **ISO 27001 A.8.16** (Monitoring activities): Networks, systems and applications are monitored for anomalous behaviour.
- **NIST CSF DE.AE-02** (DETECT function, subcategory DE.AE-02): Potentially adverse events are analyzed to better understand associated activities *(official wording)*
- **NIST CSF DE.AE-03** (DETECT function, subcategory DE.AE-03): Information is correlated from multiple sources *(official wording)*

**Why this rating:** High / 1–2 Weeks: detection speed directly limits losses.

**Likely TA follow-ups:**

- *Q: Is manual daily review acceptable?*  
  A: No longer: PCI DSS 10.4.1.1 has required automated mechanisms for log review since 31 March 2025; 10.4.1 requires at least daily review.
- *Q: What is correlation?*  
  A: Linking events from multiple sources to reveal an attack (NIST CSF DE.AE-03).
- *Q: What SWIFT-specific use case would you expect?*  
  A: Alerts for unusual SWIFT activity: messages out of hours, new beneficiaries, amounts above limits.

**Sounds compliant:** "24/7 SOC, 140 use cases including SWIFT anomalies; median triage 12 minutes."  
**Sounds non-compliant:** "The SIEM collects logs but nobody watches it at night."

## 30. Intrusion detection & file integrity monitoring

*Logging, Monitoring & Detection · Risk: High · Urgency: 1–2 Weeks · Owner: SOC + NetSec*

**Audit question:** Is IDS/IPS deployed at the edge of the cardholder data environment and other critical points, and is file integrity monitoring (FIM) on critical files with comparisons at least weekly?

**In plain language:** Network intrusion detection/prevention watches the card environment and critical points, and file-integrity monitoring alerts on unexpected changes to critical files.

**Acronyms:** FIM = File integrity monitoring: alerts when critical files change unexpectedly.; IDS = Intrusion detection system: spots attack patterns in network traffic.; IPS = Intrusion prevention system: like an IDS but can block the traffic.; SOC = Security operations centre: team that monitors alerts and responds to incidents.

**What the cited controls require:**

- **PCI DSS 11.5.1** (Requirement 11: Test Security of Systems and Networks Regularly): Intrusion detection/prevention monitors all traffic at the CDE perimeter and critical points and alerts staff to suspected compromise.
- **PCI DSS 11.5.2** (Requirement 11: Test Security of Systems and Networks Regularly): A change-detection mechanism (e.g. file integrity monitoring) alerts on unauthorised changes to critical files and compares them at least weekly.
- **ISO 27001 A.8.16** (Monitoring activities): Networks, systems and applications are monitored for anomalous behaviour.
- **NIST CSF DE.CM-01** (DETECT function, subcategory DE.CM-01): Networks and network services are monitored to find potentially adverse events *(official wording)*

**Why this rating:** High / 1–2 Weeks: catches lateral movement and tampering that other controls miss.

**Likely TA follow-ups:**

- *Q: Where must IDS/IPS be placed?*  
  A: PCI DSS 11.5.1: at the CDE perimeter and at critical points within the CDE.
- *Q: How often must FIM compare files?*  
  A: PCI DSS 11.5.2: at least once weekly, and alert on unauthorised changes.
- *Q: Which NIST CSF subcategory?*  
  A: DE.CM-01: networks and network services are monitored to find potentially adverse events.

**Sounds compliant:** "IPS at the CDE boundary and core switch; FIM on payment servers with daily comparisons."  
**Sounds non-compliant:** "IDS signatures were last updated a year ago; no FIM."

---
# Member 4: items 31–38

## 31. Incident response plan & testing

*Incident Response & Business Continuity · Risk: High · Urgency: 1–2 Weeks · Owner: CISO + SOC*

**Audit question:** Is there a documented incident response plan with roles and playbooks (ransomware, data breach, fraudulent transfers), tested at least every 12 months and updated with lessons learned?

**In plain language:** A written incident response plan with roles and specific playbooks, rehearsed every year and improved after each test or real incident.

**What the cited controls require:**

- **PCI DSS 12.10.1** (Requirement 12: Support Information Security with Organizational Policies and Programs): An incident response plan is ready to activate, covering roles, communication (including card brands and acquirers), containment, recovery, backups, legal reporting and all critical components.
- **PCI DSS 12.10.2** (Requirement 12: Support Information Security with Organizational Policies and Programs): At least every 12 months the incident response plan is reviewed, updated and tested.
- **PCI DSS 12.10.6** (Requirement 12: Support Information Security with Organizational Policies and Programs): The incident response plan is updated based on lessons learned and industry developments.
- **ISO 27001 A.5.24** (Information security incident management planning and preparation): Incident management processes, roles and responsibilities are planned and communicated.
- **ISO 27001 A.5.26** (Response to information security incidents): Incidents are handled according to documented procedures.
- **ISO 27001 A.5.27** (Learning from information security incidents): Lessons from incidents are used to strengthen controls.
- **NIST CSF RS.MA-01** (RESPOND function, subcategory RS.MA-01): The incident response plan is executed in coordination with relevant third parties once an incident is declared *(official wording)*
- **NIST CSF ID.IM-04** (IDENTIFY function, subcategory ID.IM-04): Incident response plans and other cybersecurity plans that affect operations are established, communicated, maintained, and improved *(official wording)*

**Why this rating:** High / 1–2 Weeks: an untested plan fails under pressure; updating contacts and scheduling a tabletop is quick.

**Likely TA follow-ups:**

- *Q: How often must it be tested?*  
  A: PCI DSS 12.10.2: reviewed, updated and tested at least once every 12 months.
- *Q: What must it include?*  
  A: PCI DSS 12.10.1: roles, communication (including card brands and acquirers), containment, recovery, backups, legal reporting, all critical components.
- *Q: Where are lessons learned required?*  
  A: PCI DSS 12.10.6 and ISO A.5.27.

**Sounds compliant:** "Plan updated in September after a ransomware tabletop with executives; playbooks for fraud transfers."  
**Sounds non-compliant:** "We have a plan but it hasn't been tested and half the contacts have left."

## 32. Incident notification

*Incident Response & Business Continuity · Risk: High · Urgency: 1–2 Weeks · Owner: CISO + Legal/Compliance*

**Audit question:** Are there procedures for notifying the central bank/regulators, card brands, law enforcement and affected customers within the required timeframes, and can staff easily report suspected incidents?

**In plain language:** The bank knows who it must notify (central bank, card brands, police, customers), how fast, and staff have an easy way to report incidents.

**What the cited controls require:**

- **ISO 27001 A.5.24** (Information security incident management planning and preparation): Incident management processes, roles and responsibilities are planned and communicated.
- **ISO 27001 A.5.31** (Legal, statutory, regulatory and contractual requirements): Relevant legal, regulatory and contractual security requirements are identified, documented and kept current.
- **ISO 27001 A.6.8** (Information security event reporting): Staff have a way to report observed or suspected security events promptly through appropriate channels.
- **NIST CSF RS.CO-02** (RESPOND function, subcategory RS.CO-02): Internal and external stakeholders are notified of incidents *(official wording)*
- **NIST CSF RS.CO-03** (RESPOND function, subcategory RS.CO-03): Information is shared with designated internal and external stakeholders *(official wording)*
- **PCI DSS 12.10.1** (Requirement 12: Support Information Security with Organizational Policies and Programs): An incident response plan is ready to activate, covering roles, communication (including card brands and acquirers), containment, recovery, backups, legal reporting and all critical components.

**Why this rating:** High / 1–2 Weeks: missed regulatory deadlines add penalties to the incident itself.

**Likely TA follow-ups:**

- *Q: Which standard requires staff reporting channels?*  
  A: ISO A.6.8 information security event reporting.
- *Q: Do standards set the notification deadlines?*  
  A: No. Deadlines come from local regulators and laws, which ISO A.5.31 requires the bank to identify and document; PCI DSS 12.10.1 requires card-brand and acquirer notification procedures.
- *Q: Which NIST CSF subcategories?*  
  A: RS.CO-02 stakeholders notified of incidents; RS.CO-03 information shared with designated stakeholders.

**Sounds compliant:** "Legal keeps a matrix of regulator deadlines; templates are pre-approved; staff report via a hotline and portal."  
**Sounds non-compliant:** "We'd figure out who to call at the time."

## 33. Backups

*Incident Response & Business Continuity · Risk: High · Urgency: Immediate · Owner: IT Ops*

**Audit question:** Are critical systems backed up regularly, with at least one offline or immutable copy, encrypted, and are restores tested?

**In plain language:** Critical systems are backed up regularly, at least one copy is offline or immutable and encrypted, and restores are tested.

**Acronyms:** RPO = Recovery point objective: maximum acceptable data loss, measured in time.

**What the cited controls require:**

- **ISO 27001 A.8.13** (Information backup): Backups of information, software and systems are kept and regularly tested.
- **NIST CSF PR.DS-11** (PROTECT function, subcategory PR.DS-11): Backups of data are created, protected, maintained, and tested *(official wording)*
- **NIST CSF RC.RP-03** (RECOVER function, subcategory RC.RP-03): The integrity of backups and other restoration assets is verified before using them for restoration *(official wording)*
- **PCI DSS 9.4.1.1** (Requirement 9: Restrict Physical Access to Cardholder Data): Offline media backups containing cardholder data are stored in a secure location.

**Why this rating:** High / Immediate: backups are what save the bank from ransomware; verifying an isolated copy exists is urgent.

**Likely TA follow-ups:**

- *Q: What does NIST say about checking backups?*  
  A: RC.RP-03: the integrity of backups is verified before using them for restoration; PR.DS-11: backups are created, protected, maintained and tested.
- *Q: Why offline or immutable?*  
  A: Ransomware groups delete or encrypt online backups first.
- *Q: What does PCI 9.4.1.1 require?*  
  A: Offline media backups containing cardholder data are stored in a secure location.

**Sounds compliant:** "Daily backups to immutable storage plus weekly offline tapes; quarterly restore tests meet RPO."  
**Sounds non-compliant:** "Backups are on a NAS in the same domain; never test-restored."

## 34. Business continuity & disaster recovery

*Incident Response & Business Continuity · Risk: High · Urgency: 1–3 Months · Owner: BCM + IT Ops*

**Audit question:** Are business continuity and disaster recovery plans in place, with RTO/RPO for critical banking services, a DR site, and testing at least annually?

**In plain language:** Plans keep critical banking services running in a disaster, with recovery time and data-loss targets, a DR site, and yearly tests.

**Acronyms:** BIA = Business impact analysis: works out which services are critical and how fast they must recover.; RPO = Recovery point objective: maximum acceptable data loss, measured in time.; RTO = Recovery time objective: maximum acceptable downtime.

**What the cited controls require:**

- **ISO 27001 A.5.29** (Information security during disruption): The organisation plans how to keep security at the right level during disruption.
- **ISO 27001 A.5.30** (ICT readiness for business continuity): ICT readiness is planned, implemented, maintained and tested against continuity objectives.
- **NIST CSF PR.IR-03** (PROTECT function, subcategory PR.IR-03): Mechanisms are implemented to achieve resilience requirements in normal and adverse situations *(official wording)*
- **NIST CSF RC.RP-01** (RECOVER function, subcategory RC.RP-01): The recovery portion of the incident response plan is executed once initiated from the incident response process *(official wording)*

**Why this rating:** High / 1–3 Months: outages hurt customers and the economy; DR improvements are projects measured in months.

**Likely TA follow-ups:**

- *Q: What are RTO and RPO?*  
  A: RTO: maximum acceptable downtime. RPO: maximum acceptable data loss, measured in time.
- *Q: Which ISO controls?*  
  A: A.5.29 security during disruption and A.5.30 ICT readiness for business continuity.
- *Q: Which NIST CSF subcategories?*  
  A: PR.IR-03 resilience mechanisms; RC.RP-01 recovery portion of the response plan is executed.

**Sounds compliant:** "BIA sets core banking RTO at 4 hours; last DR failover in May took 2.5 hours."  
**Sounds non-compliant:** "We have a DR site but have never failed over."

## 35. Vendor inventory & due diligence

*Vendor & Supply Chain Risk · Risk: Medium · Urgency: 1–3 Months · Owner: Procurement + CISO*

**Audit question:** Do you keep a list of all third parties that access, store or process bank or customer data, ranked by criticality, with security due diligence before onboarding?

**In plain language:** The bank knows every third party that touches its data, ranks them by criticality and checks their security before signing.

**Acronyms:** SOC = Security operations centre: team that monitors alerts and responds to incidents.

**What the cited controls require:**

- **PCI DSS 12.8.1** (Requirement 12: Support Information Security with Organizational Policies and Programs): A list of all third-party service providers that handle or could affect account data is kept, with a description of each service.
- **PCI DSS 12.8.3** (Requirement 12: Support Information Security with Organizational Policies and Programs): There is an established process, including due diligence, for engaging service providers.
- **ISO 27001 A.5.19** (Information security in supplier relationships): Processes manage the security risks of using suppliers' products and services.
- **NIST CSF GV.SC-04** (GOVERN function, subcategory GV.SC-04): Suppliers are known and prioritized by criticality *(official wording)*
- **NIST CSF GV.SC-06** (GOVERN function, subcategory GV.SC-06): Planning and due diligence are performed to reduce risks before entering into formal supplier or other third-party relationships *(official wording)*

**Why this rating:** Medium / 1–3 Months: important, but a programme rather than an urgent fix.

**Likely TA follow-ups:**

- *Q: Which PCI requirements?*  
  A: 12.8.1 list of service providers with a description of each service; 12.8.3 an established engagement process including due diligence.
- *Q: Which NIST CSF subcategories?*  
  A: GV.SC-04 suppliers known and prioritised by criticality; GV.SC-06 planning and due diligence before entering relationships.
- *Q: What is a PCI AOC?*  
  A: Attestation of Compliance: the formal document showing a service provider's PCI DSS assessment result.

**Sounds compliant:** "We have 212 vendors tiered 1–3; tier-1 vendors provide SOC 2 and PCI AOC before onboarding."  
**Sounds non-compliant:** "Procurement checks price, not security."

## 36. Security clauses in vendor contracts

*Vendor & Supply Chain Risk · Risk: Medium · Urgency: 1–3 Months · Owner: Procurement + Legal*

**Audit question:** Do vendor contracts include security requirements: data protection, breach-notification timelines, right to audit, and PCI DSS responsibility allocation?

**In plain language:** Vendor contracts spell out security duties: data protection, breach notification, right to audit and who handles which PCI requirements.

**What the cited controls require:**

- **PCI DSS 12.8.2** (Requirement 12: Support Information Security with Organizational Policies and Programs): Written agreements with service providers include their acknowledgment of responsibility for the security of account data.
- **PCI DSS 12.8.5** (Requirement 12: Support Information Security with Organizational Policies and Programs): Records show which PCI DSS requirements each provider manages, which the entity manages, and which are shared.
- **ISO 27001 A.5.20** (Addressing information security within supplier agreements): Security requirements are agreed with each supplier according to the relationship.
- **NIST CSF GV.SC-05** (GOVERN function, subcategory GV.SC-05): Requirements to address cybersecurity risks in supply chains are established, prioritized, and integrated into contracts and other types of agreements with suppliers and other relevant third parties *(official wording)*

**Why this rating:** Medium / 1–3 Months: contract changes happen at renewal; a standard addendum can be rolled out within the quarter.

**Likely TA follow-ups:**

- *Q: What must PCI agreements include?*  
  A: 12.8.2: the provider's acknowledgment of responsibility for the security of account data it handles or could affect.
- *Q: What is the responsibility matrix?*  
  A: 12.8.5: records of which PCI DSS requirements the provider manages, which the bank manages, and which are shared.
- *Q: Which ISO control?*  
  A: A.5.20 addressing information security within supplier agreements.

**Sounds compliant:** "Standard security schedule in all contracts, with 24-hour breach notification and audit rights; matrix for the card processor."  
**Sounds non-compliant:** "Older contracts have no security clauses."

## 37. Ongoing vendor monitoring

*Vendor & Supply Chain Risk · Risk: Medium · Urgency: 1–3 Months · Owner: Procurement + CISO*

**Audit question:** Is each vendor's security and PCI DSS compliance status reviewed at least every 12 months?

**In plain language:** Vendors' security and compliance are re-checked at least every year, not just at onboarding.

**What the cited controls require:**

- **PCI DSS 12.8.4** (Requirement 12: Support Information Security with Organizational Policies and Programs): A programme monitors each service provider's PCI DSS compliance status at least every 12 months.
- **ISO 27001 A.5.22** (Monitoring, review and change management of supplier services): Supplier security practices and service delivery are regularly monitored, reviewed and evaluated, and changes managed.
- **NIST CSF GV.SC-07** (GOVERN function, subcategory GV.SC-07): The risks posed by a supplier, their products and services, and other third parties are understood, recorded, prioritized, assessed, responded to, and monitored over the course of the relationship *(official wording)*

**Why this rating:** Medium / 1–3 Months: important for ongoing assurance; annual review cycles are set up over a quarter.

**Likely TA follow-ups:**

- *Q: How often?*  
  A: PCI DSS 12.8.4: monitor each provider's PCI DSS compliance status at least once every 12 months.
- *Q: Which ISO control?*  
  A: A.5.22 monitoring, review and change management of supplier services.
- *Q: Which NIST CSF subcategory?*  
  A: GV.SC-07: supplier risks understood, recorded, prioritised, assessed, responded to and monitored over the relationship.

**Sounds compliant:** "We track AOC expiry dates and reassess tier-1 vendors annually; issues go to our GRC tool."  
**Sounds non-compliant:** "We only assess vendors when they're first onboarded."

## 38. Third-party remote access

*Vendor & Supply Chain Risk · Risk: High · Urgency: Immediate · Owner: IAM + Procurement*

**Audit question:** Are vendor remote-access accounts enabled only when needed, monitored during use, protected by MFA, and disabled afterwards?

**In plain language:** Vendor remote access is turned on only when needed, protected by MFA, watched during use, and turned off afterwards.

**Acronyms:** MFA = Multi-factor authentication: login needs two or more different factor types (e.g. password + phone).

**What the cited controls require:**

- **PCI DSS 8.2.7** (Requirement 8: Identify Users and Authenticate Access): Third-party remote-access accounts are enabled only for the time needed, disabled when not in use and monitored for unexpected activity.
- **PCI DSS 8.4.3** (Requirement 8: Identify Users and Authenticate Access): MFA is required for all remote network access from outside the entity's network that could reach or affect the CDE.
- **ISO 27001 A.5.19** (Information security in supplier relationships): Processes manage the security risks of using suppliers' products and services.
- **NIST CSF PR.AA-05** (PROTECT function, subcategory PR.AA-05): Access permissions, entitlements, and authorizations are defined in a policy, managed, enforced, and reviewed, and incorporate the principles of least privilege and separation of duties *(official wording)*

**Why this rating:** High / Immediate: always-on vendor access is a proven breach route (Target 2013); disabling standing accounts is quick.

**Likely TA follow-ups:**

- *Q: Which PCI requirement?*  
  A: 8.2.7: third-party remote-access accounts enabled only when needed, disabled when not in use, and monitored; 8.4.3 MFA for remote access.
- *Q: What happened at Target?*  
  A: Attackers first entered Target's network in November 2013 using network credentials stolen from Fazio Mechanical Services, its HVAC contractor, then reached point-of-sale systems.
- *Q: Why also ISO A.5.19?*  
  A: It requires processes to manage the security risks of using suppliers, including their access.

**Sounds compliant:** "Vendor accounts are disabled by default and enabled per ticket for 8 hours with MFA and session recording."  
**Sounds non-compliant:** "The ATM vendor has a permanent VPN account with a shared password."

