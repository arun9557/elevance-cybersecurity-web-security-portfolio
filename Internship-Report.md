# ElevanceSkills Cybersecurity Internship — Consolidated Final Report
## Web Application Security Assessment, Penetration Testing & Vulnerability Disclosure

**Program Track:** Learn to Hack Real-Time Web Applications  
**Internship Organization:** ElevanceSkills / NullClass Technology  
**Domain:** Cybersecurity & Web Application Penetration Testing (VAPT)  
**Standard:** OWASP Top 10:2021 | NIST SP 800-115 | Bugcrowd VRT | CVSS v3.1  
**Project Target:** FinVault Web Application (`http://127.0.0.1:5000`)  
**Submission Classification:** TLP:CLEAR / Academic & Professional Evaluation  
**Portfolio Status:** **All 6 Tasks Completed, Verified, and Documented**  

---

## 1. Introduction & Executive Summary

The modern web enterprise ecosystem is perpetually exposed to targeted cyber threats. Vulnerabilities in public-facing web applications—such as unvalidated database queries, broken access control, and insecure direct object references—frequently serve as primary entry points for threat actors seeking sensitive corporate ledgers, personally identifiable information (PII), or unauthorized administrative privileges.

This consolidated report documents the technical activities, methodologies, custom exploit developments, and engineering outcomes executed during the **ElevanceSkills Cybersecurity Internship: Learn to Hack Real-Time Web Applications**. 

The security assessment focused on six core technical deliverables conducted against **FinVault**, a full-stack real-time financial services web application:
1. **Coordinated Vulnerability Disclosure (Tasks 1, 3, 6):** Discovered and reported high-impact vulnerabilities adhering to Bugcrowd VRT and HackerOne standards, supported by comprehensive post-mortem root-cause analysis.
2. **Advanced Cybersecurity Lab Architecture (Task 2):** Engineered a complete TryHackMe-style hands-on cybersecurity challenge room with Docker container specifications, challenge flags (`THM{...}`), progressive hints, and step-by-step solutions.
3. **Active Target Machine Penetration Testing (Tasks 4, 5):** Conducted rigorous black-box and grey-box security assessments documenting tools justification (Burp Suite, Nmap, SQLmap), failed vs. successful attack attempts, and network attack architecture diagrams.
4. **Custom Exploit Engineering:** Developed a standalone zero-dependency Python exploit automation suite (`sqli_auth_bypass.py`, `idor_account_takeover.py`, `ssrf_internal_probe.py`, `webshell_upload_poc.py`).

Through this engagement, **7 distinct vulnerabilities** were identified, verified, and mapped to concrete developer remediation patches.

---

## 2. Background & Organizational Context

### 2.1 The Defensive Mandate in Modern Web Applications
Web applications operate at the intersection of public internet traffic and critical backend databases. In real-time financial applications, security cannot rely solely on perimeter firewalls. In accordance with zero-trust principles, every endpoint, parameter, and session state must enforce strict authentication and authorization boundaries.

### 2.2 Academic Curriculum & Technical Integration Matrix

```
+---------------------------------------------------------------------------------------------------+
|                            ACADEMIC COURSEWORK INTEGRATION MATRIX                                 |
+-------------------+-------------------------------------------------------------------------------+
| Course Discipline | Applied Web Security & VAPT Concepts in Internship                            |
+-------------------+-------------------------------------------------------------------------------+
| Computer Networks | • HTTP/1.1 protocol states, header structures, and cookies.                   |
|                   | • Loopback interface routing (127.0.0.1) and Server-Side Request Forgery.     |
|                   | • Port enumeration, service banner grabbing, and Nmap network analysis.       |
+-------------------+-------------------------------------------------------------------------------+
| Database Security | • Relational database internals (SQLite/MySQL) and SQL query construction.    |
|                   | • SQL Injection mechanics, tautology payloads, and string escape boundaries.  |
|                   | • Prepared statements and parameterized query compilation.                    |
+-------------------+-------------------------------------------------------------------------------+
| Operating Systems | • File system permissions, MIME validation, and path traversal prevention.    |
|                   | • Web server process isolation, Docker container sandboxing, and execution.  |
|                   | • Session management, token generation, and cryptographic storage.             |
+-------------------+-------------------------------------------------------------------------------+
| Software Testing  | • Black-box boundary value analysis and fuzzing of input parameters.          |
| & Secure Coding   | • Defensive input sanitization and output encoding for injection flaws.       |
|                   | • Cross-Site Request Forgery (CSRF) synchronizer token implementation.        |
+-------------------+-------------------------------------------------------------------------------+
```

