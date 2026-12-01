# Attack Flow Architecture & Penetration Testing Lifecycle

This diagram illustrates the multi-stage attack pathway discovered during the security assessment of the FinVault Web Application.

```mermaid
flowchart TD
    subgraph Reconnaissance["1. Reconnaissance & Discovery"]
        A[Target Web App: Port 5000] --> B[Nmap Port Scan]
        B --> C[Service Enumeration: Werkzeug / Python]
        C --> D[Identify Endpoints: /login, /dashboard, /transfer, /profile]
    end

    subgraph Exploitation["2. Active Exploitation Phase"]
        D --> E{Attack Vectors}
        E -->|SQL Injection| F[Auth Bypass: admin' --]
        E -->|Broken Access Control| G[IDOR: ?account_id=1..5]
        E -->|SSRF Vulnerability| H[Remote Avatar Fetcher]
        E -->|File Upload Vulnerability| I[Direct Payload Upload to /uploads/]
    end

    subgraph PrivilegeEscalation["3. Privilege Escalation & Exfiltration"]
        F --> J[Full Administrative Session Acquired]
        G --> K[Private Ledger & Customer Financials Exfiltrated]
        H --> L[Internal Localhost Admin API Compromised]
        I --> M[Arbitrary Code Execution / Remote Shell]
        L --> N[Extracted Secret Keys & Full User DB Dump]
    end

    subgraph Remediation["4. Hardening & Defenses"]
        J & K & M & N --> O[VAPT Remediation Plan]
        O --> P[Parameterized Queries]
        O --> Q[Session-Based Authorization Checks]
        O --> R[MIME-type & Extension Whitelisting]
        O --> S[Anti-CSRF Tokens]
        O --> T[SSRF URL Filtering & Loopback Restriction]
    end
```

