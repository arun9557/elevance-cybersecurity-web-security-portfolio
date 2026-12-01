# ElevanceSkills Cybersecurity Internship - Master Project Portfolio

## Web Application Security Assessment, Penetration Testing (VAPT) & Coordinated Disclosure

[![Python Version](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Assessment Standard](https://img.shields.io/badge/Standard-OWASP%20Top%2010%3A2021-red.svg)](https://owasp.org/Top10/)
[![VAPT Status](https://img.shields.io/badge/VAPT-Completed%20%26%20Audited-brightgreen.svg)]()
[![Internship](https://img.shields.io/badge/Internship-ElevanceSkills%20%7C%20NullClass-orange.svg)]()
[![Live Portfolio](https://img.shields.io/badge/Live%20Portfolio-GitHub%20Pages-blueviolet.svg)](https://arun9557.github.io/elevance-cybersecurity-web-security-portfolio/)

> Comprehensive industrial cybersecurity portfolio and technical deliverables developed for the **ElevanceSkills Cybersecurity Internship: Learn to Hack Real-Time Web Applications**. Features a live microservice target, custom exploit suite, TryHackMe room architecture, formal VDP reports, and complete academic documentation.

---

## Live Interactive Web Portfolio

When hosted via GitHub Pages, the interactive web portfolio is accessible at:

* **Live Portfolio Website:** [https://arun9557.github.io/elevance-cybersecurity-web-security-portfolio/](https://arun9557.github.io/elevance-cybersecurity-web-security-portfolio/) (`index.html`)
* **Consolidated Academic Report:** [https://arun9557.github.io/elevance-cybersecurity-web-security-portfolio/report.html](https://arun9557.github.io/elevance-cybersecurity-web-security-portfolio/report.html) (Full 9-Section Report)
* **Google Drive Deliverables (PDFs & CSV):** [Open Submission Folder](https://drive.google.com/drive/folders/1xkx23n9qCg753Tr3u7rBarhj5_vAF7N1?usp=sharing)

---

## 1. Six Completed Internship Tasks & Deliverables

| Task # | Task Title | Core Technical Focus | Primary Deliverables & Reports | Status |
| :---: | :--- | :--- | :--- | :---: |
| **1, 3 & 6** | **VDP Bug Bounty & Post-Mortem** | Responsible disclosure adhering to Bugcrowd VRT; P1-P4 vulnerability reports (SQLi, IDOR, SSRF, CSRF), and lessons learned post-mortem. | • [VDP Reports](05_Bug_Bounty_and_VDP_Reports_Task1_3_6/VDP_Bug_Bounty_Vulnerability_Reports.md)<br>• [Vulnerability Matrix CSV](06_Final_Submission_Deliverables/Vulnerability_Summary_Matrix.csv) | **COMPLETE** |
| **2** | **TryHackMe Lab & Room Architecture** | Advanced web exploitation challenge room with Docker setup, 5 progressive tasks, challenge flags (`THM{...}`), tiered hints, and solutions. | • [THM Room Guide](04_TryHackMe_Lab_Design_Task2/TryHackMe_Room_Design_and_Lab_Guide.md)<br>• [App Source](01_Target_Web_Application/app.py)<br>• [Dockerfile](01_Target_Web_Application/Dockerfile) | **COMPLETE** |
| **4 & 5** | **Active Machine Walkthrough** | Deep-dive penetration test documenting Nmap enumeration, Burp Suite request/response logs, failed vs. successful attack paths, and kill chain diagrams. | • [Burp Suite Logs](03_Network_Scans_and_Evidence/burp_suite_requests_responses.md)<br>• [Nmap Port Scan](03_Network_Scans_and_Evidence/nmap_scan_report.txt)<br>• [Attack Flow Diagram](03_Network_Scans_and_Evidence/attack_flow_diagram.md) | **COMPLETE** |
| **Tooling** | **Custom Exploit Suite** | Zero-dependency automated Python exploits for SQLi auth bypass, IDOR ledger exfiltration, SSRF loopback probing, and web shell execution. | • [Exploits Directory](02_Exploits_and_Custom_Scripts/)<br>• `sqli_auth_bypass.py`<br>• `idor_account_takeover.py`<br>• `ssrf_internal_probe.py` | **COMPLETE** |

---

## 2. Master Portfolio Directory Layout

```text
elevance-cybersecurity-web-security-portfolio/
├── index.html                                 # Interactive GitHub Pages portfolio (Live URL)
├── report.html                                # Standalone printable academic report
├── Internship-Report.md                       # Master consolidated academic report (9 Sections)
├── FINAL-SUBMISSION-CHECKLIST.md              # Evidentiary audit & pre-submission checklist
├── README.md                                  # Repository documentation (This File)
│
├── 01_Target_Web_Application/                 # Full-stack vulnerable financial web app (Flask/SQLite)
│   ├── app.py                                 # Core microservice with OWASP Top 10 vulnerabilities
│   ├── finvault.db                            # Database with pre-seeded accounts and ledgers
│   ├── Dockerfile                             # Production container specification
│   └── requirements.txt                       # Dependency manifest
│
├── 02_Exploits_and_Custom_Scripts/            # Tailored Python exploit automation suite
│   ├── sqli_auth_bypass.py                    # Automated SQLi authentication bypass script
│   ├── idor_account_takeover.py               # Automated IDOR horizontal ledger extraction
│   ├── ssrf_internal_probe.py                 # Automated SSRF internal API exfiltration
│   ├── webshell_upload_poc.py                 # Arbitrary file upload verification script
│   └── csrf_exploit_poc.html                  # Cross-Site Request Forgery PoC template
│
├── 03_Network_Scans_and_Evidence/             # Penetration testing logs and artifacts
│   ├── nmap_scan_report.txt                   # Nmap port scan and service banner enumeration
│   ├── burp_suite_requests_responses.md       # Raw Burp Suite HTTP intercept evidence
│   └── attack_flow_diagram.md                 # Adversary kill chain diagram
│
├── 04_TryHackMe_Lab_Design_Task2/             # Task 2 TryHackMe room design
│   └── TryHackMe_Room_Design_and_Lab_Guide.md # Room guide, challenges, hints, flags, solutions
│
├── 05_Bug_Bounty_and_VDP_Reports_Task1_3_6/   # Tasks 1, 3, 6 Coordinated VDP reports
│   └── VDP_Bug_Bounty_Vulnerability_Reports.md# Scope, P1-P4 bug reports, post-mortem analysis
│
└── 06_Final_Submission_Deliverables/          # Evaluator submission package
    ├── FinVault_Master_VAPT_Security_Report.pdf # Ready-to-submit VAPT PDF Report
    ├── Internship_Consolidated_Report.pdf     # Ready-to-submit Consolidated Academic PDF
    ├── Master_VAPT_Security_Report.html       # Printable executive report source
    ├── Master_VAPT_Security_Report.md         # Comprehensive technical report markdown
    ├── Vulnerability_Summary_Matrix.csv       # REQUIRED CSV file for Google Drive
    └── generate_pdf_report.py                 # Report generation engine
```

---

## 3. Quick Start & Verification

### 1. Launch the Target Web Application

```bash
cd 01_Target_Web_Application
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your web browser.

### 2. Run the Automated Exploit Verification Suite

```bash
# In a separate terminal:
python 02_Exploits_and_Custom_Scripts/sqli_auth_bypass.py
python 02_Exploits_and_Custom_Scripts/idor_account_takeover.py
python 02_Exploits_and_Custom_Scripts/ssrf_internal_probe.py
python 02_Exploits_and_Custom_Scripts/webshell_upload_poc.py
```

---

## 4. Submission Checklist for Evaluators

1. **GitHub Link:** [https://github.com/arun9557/elevance-cybersecurity-web-security-portfolio](https://github.com/arun9557/elevance-cybersecurity-web-security-portfolio)
2. **Live URL (GitHub Pages):** [https://arun9557.github.io/elevance-cybersecurity-web-security-portfolio/](https://arun9557.github.io/elevance-cybersecurity-web-security-portfolio/)
3. **Google Drive Link (PDFs & CSV):** [https://drive.google.com/drive/folders/1xkx23n9qCg753Tr3u7rBarhj5_vAF7N1?usp=sharing](https://drive.google.com/drive/folders/1xkx23n9qCg753Tr3u7rBarhj5_vAF7N1?usp=sharing)