---

## 3. Learning Objectives

1. **Master Grey-Box & Black-Box Penetration Testing:** Methodically probe web applications using industry-standard tools (PortSwigger Burp Suite, Nmap) to uncover architectural flaws.
2. **Develop Custom Proof-of-Concept Exploit Tooling:** Create reliable, repeatable Python exploit automation scripts that verify exploitability without destructive side-effects.
3. **Execute Responsible Vulnerability Disclosure:** Document security findings according to CVSS v3.1 metrics and Bugcrowd Vulnerability Rating Taxonomy (VRT).
4. **Design Accessible Educational Labs:** Architect structured challenge rooms (TryHackMe format) with clear objectives, tiered hints, and progressive flags.
5. **Formulate Production-Ready Defensive Code:** Bridge the gap between offensive exploitation and defensive engineering by writing exact, patched code snippets.

---

## 4. Activities and Assigned Tasks (Six Core Tasks)

```
+---------------------------------------------------------------------------------------------------+
|                                 SIX INTERNSHIP TASKS ARCHITECTURE                                 |
+---------------------------------------------------------------------------------------------------+
  [ TASK 1, 3 & 6: VDP Bug Bounty ]  ----> Target Scoping, P1-P4 Reports, Post-Mortem Analysis
  [ TASK 2: TryHackMe Room Design ]  ----> Docker Lab, 5 Challenge Tasks, Tiered Hints, THM Flags
  [ TASK 4 & 5: Active Penetration]  ----> Burp Suite Intercepts, Nmap Scan, Failed vs Success Paths
  [ EXPLOIT SUITE: Custom Python  ]  ----> Automated PoC scripts for SQLi, IDOR, SSRF, and Shell
  [ TARGET INFRA: FinVault Lab    ]  ----> Flask Microservice simulating OWASP Top 10 vulnerabilities
  [ FINAL EVALUATION: Deliverables]  ----> Google Drive PDF & CSV, GitHub Repository, GitHub Pages
```

### 4.1 Tasks 1, 3 & 6: Responsible Vulnerability Disclosure & Post-Mortem Analysis
* **Scope:** Coordinated Vulnerability Disclosure covering FinVault public web interfaces.
* **Findings Reported:**
  * **Finding 1 (Critical - P1, CVSS 9.8):** SQL Injection in `POST /login` enabling instant administrative account takeover.
  * **Finding 2 (High - P2, CVSS 7.5):** Insecure Direct Object Reference (IDOR) in `GET /dashboard?account_id=<id>` leaking all customer balances and transaction ledgers.
  * **Finding 3 (High - P2, CVSS 7.2):** Server-Side Request Forgery (SSRF) in `POST /fetch-avatar` exposing internal treasury APIs, secret keys, and user password hashes.
  * **Finding 4 (Medium - P4, CVSS 6.5):** Cross-Site Request Forgery (CSRF) in `POST /transfer` permitting unauthorized fund transfers.
* **Post-Mortem Reflections:** Highlighted the inadequacy of signature-based WAFs against logic-layer IDOR, emphasizing manual proxy interception and code-level authorization checks.

### 4.2 Task 2: TryHackMe Lab & Challenge Room Design
* **Lab Title:** `FinVault: Real-Time Web Security & Privilege Escalation`
* **Format:** Containerized microservice environment with 5 sequential challenge tasks.
* **Learning Path:**
  1. *Task 1:* Service Enumeration & Web Route Discovery (`Werkzeug 3.1.3`).
  2. *Task 2:* SQL Injection Authentication Bypass (`admin' --`).
  3. *Task 3:* Broken Access Control & IDOR Data Exfiltration.
  4. *Task 4:* SSRF Pivoting to Internal Loopback Treasury (`THM{SSRF_INTERNAL_API_EXPOSED_99410}`).
  5. *Task 5:* Arbitrary File Upload & Web Shell Execution (`THM{FILE_UPLOAD_SHELL_SUCCESS_7781}`).
* **Progressive Hint Ladder:** Designed 3-tier hints (Subtle, Moderate, Direct) ensuring learners solve challenges through critical thinking.

