import os
import sqlite3
import urllib.request
from flask import Flask, request, render_template_string, redirect, url_for, session, send_from_directory, jsonify

app = Flask(__name__)
app.secret_key = "super_secret_insecure_key_12345"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "finvault.db")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    # Users table (Passwords in plaintext - OWASP A02 Cryptographic Failure)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            email TEXT,
            balance REAL,
            role TEXT,
            account_number TEXT,
            profile_pic TEXT
        )
    """)
    # Transactions table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            sender TEXT,
            receiver TEXT,
            amount REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            description TEXT
        )
    """)
    # Seed sample users if empty
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO users (username, password, email, balance, role, account_number, profile_pic) VALUES
            ('admin', 'admin@finvault2026!', 'admin@finvault.local', 250000.0, 'administrator', 'ACC-990001', 'default.png'),
            ('alice', 'alice123', 'alice@cybersec.org', 14500.50, 'customer', 'ACC-100204', 'default.png'),
            ('bob', 'passwordBob1', 'bob@cybersec.org', 3200.75, 'customer', 'ACC-100205', 'default.png'),
            ('charlie', 'charliePass!', 'charlie@cybersec.org', 850.00, 'customer', 'ACC-100206', 'default.png')
        """)
        cursor.execute("""
            INSERT INTO transactions (user_id, sender, receiver, amount, description) VALUES
            (2, 'alice', 'bob', 500.00, 'Project Consulting Fee'),
            (2, 'Salary Credit', 'alice', 15000.00, 'Monthly Internship Stipend'),
            (3, 'alice', 'bob', 500.00, 'Project Consulting Fee'),
            (1, 'Corporate Treasury', 'admin', 250000.00, 'Reserve Allocation')
        """)
        conn.commit()
    conn.close()

# Base Dark-Themed Professional UI Layout
LAYOUT_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} - FinVault Security Lab</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background-color: #0d1117; color: #c9d1d9; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }
        .navbar { background-color: #161b22; border-bottom: 1px solid #30363d; }
        .card { background-color: #161b22; border: 1px solid #30363d; border-radius: 8px; }
        .table { color: #c9d1d9; border-color: #30363d; }
        .table-dark { background-color: #161b22; }
        .btn-primary { background-color: #238636; border-color: #2ea043; }
        .btn-primary:hover { background-color: #2ea043; }
        .form-control { background-color: #0d1117; border: 1px solid #30363d; color: #c9d1d9; }
        .form-control:focus { background-color: #0d1117; color: #c9d1d9; border-color: #58a6ff; box-shadow: none; }
        .badge-warning { background-color: #d29922; color: #0d1117; }
        .badge-danger { background-color: #f85149; }
        .lab-badge { font-size: 0.8rem; padding: 4px 8px; border-radius: 4px; background: #21262d; border: 1px solid #f0883e; color: #f0883e; }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark mb-4">
        <div class="container">
            <a class="navbar-brand fw-bold text-success" href="/">
                🛡️ FinVault <span class="badge lab-badge">Vulnerable Web App Lab</span>
            </a>
            <div class="ms-auto d-flex align-items-center">
                {% if session.get('user_id') %}
                    <span class="me-3 text-secondary">Logged in as: <strong class="text-white">{{ session.get('username') }}</strong> ({{ session.get('role') }})</span>
                    <a href="/dashboard" class="btn btn-sm btn-outline-light me-2">Dashboard</a>
                    <a href="/transfer" class="btn btn-sm btn-outline-warning me-2">Transfer</a>
                    <a href="/profile" class="btn btn-sm btn-outline-info me-2">Profile</a>
                    {% if session.get('role') == 'administrator' %}
                        <a href="/admin" class="btn btn-sm btn-danger me-2">Admin Panel</a>
                    {% endif %}
                    <a href="/logout" class="btn btn-sm btn-outline-danger">Logout</a>
                {% else %}
                    <a href="/login" class="btn btn-sm btn-primary me-2">Login</a>
                {% endif %}
            </div>
        </div>
    </nav>
    <div class="container mb-5">
        {% block content %}{% endblock %}
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    content = """
    <div class="row justify-content-center">
        <div class="col-md-9 text-center py-5">
            <h1 class="display-4 fw-bold text-white mb-3">FinVault Real-Time Web Banking</h1>
            <p class="lead text-secondary">Industrial Web Application Security Assessment & Penetration Testing Environment</p>
            <div class="alert alert-dark border-secondary my-4 text-start">
                <h5 class="text-warning">🎯 Active Vulnerability Attack Surfaces:</h5>
                <ul class="mb-0">
                    <li><strong>OWASP A01:</strong> Broken Access Control (IDOR in statement viewer)</li>
                    <li><strong>OWASP A02:</strong> Cryptographic Failures (Plaintext sensitive storage)</li>
                    <li><strong>OWASP A03:</strong> SQL Injection (Classic authentication bypass & UNION-based extract)</li>
                    <li><strong>OWASP A05:</strong> Security Misconfiguration (Debug endpoints & verbose errors)</li>
                    <li><strong>OWASP A08:</strong> Unrestricted File Upload (Executable shell upload in profile avatar)</li>
                    <li><strong>OWASP A10:</strong> Server-Side Request Forgery (SSRF via remote avatar downloader)</li>
                    <li><strong>Cross-Site Request Forgery (CSRF):</strong> Unprotected state-changing transaction transfers</li>
                </ul>
            </div>
            {% if not session.get('user_id') %}
                <a href="/login" class="btn btn-primary btn-lg px-4 me-2">Go to Portal Login</a>
            {% else %}
                <a href="/dashboard" class="btn btn-success btn-lg px-4 me-2">Access Dashboard</a>
            {% endif %}
            <a href="/docs/api" class="btn btn-outline-secondary btn-lg px-4">View API Spec</a>
        </div>
    </div>
    """
    return render_template_string(LAYOUT_TEMPLATE.replace('{% block content %}{% endblock %}', content), title="Home")

# VULNERABILITY 1: SQL Injection in Login Authentication
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        conn = get_db()
        cursor = conn.cursor()
        
        # INTENTIONALLY VULNERABLE: Direct SQL string concatenation (SQLi)
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            if user:
                session["user_id"] = user["id"]
                session["username"] = user["username"]
                session["role"] = user["role"]
                session["account_number"] = user["account_number"]
                conn.close()
                return redirect(url_for("dashboard"))
            else:
                error = "Invalid username or password"
        except sqlite3.OperationalError as e:
            # INTENTIONALLY VULNERABLE: Verbose error message leak (A05)
            error = f"Database Error: {str(e)} | Executed Query: {query}"
        conn.close()

    content = """
    <div class="row justify-content-center">
        <div class="col-md-5">
            <div class="card p-4">
                <h3 class="fw-bold text-white mb-3 text-center">Customer Sign In</h3>
                {% if error %}
                    <div class="alert alert-danger font-monospace small">{{ error }}</div>
                {% endif %}
                <form method="POST">
                    <div class="mb-3">
                        <label class="form-label text-secondary">Username</label>
                        <input type="text" name="username" class="form-control" placeholder="e.g. alice or admin' OR 1=1--" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label text-secondary">Password</label>
                        <input type="password" name="password" class="form-control" placeholder="Password">
                    </div>
                    <button type="submit" class="btn btn-primary w-100 py-2">Log In</button>
                </form>
                <div class="mt-4 p-3 bg-dark rounded border border-secondary small text-secondary">
                    <strong>Demo Credentials:</strong><br>
                    Customer: <code>alice / alice123</code><br>
                    Admin: <code>admin / admin@finvault2026!</code><br>
                    <span class="text-warning">SQLi Bypass Payload:</span> <code>admin' --</code>
                </div>
            </div>
        </div>
    </div>
    """
    return render_template_string(LAYOUT_TEMPLATE.replace('{% block content %}{% endblock %}', content), title="Login", error=error)

# VULNERABILITY 2: Broken Access Control (IDOR in Dashboard / Statement)
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    # INTENTIONALLY VULNERABLE: Reads user_id from GET query parameter without authorization check!
    # If ?account_id is given, anyone can view any other user's balance and profile!
    target_user_id = request.args.get("account_id", session["user_id"])

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (target_user_id,))
    target_user = cursor.fetchone()

    cursor.execute("SELECT * FROM transactions WHERE user_id = ? ORDER BY id DESC", (target_user_id,))
    txs = cursor.fetchall()
    conn.close()

    content = """
    <div class="row">
        <div class="col-md-4">
            <div class="card p-4 mb-4">
                <h5 class="text-secondary text-uppercase small">Account Details</h5>
                {% if target_user %}
                    <h2 class="fw-bold text-white">{{ target_user.username }}</h2>
                    <p class="text-secondary mb-1">Account No: <span class="text-white">{{ target_user.account_number }}</span></p>
                    <p class="text-secondary mb-3">Role: <span class="badge bg-secondary">{{ target_user.role }}</span></p>
                    <h5 class="text-secondary text-uppercase small">Available Balance</h5>
                    <h1 class="display-5 fw-bold text-success mb-3">${{ "%.2f"|format(target_user.balance) }}</h1>
                    <div class="alert alert-warning py-1 small">
                        <strong>Security Notice:</strong> Viewing User ID: {{ target_user.id }}
                    </div>
                {% else %}
                    <div class="alert alert-danger">Account not found.</div>
                {% endif %}
            </div>
        </div>
        <div class="col-md-8">
            <div class="card p-4">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h4 class="fw-bold text-white mb-0">Transaction History</h4>
                    <span class="text-secondary small">IDOR endpoint: <code>/dashboard?account_id={{ target_user_id }}</code></span>
                </div>
                <div class="table-responsive">
                    <table class="table table-hover">
                        <thead>
                            <tr class="text-secondary">
                                <th>#</th>
                                <th>Timestamp</th>
                                <th>Sender</th>
                                <th>Receiver</th>
                                <th>Description</th>
                                <th>Amount</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for t in txs %}
                            <tr>
                                <td>{{ t.id }}</td>
                                <td class="text-secondary small">{{ t.timestamp }}</td>
                                <td>{{ t.sender }}</td>
                                <td>{{ t.receiver }}</td>
                                <td>{{ t.description }}</td>
                                <td class="text-success fw-bold">${{ "%.2f"|format(t.amount) }}</td>
                            </tr>
                            {% else %}
                            <tr><td colspan="6" class="text-center text-secondary">No transactions recorded.</td></tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
    """
    return render_template_string(LAYOUT_TEMPLATE.replace('{% block content %}{% endblock %}', content), title="Dashboard", target_user=target_user, txs=txs, target_user_id=target_user_id)

# VULNERABILITY 3: Cross-Site Request Forgery (CSRF) in Fund Transfer
@app.route("/transfer", methods=["GET", "POST"])
def transfer():
    if "user_id" not in session:
        return redirect(url_for("login"))

    msg = None
    msg_type = "info"
    if request.method == "POST":
        # INTENTIONALLY VULNERABLE: No CSRF Token validation!
        recipient = request.form.get("recipient", "")
        amount = float(request.form.get("amount", 0))

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT balance FROM users WHERE id = ?", (session["user_id"],))
        sender_balance = cursor.fetchone()["balance"]

        if amount <= 0:
            msg = "Transfer amount must be greater than zero."
            msg_type = "danger"
        elif sender_balance < amount:
            msg = "Insufficient funds in your account."
            msg_type = "danger"
        else:
            # Deduct from sender
            cursor.execute("UPDATE users SET balance = balance - ? WHERE id = ?", (amount, session["user_id"]))
            # Credit recipient (if exists)
            cursor.execute("UPDATE users SET balance = balance + ? WHERE username = ?", (amount, recipient))
            # Log transaction
            cursor.execute("INSERT INTO transactions (user_id, sender, receiver, amount, description) VALUES (?, ?, ?, ?, ?)",
                           (session["user_id"], session["username"], recipient, amount, "Direct Transfer"))
            conn.commit()
            msg = f"Successfully transferred ${amount:.2f} to {recipient}!"
            msg_type = "success"
        conn.close()

    content = """
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card p-4">
                <h3 class="fw-bold text-white mb-2">Fund Transfer</h3>
                <p class="text-secondary small mb-3">Instant Peer-to-Peer Settlement (Vulnerable to CSRF)</p>
                {% if msg %}
                    <div class="alert alert-{{ msg_type }}">{{ msg }}</div>
                {% endif %}
                <form method="POST">
                    <div class="mb-3">
                        <label class="form-label text-secondary">Recipient Username</label>
                        <input type="text" name="recipient" class="form-control" placeholder="e.g. bob" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label text-secondary">Amount ($USD)</label>
                        <input type="number" step="0.01" name="amount" class="form-control" placeholder="50.00" required>
                    </div>
                    <button type="submit" class="btn btn-warning w-100 py-2 fw-bold text-dark">Send Payment</button>
                </form>
            </div>
        </div>
    </div>
    """
    return render_template_string(LAYOUT_TEMPLATE.replace('{% block content %}{% endblock %}', content), title="Transfer Funds", msg=msg, msg_type=msg_type)

# VULNERABILITY 4: Unrestricted File Upload (RCE / Web Shell)
@app.route("/profile", methods=["GET", "POST"])
def profile():
    if "user_id" not in session:
        return redirect(url_for("login"))

    msg = None
    if request.method == "POST":
        file = request.files.get("avatar")
        if file and file.filename != "":
            # INTENTIONALLY VULNERABLE: No extension validation, saves arbitrary executable files!
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute("UPDATE users SET profile_pic = ? WHERE id = ?", (file.filename, session["user_id"]))
            conn.commit()
            conn.close()
            msg = f"File '{file.filename}' uploaded successfully to /uploads/{file.filename}"

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],))
    user = cursor.fetchone()
    conn.close()

    content = """
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card p-4">
                <h3 class="fw-bold text-white mb-3">User Profile & Avatar</h3>
                {% if msg %}
                    <div class="alert alert-success">{{ msg }}</div>
                {% endif %}
                <div class="mb-4 text-center">
                    <img src="/uploads/{{ user.profile_pic }}" alt="Avatar" class="rounded-circle border border-secondary mb-2" style="width: 100px; height: 100px; object-fit: cover;" onerror="this.src='https://via.placeholder.com/100/161b22/58a6ff?text=User'">
                    <p class="text-secondary small">Current: {{ user.profile_pic }}</p>
                </div>
                <form method="POST" enctype="multipart/form-data" class="mb-4">
                    <label class="form-label text-secondary">Upload New Avatar (Unrestricted File Upload Vulnerability)</label>
                    <input type="file" name="avatar" class="form-control mb-3" required>
                    <button type="submit" class="btn btn-outline-info w-100">Upload Avatar</button>
                </form>
                <hr class="border-secondary">
                <h5 class="text-white">Import Avatar from URL (SSRF)</h5>
                <form method="POST" action="/fetch-avatar">
                    <div class="input-group">
                        <input type="text" name="avatar_url" class="form-control" placeholder="http://127.0.0.1:5000/internal-admin" required>
                        <button class="btn btn-primary" type="submit">Fetch</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
    """
    return render_template_string(LAYOUT_TEMPLATE.replace('{% block content %}{% endblock %}', content), title="Profile", user=user, msg=msg)

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

# VULNERABILITY 5: Server-Side Request Forgery (SSRF)
@app.route("/fetch-avatar", methods=["POST"])
def fetch_avatar():
    if "user_id" not in session:
        return redirect(url_for("login"))
    avatar_url = request.form.get("avatar_url", "")
    try:
        # INTENTIONALLY VULNERABLE: Unfiltered internal HTTP requests allowed (SSRF)
        req = urllib.request.Request(avatar_url, headers={'User-Agent': 'FinVault-AvatarService/1.0'})
        with urllib.request.urlopen(req, timeout=3) as response:
            content = response.read()
            return f"<h4>SSRF Response from {avatar_url}:</h4><pre style='background:#161b22; color:#58a6ff; padding:15px;'>{content.decode('utf-8', errors='ignore')}</pre><a href='/profile'>Back</a>"
    except Exception as e:
        return f"<h4>SSRF Error:</h4><pre style='color:#f85149;'>{str(e)}</pre><a href='/profile'>Back</a>"

# SENSITIVE INTERNAL ENDPOINT (TARGET FOR SSRF)
@app.route("/internal-admin")
def internal_admin():
    # Only accessible via localhost/SSRF
    client_ip = request.remote_addr
    flag = "THM{SSRF_INTERNAL_API_EXPOSED_99410}"
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, password, email, role, balance FROM users")
    all_users = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify({
        "status": "success",
        "service": "FinVault Core Treasury Admin API",
        "client_ip": client_ip,
        "flag": flag,
        "system_secret_key": app.secret_key,
        "database_dump": all_users
    })

# ADMIN DASHBOARD
@app.route("/admin")
def admin_panel():
    if session.get("role") != "administrator":
        return "<h3>403 Forbidden: Administrator role required.</h3>", 403
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()
    return f"<h2>FinVault Admin Panel</h2><p>Welcome, {session.get('username')}</p><pre>{[dict(u) for u in users]}</pre><a href='/dashboard'>Return</a>"

# API DOCS ENDPOINT
@app.route("/docs/api")
def api_docs():
    return jsonify({
        "version": "v1.0-vulnerable",
        "endpoints": [
            {"path": "/login", "method": "POST", "vulnerability": "SQL Injection"},
            {"path": "/dashboard", "method": "GET", "parameters": ["account_id"], "vulnerability": "IDOR / Broken Access Control"},
            {"path": "/transfer", "method": "POST", "parameters": ["recipient", "amount"], "vulnerability": "Cross-Site Request Forgery"},
            {"path": "/profile", "method": "POST", "enctype": "multipart/form-data", "vulnerability": "Unrestricted Arbitrary File Upload"},
            {"path": "/fetch-avatar", "method": "POST", "parameters": ["avatar_url"], "vulnerability": "Server-Side Request Forgery"},
            {"path": "/internal-admin", "method": "GET", "vulnerability": "Unauthenticated Internal API Exposure"}
        ]
    })

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    init_db()
    print("[*] FinVault Vulnerable Web Application running on http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
