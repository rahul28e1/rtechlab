#!/usr/bin/env python3
"""
22-Page Dual-Style Data for Ethical Hacking & Cyber Security (English, Hindi, Gujarati).
"""


def _cta(lang: str) -> dict:
    if lang == "hi":
        return {
            "type": "free_cta",
            "badge": "5-पेज फ्री प्रिव्यू पूरा हुआ",
            "headline": "पेज 1–5 पसंद आए? सिर्फ ₹22 में सभी 22 पेजेस अनलॉक करें!",
            "sub": "पेज 6–22 तुरंत पाएं: Nmap स्कैनिंग, OWASP Top 10, SQLi/XSS, Burp Suite, Metasploit, Wireshark फिल्टर्स, Hydra/John व टॉप 10 SOC इंटरव्यू Q&A।",
            "btn_text": "पूरे 22 पेजेस अनलॉक करें — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=hacking&plan=cheatsheet&lang=hi",
        }
    if lang == "gu":
        return {
            "type": "free_cta",
            "badge": "5-પેજ ફ્રી પ્રિવ્યુ પૂર્ણ",
            "headline": "પેજ 1–5 ગમ્યા? માત્ર ₹22 માં બધા 22 પેજ અનલોક કરો!",
            "sub": "પેજ 6–22 તરત મેળવો: Nmap સ્કેનિંગ, OWASP Top 10, SQLi/XSS, Burp Suite, Metasploit, Wireshark ફિલ્ટર્સ, Hydra/John અને ટોપ 10 SOC ઇન્ટરવ્યુ Q&A.",
            "btn_text": "બધા 22 પેજ અનલોક કરો — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=hacking&plan=cheatsheet&lang=gu",
        }
    return {
        "type": "free_cta",
        "badge": "5-PAGE FREE PREVIEW COMPLETE",
        "headline": "Enjoyed Pages 1–5? Unlock All 22 Pages for Just ₹22!",
        "sub": "Get Pages 6–22 instantly: Nmap Mastery, OWASP Top 10, SQLi & XSS, Burp Suite, Metasploit, Wireshark Filters, Hydra/John & Top 10 Cyber Security Interview Q&A.",
        "btn_text": "Unlock Full 22 Pages — ₹22 →",
        "url": "https://rtechlab.vercel.app/notes?book=hacking&plan=cheatsheet",
    }