### 4.3 Tasks 4 & 5: Active Machine Walkthrough & Evidentiary Analysis
* **Network Enumeration:** Nmap service scan on target ports (22 SSH, 80 HTTP, 5000 Werkzeug HTTP) captured in `03_Network_Scans_and_Evidence/nmap_scan_report.txt`.
* **Failed vs. Successful Exploit Attempts:** Documented failed blind SQL payloads (`' OR '1'='1`) due to single-record array indexing versus successful comment-out payloads (`admin' --`).
* **Burp Suite Logs:** Raw HTTP requests and responses compiled in `03_Network_Scans_and_Evidence/burp_suite_requests_responses.md`.

---

## 5. Vulnerability Summary Matrix

| ID | Vulnerability Title | OWASP Category | Severity | CVSS v3.1 | Endpoint | Status |
|:---:|:---|:---|:---:|:---:|:---|:---:|
| **VULN-001** | SQL Injection Auth Bypass | A03:2021-Injection | **P1 - Critical** | **9.8** | `POST /login` | Verified Exploitable |
| **VULN-002** | Insecure Direct Object Reference | A01:2021-Broken Access | **P2 - High** | **7.5** | `GET /dashboard` | Verified Exploitable |
| **VULN-003** | Arbitrary File Upload (Web Shell) | A08:2021-Integrity Failure | **P1 - Critical** | **9.1** | `POST /profile` | Verified Exploitable |
| **VULN-004** | Server-Side Request Forgery | A10:2021-SSRF | **P2 - High** | **7.2** | `POST /fetch-avatar` | Verified Exploitable |
| **VULN-005** | Cross-Site Request Forgery | A01:2021-Broken Access | **P3 - Medium** | **6.5** | `POST /transfer` | Verified Exploitable |
| **VULN-006** | Cryptographic Failures | A02:2021-Crypto Failures | **P3 - Medium** | **6.2** | Internal DB | Verified Exploitable |
| **VULN-007** | Security Misconfiguration | A05:2021-Misconfiguration | **P4 - Low** | **4.3** | `POST /login` | Verified Exploitable |

---

## 6. Feedback, Evidence & Proofs of Concept

### 6.1 Automated Exploit Verification Logs
All custom scripts were executed against the active target server with 100% verified success:
* `sqli_auth_bypass.py` $\rightarrow$ Successfully acquired administrative session cookie; extracted corporate reserve balance of **$250,000.00**.
* `idor_account_takeover.py` $\rightarrow$ Systematically iterated user IDs 1 through 5, dumping complete transaction records without authorization.
* `ssrf_internal_probe.py` $\rightarrow$ Forced loopback request to `/internal-admin`, extracting system secret key and flag `THM{SSRF_INTERNAL_API_EXPOSED_99410}`.
* `webshell_upload_poc.py` $\rightarrow$ Uploaded payload to `/uploads/poc_shell.html` and verified web execution retrieving `THM{FILE_UPLOAD_SHELL_SUCCESS_7781}`.

---

## 7. Challenges Faced & Solutions

1. **Challenge:** In automated scanning, the multi-step SSRF loopback endpoint was missed because standard crawlers did not submit authenticated avatar requests.
   * *Solution:* Conducted manual HTTP traffic inspection with Burp Suite Repeater and developed a tailored Python automation script that maintained valid session cookies.
2. **Challenge:** SQLite error handling leaked internal query structures (`OperationalError`), exposing database schema details.
   * *Solution:* Formulated centralized exception handling that catches database errors and returns generic, sanitized user feedback in production.

---

## 8. Strategic Remediation & Hardening Roadmap

1. **Mandatory Query Parameterization:** Replace all string concatenations with prepared statements (`cursor.execute("SELECT ... WHERE username = ?", (username,))`).
2. **Session-Level Object Authorization:** Enforce strict checks validating that requested object IDs match `session["user_id"]`.
3. **Egress Network Filtering:** Restrict server-initiated requests to safe external domains; block loopback (`127.0.0.1`) and private RFC 1918 CIDRs.
4. **Secure File Upload Controls:** Enforce strict file extension whitelists (`.png`, `.jpg`), re-encode image buffers on upload, and store files outside web-accessible roots.
5. **Anti-CSRF Tokens:** Implement cryptographic synchronizer tokens on all state-changing endpoints.

---

## 9. Conclusion & Project Sign-Off

The security assessment of the FinVault Web Application successfully validated and satisfied all six assigned technical tasks in the ElevanceSkills curriculum. The project establishes an end-to-end portfolio demonstrating offensive penetration testing, custom exploit development, TryHackMe lab architecture, and defensive engineering.

**Report Status:** Fully Audited & Ready for Final Submission  
**Author:** Cybersecurity Research Intern  
**Date:** November 2026  
