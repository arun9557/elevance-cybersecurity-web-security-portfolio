# TryHackMe Room Design: FinVault Web Security & Privilege Escalation Lab

---

## 1. Room Metadata & Overview
* **Room Name:** FinVault: Real-Time Web Security & Privilege Escalation
* **Difficulty:** Medium / Intermediate
* **Categories:** Web Exploitation, OWASP Top 10, Network Pivoting, SSRF, IDOR, SQLi
* **Target OS:** Ubuntu Linux / Python Flask Microservice
* **Estimated Completion Time:** 90 - 120 Minutes
* **Created For:** Elevance Skills / NullClass Cybersecurity Internship Evaluation

### Room Description
> Welcome to **FinVault**, a simulated next-generation financial banking platform! The engineering team rushed their release to beat market competitors, inadvertently introducing severe design flaws, unparameterized database queries, and unprotected administrative interfaces. 
> 
> As an authorized security consultant, your mission is to perform a comprehensive vulnerability assessment and penetration test. You will probe the network, exploit web vulnerabilities, manipulate transactions, extract internal secrets via SSRF, and escalate privileges to capture all system flags.

---

## 2. Lab Architecture & Local Setup Instructions

Participants can deploy the lab using Docker or standard Python:

### Option A: Quick Docker Setup
```bash
# Clone the repository
git clone https://github.com/your-username/finvault-web-security-lab.git
cd finvault-web-security-lab/01_Target_Web_Application

# Build and execute the Docker container
docker build -t finvault-lab .
docker run -d -p 5000:5000 --name finvault-instance finvault-lab

# Verify container is running
curl http://127.0.0.1:5000/
```

### Option B: Native Host Setup (Python 3.10+)
```bash
cd 01_Target_Web_Application
pip install -r requirements.txt
python app.py
```
*Access the target in your browser at `http://<TARGET_IP>:5000`.*

---

## 3. Hands-on Challenge Tasks & Flags

### Task 1: Reconnaissance & Network Probing
* **Objective:** Discover running services, identify server software, and inspect web headers.
* **Challenge Question 1:** What is the underlying web server framework and version running on port 5000?
  * *Answer:* `Werkzeug 3.1.3 (Python 3.11.9)`
* **Challenge Question 2:** Inspect the application's endpoints. What endpoint displays the list of vulnerable routes?
  * *Answer:* `/docs/api`

---

### Task 2: OWASP A03: SQL Injection (Authentication Bypass)
* **Objective:** Exploit authentication mechanics to sign in as the administrator without knowing their credentials.
* **Challenge Question 3:** What payload allows you to log in as `admin` on `/login` without a valid password?
  * *Answer:* `admin' --` (or `admin' OR 1=1--`)
* **Challenge Question 4:** Upon successful login, what is the allocated starting balance of the administrator?
  * *Answer:* `$250,000.00`

---

### Task 3: OWASP A01: Broken Access Control (Horizontal & Vertical IDOR)
* **Objective:** Investigate transaction viewing functionality and demonstrate unauthorized horizontal data exfiltration.
* **Challenge Question 5:** After logging in as `bob`, manipulate the `account_id` parameter to view user ID `2` (Alice). What was Alice's largest credited transaction?
  * *Answer:* `$15,000.00 (Monthly Internship Stipend)`

---

### Task 4: OWASP A10: Server-Side Request Forgery (SSRF to Internal Admin)
* **Objective:** Use the profile avatar URL fetcher to bypass perimeter firewalls and access internal loopback-only APIs.
* **Challenge Question 6:** Exploit `/fetch-avatar` to query `http://127.0.0.1:5000/internal-admin`. What is the internal flag returned by the API?
  * *Flag:* `THM{SSRF_INTERNAL_API_EXPOSED_99410}`

---

### Task 5: OWASP A08: Arbitrary File Upload & Web Shell Execution
* **Objective:** Bypass file extension checks to upload an executable HTML/payload and achieve remote code verification.
* **Challenge Question 7:** Upload `poc_shell.html` via the avatar upload form. Access the uploaded file under `/uploads/`. What is the system confirmation flag?
  * *Flag:* `THM{FILE_UPLOAD_SHELL_SUCCESS_7781}`

---

## 4. Progressive Hint Ladder (Tiered Hints)

To ensure learners do not look at full solutions immediately, tiered hints are provided:

* **Task 2 (SQL Injection):**
  * *Hint 1 (Subtle):* Look at how the login SQL query is constructed in standard relational databases. Does the input get concatenated directly?
  * *Hint 2 (Moderate):* What character terminates a SQL string literal in SQLite? What character comments out the remainder of the query?
  * *Hint 3 (Direct):* In SQLite, `--` comments out the password verification clause. Try injecting into the username field!

* **Task 4 (SSRF):**
  * *Hint 1 (Subtle):* The avatar fetcher accepts absolute URLs. Where does the server make requests from?
  * *Hint 2 (Moderate):* Can the server make a request to its own loopback address (`127.0.0.1`)?
  * *Hint 3 (Direct):* Check `/docs/api` or `robots.txt` for hidden internal endpoints. Submit `http://127.0.0.1:5000/internal-admin`.

---

## 5. Lab Design Reflection & Difficulty Calibration
* **Design Philosophy:** Rather than creating synthetic puzzle-boxes, FinVault reflects real-world microservice architectures where REST APIs communicate over loopback and file storage lacks strict content-type enforcement.
* **Difficulty Curve:**
  * *Phase 1 (Reconnaissance):* Gentle ramp-up ensuring basic port scanning and HTTP tooling work.
  * *Phase 2 (Client/Input Exploitation):* Tests fundamental OWASP principles (SQLi, IDOR).
  * *Phase 3 (Pivoting & SSRF):* Requires thinking like an advanced adversary by chaining features to attack the underlying infrastructure.