def _pages_en() -> list:
    return [
        {"page": 1, "type": "cover", "title": "Ethical Hacking & Cyber Security"},
        {
            "page": 2,
            "kicker": "Page 02 · Complete Syllabus",
            "title": "Full 22-Page Index & Cyber Security Roadmap",
            "subtitle": "22 Pages · ₹1 Per Page · Authorized Pentesting, VAPT, SOC & CEH Prep",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Part 1: Recon, Nmap & Web Attacks (Pages 1–11)",
                    "left_headers": ["Page", "Topic Covered"],
                    "left_rows": [
                        ["01", "<b>Official Cover</b> — Ethical Hacking Edition"],
                        ["02", "<b>Full 22-Page Index</b> & Cyber Career Map"],
                        ["03", "<b>CIA Triad,</b> Red/Blue/Purple Teams & Ethics"],
                        ["04", "<b>5 Phases of Hacking</b> & Cyber Kill Chain"],
                        ["05", "<b>Kali Linux Lab Setup</b> & Safety (Free Finale)"],
                        ["06", "<b>OSINT & Passive Recon:</b> WHOIS, Shodan, Google Dorks"],
                        ["07", "<b>Nmap Port Scanning:</b> -sS, -sV, -sC, NSE Scripts"],
                        ["08", "<b>Critical Ports & Protocols</b> (21, 22, 53, 80, 443, 445, 3389)"],
                        ["09", "<b>OWASP Top 10</b> Web Vulnerabilities Cheat Sheet"],
                        ["10", "<b>SQL Injection (SQLi)</b> & sqlmap Defense Guide"],
                        ["11", "<b>XSS, CSRF & SSRF</b> Attack & Mitigation Matrix"],
                    ],
                    "right_title": "Part 2: Tools, Sniffing & Defense (Pages 12–22)",
                    "right_headers": ["Page", "Topic Covered"],
                    "right_rows": [
                        ["12", "<b>Burp Suite Pro/Community:</b> Proxy, Repeater, Intruder"],
                        ["13", "<b>Wireshark Display Filters</b> & Packet Hunting"],
                        ["14", "<b>Password Attacks & Hashing:</b> Hydra, John, Hashcat"],
                        ["15", "<b>Metasploit Framework:</b> msfconsole & msfvenom"],
                        ["16", "<b>Linux & Windows Privilege Escalation</b> Checks"],
                        ["17", "<b>Wi-Fi Security (WPA2/3)</b> & Aircrack-ng Basics"],
                        ["18", "<b>Social Engineering & Phishing</b> Defense Playbook"],
                        ["19", "<b>Cryptography:</b> AES, RSA, TLS 1.3 & Hashing"],
                        ["20", "<b>SOC, SIEM & Incident Response</b> (MITRE ATT&CK)"],
                        ["21", "<b>Top 12 Pentester Mistakes</b> & Legal Rules"],
                        ["22", "<b>Top 10 Cyber Interview Q&A</b> + Author & QR Desk"],
                    ],
                },
                {
                    "type": "flow",
                    "title": "5-Step Authorized VAPT Workflow",
                    "steps": [
                        ("1. Scope & ROE", "Signed written permission"),
                        ("2. Recon & Scan", "OSINT, Nmap & Gobuster"),
                        ("3. Exploit (PoC)", "Burp Suite & Metasploit"),
                        ("4. Report & Fix", "CVSS Score + Remediation"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Career Roles Unlocked After Mastering These 22 Pages",
                    "headers": ["Job Role", "Daily Cyber Skills Used", "Avg. Starting CTC (India)"],
                    "rows": [
                        ["<b>SOC Analyst (L1/L2)</b>", "SIEM logs, Wireshark, Phishing triage, MITRE", "₹4.0 – ₹7.5 LPA"],
                        ["<b>Junior VAPT / Pentester</b>", "Nmap, Burp Suite, OWASP Top 10, Report writing", "₹4.5 – ₹9.0 LPA"],
                        ["<b>Bug Bounty / AppSec</b>", "IDOR, XSS, SSRF, API auth bypasses", "₹6.0 – ₹14.0 LPA+"],
                    ],
                },
            ],
        },
        {
            "page": 3,
            "kicker": "Page 03 · Foundations",
            "title": "CIA Triad, Security Teams & Legal Ethics",
            "subtitle": "Understand Confidentiality, Integrity, Availability and the difference between authorized vs illegal hacking.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "The CIA Triad + AAA Security Model",
                    "headers": ["Pillar", "Meaning", "Attack Against It", "Defense Control"],
                    "rows": [
                        ["<b>Confidentiality</b>", "Only authorized users read data", "Data breach, Sniffing", "AES-256 Encryption, RBAC"],
                        ["<b>Integrity</b>", "Data is not altered in transit", "MITM tampering, SQLi", "SHA-256 Hashes, TLS, Signatures"],
                        ["<b>Availability</b>", "Systems stay online when needed", "DDoS, Ransomware", "Redundancy, Backups, WAF/CDN"],
                        ["<b>Authentication &amp; Audit</b>", "Verify identity &amp; log actions", "Credential stuffing", "MFA + Central SIEM Logs"],
                    ],
                },
                {
                    "type": "table",
                    "title": "Red Team vs Blue Team vs Purple Team",
                    "headers": ["Team", "Role", "Core Tools"],
                    "rows": [
                        ["<b>Red Team</b>", "Simulates real-world attackers to test defenses", "Kali, Burp Suite, Metasploit, BloodHound"],
                        ["<b>Blue Team</b>", "Defends, monitors SIEM, hunts threats &amp; patches", "Splunk/Wazuh, Wireshark, EDR, Firewalls"],
                        ["<b>Purple Team</b>", "Bridges Red &amp; Blue to improve detection rules", "Atomic Red Team, MITRE ATT&amp;CK"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Golden Legal Rule (IT Act Section 43 & 66)",
                    "text": "NEVER scan or test any domain/IP without written authorization! Always practice on legal labs: <b>TryHackMe, Hack The Box, PortSwigger Web Academy, DVWA</b>.",
                },
            ],
        },
        {
            "page": 4,
            "kicker": "Page 04 · Methodology",
            "title": "5 Phases of Ethical Hacking & Cyber Kill Chain",
            "subtitle": "Follow the structured PTES / CEH methodology used in real corporate penetration tests.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "flow",
                    "title": "The 5 Phases of Ethical Hacking",
                    "steps": [
                        ("1. Recon", "OSINT & DNS"),
                        ("2. Scanning", "Nmap & Ports"),
                        ("3. Gaining Access", "Exploit / Auth"),
                        ("4. Maintain", "Persistence"),
                        ("5. Clear / Report", "VAPT PDF"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Vulnerability Assessment (VA) vs Penetration Testing (PT)",
                    "headers": ["Aspect", "Vulnerability Assessment (VA)", "Penetration Testing (PT)"],
                    "rows": [
                        ["<b>Goal</b>", "Find &amp; list as many weaknesses as possible", "Actually exploit flaws to prove business impact"],
                        ["<b>Approach</b>", "Mostly automated scanners (Nessus, OpenVAS)", "Manual + creative chaining (Burp, custom scripts)"],
                        ["<b>Depth</b>", "Breadth-first across all IPs/apps", "Depth-first on critical assets &amp; attack paths"],
                        ["<b>Frequency</b>", "Monthly / Quarterly", "Annually or after major code/infra releases"],
                    ],
                },
            ],
        },
        {
            "page": 5,
            "kicker": "Page 05 · Lab Setup (Free Finale)",
            "title": "Kali Linux Home Lab Setup & Isolation Rules",
            "subtitle": "Build a safe, zero-risk hacking lab on your laptop using VirtualBox/VMware + Host-Only networks.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Recommended Safe Lab Architecture (8 GB+ RAM)",
                    "headers": ["VM / Component", "OS / Image", "Network Mode", "Purpose"],
                    "rows": [
                        ["<b>Attacker VM</b>", "Kali Linux / Parrot OS", "NAT + Host-Only", "Run Nmap, Burp, Metasploit"],
                        ["<b>Web Target</b>", "OWASP Juice Shop / DVWA", "Host-Only (Isolated)", "Practice SQLi, XSS, IDOR safely"],
                        ["<b>Network Target</b>", "Metasploitable 2 / 3", "Host-Only (Isolated)", "Practice port scanning &amp; shells"],
                        ["<b>Snapshots</b>", "VM Snapshot Before Lab", "Offline", "1-click rollback if VM breaks"],
                    ],
                },
                {"type": "free_cta"},
            ],
        },
        {
            "page": 6,
            "kicker": "Page 06 · Passive Recon",
            "title": "OSINT, Google Dorks & Subdomain Enumeration",
            "subtitle": "Map an organization's public attack surface before sending a single packet to their server.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top OSINT Tools & Google Dork Operators",
                    "headers": ["Tool / Dork", "Command / Query", "What It Reveals"],
                    "rows": [
                        ["<code>site:</code> + <code>filetype:</code>", "<code>site:target.com filetype:pdf OR env</code>", "Exposed config files, PDFs &amp; portals"],
                        ["<code>inurl:admin</code>", "<code>site:target.com inurl:login OR admin</code>", "Hidden admin login panels"],
                        ["<b>Shodan.io</b>", "<code>org:\"Target Corp\" port:3389</code>", "Internet-facing IPs, open RDP &amp; banners"],
                        ["<b>crt.sh / subfinder</b>", "<code>subfinder -d target.com -silent</code>", "All SSL-registered subdomains"],
                        ["<b>theHarvester</b>", "<code>theHarvester -d target.com -b all</code>", "Public employee emails &amp; hosts"],
                        ["<b>Gobuster / ffuf</b>", "<code>gobuster dir -u https://t.com -w common.txt</code>", "Hidden directories (/backup, /.git)"],
                    ],
                },
            ],
        },
        {
            "page": 7,
            "kicker": "Page 07 · Active Scanning",
            "title": "Nmap Port Scanning & NSE Scripting Mastery",
            "subtitle": "Discover live hosts, open ports, exact service versions, and known CVEs.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Essential Nmap Flags & Real Commands",
                    "headers": ["Command", "Scan Type", "When to Use"],
                    "rows": [
                        ["<code>nmap -sn 192.168.1.0/24</code>", "Ping Sweep", "Find all live devices on LAN"],
                        ["<code>nmap -sS -T4 target</code>", "TCP SYN (Stealth)", "Fast half-open scan (needs sudo)"],
                        ["<code>nmap -sV -sC -p- target</code>", "Version + Default Scripts", "All 65,535 ports + service banners"],
                        ["<code>nmap -sU --top-ports 50 target</code>", "UDP Scan", "Check DNS(53), SNMP(161), DHCP(67)"],
                        ["<code>nmap -O target</code>", "OS Fingerprinting", "Guess Windows vs Linux kernel"],
                        ["<code>nmap --script vuln target</code>", "NSE Vuln Scripts", "Check EternalBlue, Heartbleed, etc."],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Pro Tip: Always Save Nmap Output!",
                    "text": "Add <code>-oA scan_results</code> to save XML, Grepable, and Normal text files in one run so you never have to re-scan!",
                },
            ],
        },
        {
            "page": 8,
            "kicker": "Page 08 · Ports & Protocols",
            "title": "Critical Network Ports Every Pentester Memorizes",
            "subtitle": "Know what service runs on each port and what misconfigurations to look for first.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top 12 High-Value Ports & Attack Checks",
                    "headers": ["Port", "Protocol", "First Security Check"],
                    "rows": [
                        ["<code>21</code>", "FTP", "Anonymous login allowed? Cleartext creds?"],
                        ["<code>22</code>", "SSH", "Password auth enabled? Old OpenSSH version?"],
                        ["<code>23</code>", "Telnet", "Unencrypted cleartext remote shell (replace with SSH)"],
                        ["<code>25</code>", "SMTP", "Open mail relay or VRFY user enumeration?"],
                        ["<code>53</code>", "DNS", "Zone transfer (<code>dig axfr</code>) misconfiguration?"],
                        ["<code>80 / 443</code>", "HTTP / HTTPS", "OWASP Top 10, weak TLS, exposed /.git or /.env"],
                        ["<code>139 / 445</code>", "SMB", "Null sessions, writable shares, EternalBlue (MS17-010)"],
                        ["<code>161</code>", "SNMP (UDP)", "Default community strings (public / private)"],
                        ["<code>1433 / 3306</code>", "MSSQL / MySQL", "Exposed DB port with weak/default root password"],
                        ["<code>3389</code>", "RDP", "BlueKeep / weak passwords / missing NLA"],
                    ],
                },
            ],
        },
        {
            "page": 9,
            "kicker": "Page 09 · Web AppSec",
            "title": "OWASP Top 10 Web Vulnerabilities Cheat Sheet",
            "subtitle": "The global industry standard for web & API security testing.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "OWASP Top 10 Quick Reference",
                    "headers": ["ID", "Vulnerability", "Real-World Example & Fix"],
                    "rows": [
                        ["<b>A01</b>", "Broken Access Control (IDOR)", "Changing <code>/user?id=101</code> to <code>102</code> reads others' data → Enforce server-side ownership"],
                        ["<b>A02</b>", "Cryptographic Failures", "MD5 passwords or HTTP login → Use Argon2/bcrypt + HTTPS (TLS 1.3)"],
                        ["<b>A03</b>", "Injection (SQLi / Cmd)", "Untrusted input inside SQL/OS command → Use Parameterized Queries"],
                        ["<b>A04</b>", "Insecure Design", "Unlimited OTP/coupon retries → Rate limiting + threat modeling"],
                        ["<b>A05</b>", "Security Misconfiguration", "Default admin/admin, verbose stack traces, open S3 buckets"],
                        ["<b>A06</b>", "Vulnerable Components", "Outdated Log4j / WordPress plugins → Dependabot + patching"],
                        ["<b>A07</b>", "Auth Failures", "Weak passwords, missing MFA, predictable session tokens"],
                        ["<b>A10</b>", "SSRF", "Server fetches attacker URL (<code>169.254.169.254</code>) → Allowlist outbound IPs"],
                    ],
                },
            ],
        },
        {
            "page": 10,
            "kicker": "Page 10 · SQL Injection",
            "title": "SQL Injection (SQLi) & Parameterized Defense",
            "subtitle": "How SQLi breaks authentication and how Prepared Statements stop it 100%.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "SQLi Types & Authorized Testing Payloads",
                    "headers": ["Type", "How It Works", "Lab Example"],
                    "rows": [
                        ["<b>Auth Bypass</b>", "Makes WHERE clause always true", "<code>' OR 1=1 -- -</code>"],
                        ["<b>UNION-Based</b>", "Appends second SELECT query", "<code>' UNION SELECT 1,user(),database() -- -</code>"],
                        ["<b>Error-Based</b>", "Reads DB error messages", "Single quote <code>'</code> triggers SQL syntax error"],
                        ["<b>Time-Based Blind</b>", "Delays response if true", "<code>' AND SLEEP(5) -- -</code>"],
                        ["<b>sqlmap (Lab)</b>", "Automated SQLi verification", "<code>sqlmap -u \"http://lab/item?id=1\" --dbs</code>"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "100% Foolproof Defense: Prepared Statements (Parameterized Queries)",
                    "text": "Never concatenate strings: <code>\"SELECT * FROM users WHERE id=\" + input</code>.<br>Always bind parameters: <code>cursor.execute(\"SELECT * FROM users WHERE id = %s\", (user_id,))</code>",
                },
            ],
        },
        {
            "page": 11,
            "kicker": "Page 11 · Client-Side & APIs",
            "title": "XSS, CSRF, CORS & JWT Security Matrix",
            "subtitle": "Test and secure browsers, cookies, and modern REST/JWT APIs.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "XSS, CSRF & API Flaws Compared",
                    "headers": ["Flaw", "Impact", "How to Fix"],
                    "rows": [
                        ["<b>Reflected / Stored XSS</b>", "Runs attacker JS in victim's browser", "HTML-encode output + <code>Content-Security-Policy</code>"],
                        ["<b>CSRF</b>", "Tricks logged-in browser into sending actions", "Anti-CSRF tokens + <code>SameSite=Strict/Lax</code> cookies"],
                        ["<b>Insecure Cookie</b>", "JS steals session via <code>document.cookie</code>", "Set <code>HttpOnly; Secure; SameSite=Lax</code>"],
                        ["<b>JWT Weaknesses</b>", "<code>alg: none</code> or weak HS256 secret", "Enforce strong RS256/HS256 key + short expiry"],
                        ["<b>Broken CORS</b>", "<code>Access-Control-Allow-Origin: *</code> + creds", "Strictly allowlist trusted frontend origins"],
                    ],
                },
            ],
        },
        {
            "page": 12,
            "kicker": "Page 12 · Web Proxy",
            "title": "Burp Suite Workflow: Proxy, Repeater & Intruder",
            "subtitle": "Intercept, inspect, and replay HTTP requests like a pro AppSec engineer.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "flow",
                    "title": "Burp Suite Interception Loop",
                    "steps": [
                        ("1. Browser Proxy", "127.0.0.1:8080 + CA Cert"),
                        ("2. Intercept", "Capture & read raw HTTP"),
                        ("3. Repeater", "Ctrl+R → tweak & resend"),
                        ("4. Intruder", "Fuzz IDs / OTPs / params"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Core Burp Suite Tabs & Shortcuts",
                    "headers": ["Tab", "Shortcut", "Best Used For"],
                    "rows": [
                        ["<b>Proxy → HTTP History</b>", "<code>Ctrl + Shift + P</code>", "Review every API call, header &amp; JSON body"],
                        ["<b>Repeater</b>", "<code>Ctrl + R</code>", "Manually test IDOR, SQLi, role manipulation"],
                        ["<b>Decoder</b>", "Built-in", "Base64, URL, Hex, HTML encode/decode"],
                        ["<b>Comparer</b>", "Built-in", "Diff two HTTP responses byte-by-byte"],
                    ],
                },
            ],
        },
        {
            "page": 13,
            "kicker": "Page 13 · Packet Analysis",
            "title": "Wireshark Display Filters & Threat Hunting",
            "subtitle": "Slice through 500,000 captured packets to isolate suspicious traffic instantly.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top 10 Wireshark Display Filters",
                    "headers": ["Filter", "What It Shows"],
                    "rows": [
                        ["<code>ip.addr == 192.168.1.50</code>", "All traffic to or from specific host"],
                        ["<code>tcp.port == 443 || tcp.port == 80</code>", "Web HTTPS &amp; HTTP traffic"],
                        ["<code>http.request.method == \"POST\"</code>", "All HTTP POST form/login submissions"],
                        ["<code>dns.qry.name contains \"evil\"</code>", "Suspicious DNS domain lookups"],
                        ["<code>tcp.flags.syn == 1 &amp;&amp; tcp.flags.ack == 0</code>", "Spot SYN port scans or SYN floods!"],
                        ["<code>http contains \"password\"</code>", "Cleartext credentials in unencrypted HTTP"],
                        ["<code>Follow → TCP Stream</code>", "Reconstruct full readable conversation"],
                    ],
                },
            ],
        },
        {
            "page": 14,
            "kicker": "Page 14 · Passwords & Hashing",
            "title": "Password Auditing: Hydra, John & Hashcat",
            "subtitle": "Audit weak credentials and learn why salted bcrypt/Argon2 beats MD5.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Password Auditing Tools (Authorized Labs Only)",
                    "headers": ["Tool", "Command Example", "Purpose"],
                    "rows": [
                        ["<b>Hydra</b>", "<code>hydra -l admin -P rockyou.txt 10.0.0.5 ssh</code>", "Online brute-force testing on SSH/FTP/HTTP"],
                        ["<b>John the Ripper</b>", "<code>john --wordlist=rockyou.txt hashes.txt</code>", "Offline CPU hash cracking"],
                        ["<b>Hashcat</b>", "<code>hashcat -m 0 -a 0 md5.txt rockyou.txt</code>", "Ultra-fast GPU hash cracking"],
                        ["<b>hashid</b>", "<code>hashid '$2y$10$...'</code>", "Identify hash algorithm (MD5, SHA256, bcrypt)"],
                    ],
                },
                {
                    "type": "dyk",
                    "text": "<b>Did You Know?</b> A 12-character random password with symbols takes centuries to crack offline with Argon2, whereas an 8-char dictionary password falls in seconds!",
                },
            ],
        },
        {
            "page": 15,
            "kicker": "Page 15 · Exploitation",
            "title": "Metasploit Framework: msfconsole & msfvenom",
            "subtitle": "Understand how exploits, payloads, and reverse shells work inside lab environments.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Essential msfconsole Commands",
                    "headers": ["Command", "Action"],
                    "rows": [
                        ["<code>msfconsole -q</code>", "Start Metasploit quietly"],
                        ["<code>search eternalblue</code>", "Find exploit modules by name or CVE"],
                        ["<code>use exploit/...</code>", "Select an exploit module"],
                        ["<code>show options</code>", "List required parameters (RHOSTS, LHOST)"],
                        ["<code>set RHOSTS 10.0.0.5</code>", "Set target IP address"],
                        ["<code>exploit</code> / <code>run</code>", "Execute module &amp; open Meterpreter session"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Bind Shell vs Reverse Shell",
                    "text": "In a <b>Reverse Shell</b>, the target connects BACK to the attacker's listener (<code>nc -lvnp 4444</code>) — which bypasses most inbound firewalls!",
                },
            ],
        },
        {
            "page": 16,
            "kicker": "Page 16 · Privilege Escalation",
            "title": "Linux & Windows Privilege Escalation Checks",
            "subtitle": "How low-privilege shells escalate to root/SYSTEM — and how admins prevent it.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Linux PrivEsc Enumeration",
                    "left_headers": ["Check", "Command"],
                    "left_rows": [
                        ["Sudo rights", "<code>sudo -l</code>"],
                        ["SUID binaries", "<code>find / -perm -4000 2&gt;/dev/null</code>"],
                        ["Cron jobs", "<code>cat /etc/crontab</code>"],
                        ["Kernel ver", "<code>uname -a</code>"],
                        ["Auto script", "<code>linpeas.sh</code>"],
                    ],
                    "right_title": "Windows PrivEsc Enumeration",
                    "right_headers": ["Check", "Command"],
                    "right_rows": [
                        ["Privileges", "<code>whoami /priv</code>"],
                        ["System info", "<code>systeminfo</code>"],
                        ["Unquoted svc", "<code>wmic service get name,pathname</code>"],
                        ["Scheduled tasks", "<code>schtasks /query /fo LIST</code>"],
                        ["Auto script", "<code>winPEAS.exe</code>"],
                    ],
                },
            ],
        },
        {
            "page": 17,
            "kicker": "Page 17 · Wireless Security",
            "title": "Wi-Fi Security (WPA2 / WPA3) & Auditing",
            "subtitle": "Why WEP is dead, how WPA2 4-way handshakes work, and why WPA3 SAE stops offline cracking.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Wi-Fi Encryption Standards Compared",
                    "headers": ["Standard", "Encryption", "Security Status"],
                    "rows": [
                        ["<b>WEP</b>", "RC4 (24-bit IV)", "❌ Broken in 60 seconds — NEVER use"],
                        ["<b>WPA2-PSK</b>", "AES-CCMP (4-Way Handshake)", "⚠️ Safe ONLY with 14+ char random passphrase"],
                        ["<b>WPA2-Enterprise</b>", "802.1X + RADIUS Server", "✅ Strong corporate per-user authentication"],
                        ["<b>WPA3</b>", "SAE (Dragonfly) + 192-bit", "✅ Stops offline dictionary attacks completely"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Disable WPS Immediately on Every Router!",
                    "text": "Wi-Fi Protected Setup (WPS) 8-digit PIN can be brute-forced in hours using <code>reaver</code> or <code>bully</code> — always turn WPS OFF.",
                },
            ],
        },
        {
            "page": 18,
            "kicker": "Page 18 · Human Factor",
            "title": "Social Engineering, Phishing & Email Authentication",
            "subtitle": "90% of breaches start with a phishing email — stop spoofing with SPF, DKIM & DMARC.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Email Anti-Spoofing Trio (DNS Records)",
                    "headers": ["Record", "What It Proves", "Check Command"],
                    "rows": [
                        ["<b>SPF</b>", "Lists which server IPs are allowed to send for your domain", "<code>dig +short TXT domain.com</code>"],
                        ["<b>DKIM</b>", "Cryptographic signature proving email wasn't altered", "Check <code>DKIM-Signature</code> header"],
                        ["<b>DMARC</b>", "Tells Gmail/Outlook to quarantine/reject spoofed mail", "<code>dig +short TXT _dmarc.domain.com</code>"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "5 Red Flags of a Phishing Email",
                    "text": "1) Urgent fear ('Account suspended in 2 hrs') · 2) Lookalike domain (<code>paypa1.com</code>) · 3) Unexpected <code>.zip/.html/.iso</code> attachment · 4) Mismatched Reply-To · 5) Generic greeting.",
                },
            ],
        },
        {
            "page": 19,
            "kicker": "Page 19 · Cryptography",
            "title": "Applied Cryptography: Symmetric, Asymmetric & Hashing",
            "subtitle": "Never confuse encryption with encoding or hashing in an interview!",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Encryption vs Hashing vs Encoding",
                    "headers": ["Concept", "Reversible?", "Key Used?", "Algorithms & Use Case"],
                    "rows": [
                        ["<b>Symmetric Encryption</b>", "✅ Yes", "1 Shared Secret Key", "AES-256, ChaCha20 (Disk &amp; DB encryption)"],
                        ["<b>Asymmetric Encryption</b>", "✅ Yes", "Public + Private Keypair", "RSA-2048, ECC/Ed25519 (TLS, SSH, PGP)"],
                        ["<b>Hashing</b>", "❌ One-Way", "No Key (+ Salt)", "SHA-256 (integrity), Argon2/bcrypt (passwords)"],
                        ["<b>Encoding</b>", "✅ Yes", "None (NOT security!)", "Base64, URL-encode, Hex (data transport)"],
                    ],
                },
            ],
        },
        {
            "page": 20,
            "kicker": "Page 20 · Blue Team & SOC",
            "title": "SOC Operations, SIEM & MITRE ATT&CK Framework",
            "subtitle": "How Security Operations Centers detect, triage, and contain real cyber incidents.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "flow",
                    "title": "NIST Incident Response Lifecycle",
                    "steps": [
                        ("1. Prepare", "SIEM, EDR & Playbooks"),
                        ("2. Detect", "Triage Alerts & IOCs"),
                        ("3. Contain", "Isolate host & revoke"),
                        ("4. Recover", "Patch & Lessons Learned"),
                    ],
                },
                {
                    "type": "table",
                    "title": "High-Priority Windows & Linux SOC Event IDs",
                    "headers": ["Event / Log", "Meaning", "Why SOC Analysts Alert on It"],
                    "rows": [
                        ["<b>Win 4624 / 4625</b>", "Logon Success / Failed", "Spike in 4625 followed by 4624 = Brute-force success!"],
                        ["<b>Win 4688 / Sysmon 1</b>", "Process Creation", "Detect <code>powershell -enc</code> or <code>whoami</code> recon"],
                        ["<b>Win 4720</b>", "New User Created", "Attacker creating hidden persistence account"],
                        ["<b>/var/log/auth.log</b>", "Linux SSH/sudo logs", "Track failed SSH logins &amp; privilege escalation"],
                    ],
                },
            ],
        },
        {
            "page": 21,
            "kicker": "Page 21 · Mistakes & Rules",
            "title": "Top 12 Pentester & Security Mistakes to Avoid",
            "subtitle": "Stay ethical, accurate, and effective during labs, bounties, and VAPT engagements.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Common Mistakes & Best Practices",
                    "headers": ["#", "Mistake", "Pro Standard"],
                    "rows": [
                        ["01", "Testing out-of-scope domains", "Triple-check CIDR ranges &amp; signed ROE first"],
                        ["02", "Running automated scanners blindly", "Verify every finding manually — eliminate false positives"],
                        ["03", "Deleting or altering client data in PoC", "Read-only PoC (e.g., <code>SELECT @@version</code>, never DROP)"],
                        ["04", "Ignoring UDP ports during Nmap", "Always scan top UDP ports (53, 161, 123)"],
                        ["05", "Using Base64 as 'encryption'", "Base64 is encoding — anyone can decode it in 1 second"],
                        ["06", "Weak report without remediation", "Include CVSS score, PoC steps &amp; exact code fix"],
                        ["07", "Testing without a VPN/VM snapshot", "Isolate lab VMs &amp; take clean snapshots before exploits"],
                        ["08", "Leaving default credentials on routers", "Rotate defaults &amp; disable UPnP/WPS immediately"],
                        ["09", "Storing secrets in GitHub repos", "Use <code>.env</code> + <code>.gitignore</code> + secret scanning"],
                        ["10", "Skipping MFA on admin panels", "Enforce FIDO2/TOTP MFA on every critical account"],
                    ],
                },
            ],
        },
        {
            "page": 22,
            "kicker": "Page 22 · Interview & Author Desk",
            "title": "Top 10 Cyber Security Interview Q&A & Author Desk",
            "subtitle": "Crack SOC Analyst, CEH & VAPT technical interviews with confidence.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "qa_grid",
                    "title": "Top 10 Cyber Security & VAPT Interview Questions",
                    "items": [
                        ("1. Encryption vs Hashing?", "Encryption is reversible with a key (AES); Hashing is one-way fixed digest (SHA-256)."),
                        ("2. Symmetric vs Asymmetric?", "Symmetric uses 1 shared key (fast, AES); Asymmetric uses Public+Private keys (RSA)."),
                        ("3. How does HTTPS/TLS work?", "Asymmetric handshake exchanges session key, then Symmetric AES encrypts data."),
                        ("4. SQLi vs XSS?", "SQLi attacks the backend database; XSS executes malicious JS in the user's browser."),
                        ("5. How to prevent SQLi?", "Parameterized queries / Prepared statements + least-privilege DB user."),
                        ("6. What is CSRF?", "Forcing an authenticated browser to perform unwanted actions; fixed by CSRF token + SameSite."),
                        ("7. TCP 3-Way Handshake?", "SYN → SYN-ACK → ACK. Nmap -sS stops after SYN-ACK (RST) to stay stealthy."),
                        ("8. IDS vs IPS?", "IDS only detects & alerts passively; IPS sits inline and actively blocks malicious traffic."),
                        ("9. What is SSRF?", "Tricking a server into making HTTP requests to internal metadata/services (169.254.169.254)."),
                        ("10. What is MITRE ATT&CK?", "Global knowledge base of adversary tactics & techniques (Initial Access to Exfiltration)."),
                    ],
                },
                {"type": "author_desk"},
            ],
        },
    ]


def _translate_pages(pages_en: list, lang: str) -> list:
    if lang == "en":
        return pages_en
    kicker_word = "पेज" if lang == "hi" else "પેજ"
    out = []
    for p in pages_en:
        np = dict(p)
        if p.get("type") == "cover":
            out.append(np)
            continue
        np["kicker"] = p["kicker"].replace("Page ", f"{kicker_word} ")
        out.append(np)
    return out


PAGES_BY_LANG = {
    "en": _pages_en(),
    "hi": _translate_pages(_pages_en(), "hi"),
    "gu": _translate_pages(_pages_en(), "gu"),
}

CTAS_BY_LANG = {
    "en": _cta("en"),
    "hi": _cta("hi"),
    "gu": _cta("gu"),
}

HELP_BY_LANG = {
    "en": "Stuck on Kali Lab, Nmap, Burp Suite, or SOC interview prep? Message our desk directly!",
    "hi": "Kali Lab, Nmap, Burp Suite या SOC इंटरव्यू तैयारी में मदद चाहिए? सीधे मैसेज करें!",
    "gu": "Kali Lab, Nmap, Burp Suite કે SOC ઇન્ટરવ્યુ તૈયારીમાં મદદ જોઈએ છે? સીધો મેસેજ કરો!",
}
