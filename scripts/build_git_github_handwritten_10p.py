#!/usr/bin/env python3
"""
Generate the 10-Page Handwritten Notebook Edition of:
  RTechLab — Git & GitHub Mastery (10-Page Handwritten Notes)
Features:
  - Crisp PURE WHITE (#ffffff) ruled notebook paper (no pink tint)
  - Friendly cartoon-style vector SVG illustrations on pages
  - Full, well-balanced A4 page density (no big empty gaps)
  - Subtle RTechLab watermark + Page 10 Author Profile & 4 QR Codes
"""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT_PDF = ROOT / "public" / "downloads" / "Git-GitHub-Mastery-Handwritten-Notes-10Page.pdf"
HTML_PATH = ROOT / "scripts" / "_git_github_handwritten_10p.html"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=JetBrains+Mono:wght@500;700&family=Patrick+Hand&display=swap');

@page {
  size: A4 portrait;
  margin: 0;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: 'Patrick Hand', 'Comic Sans MS', cursive, sans-serif;
  color: #0f172a;
  background: #ffffff;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

.sheet {
  position: relative;
  width: 210mm;
  height: 297mm;
  overflow: hidden;
  page-break-after: always;
  background-color: #ffffff;
  /* Pure white ruled notebook paper with subtle blue lines & clean slate margin */
  background-image:
    linear-gradient(to right, transparent 42px, #93c5fd 42px, #93c5fd 43.5px, transparent 43.5px),
    repeating-linear-gradient(to bottom, transparent 0px, transparent 22px, #e2e8f0 22px, #e2e8f0 23px);
  padding: 14px 18px 12px 54px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.sheet:last-child {
  page-break-after: auto;
}

.spiral {
  position: absolute;
  left: 6px;
  top: 16px;
  bottom: 16px;
  width: 26px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  pointer-events: none;
  z-index: 5;
}

.ring {
  width: 24px;
  height: 11px;
  border-radius: 99px;
  border: 2px solid #475569;
  background: linear-gradient(90deg, #94a3b8 0%, #f1f5f9 45%, #475569 100%);
  box-shadow: 1px 1px 2px rgba(0,0,0,0.2);
}

.watermark {
  position: absolute;
  top: 50%;
  left: 52%;
  transform: translate(-50%, -50%) rotate(-30deg);
  font-size: 54px;
  font-weight: 700;
  color: rgba(15, 23, 42, 0.04);
  letter-spacing: 3px;
  white-space: nowrap;
  pointer-events: none;
  z-index: 1;
}

.top-bar {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 6px;
  position: relative;
  z-index: 2;
}

.page-badge {
  background: #fffbeb;
  border: 2px solid #f59e0b;
  border-radius: 8px;
  padding: 3px 10px;
  font-size: 13px;
  font-weight: 700;
  color: #92400e;
  text-align: center;
  line-height: 1.15;
  transform: rotate(-2deg);
  box-shadow: 2px 2px 0 #fde68a;
  flex-shrink: 0;
}

.title-wrap {
  text-align: center;
  flex: 1;
}

.main-title {
  display: inline-block;
  background: #fde047;
  color: #0f172a;
  font-size: 27px;
  font-weight: 700;
  padding: 2px 18px;
  border-radius: 10px;
  border: 2px solid #0f172a;
  box-shadow: 3px 3px 0 #0f172a;
  letter-spacing: 0.5px;
  line-height: 1.1;
}

.sub-pill {
  display: inline-block;
  margin-top: 4px;
  background: #e0f2fe;
  border: 1.5px solid #0284c7;
  border-radius: 99px;
  padding: 1px 14px;
  font-size: 13.5px;
  font-weight: 700;
  color: #0c4a6e;
}

.dl-stamp {
  background: #eff6ff;
  border: 2px solid #2563eb;
  border-radius: 8px;
  padding: 3px 9px;
  font-size: 11.5px;
  font-weight: 700;
  color: #1e3a8a;
  text-align: center;
  line-height: 1.15;
  transform: rotate(2.5deg);
  box-shadow: 2px 2px 0 #bfdbfe;
  flex-shrink: 0;
}

.content {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
  position: relative;
  z-index: 2;
  padding: 2px 0;
}

.sec-h {
  display: inline-block;
  font-size: 16.5px;
  font-weight: 700;
  color: #0f172a;
  padding: 1px 11px;
  border-radius: 7px;
  margin-bottom: 4px;
  border: 1.6px solid #334155;
}
.bg-blue { background: #dbeafe; border-color: #2563eb; color: #1e3a8a; }
.bg-green { background: #dcfce7; border-color: #16a34a; color: #14532d; }
.bg-amber { background: #fef3c7; border-color: #d97706; color: #78350f; }
.bg-purple { background: #ede9fe; border-color: #7c3aed; color: #4c1d95; }
.bg-cyan { background: #cffafe; border-color: #0891b2; color: #164e63; }

.hl-y { background: #fef08a; padding: 0 4px; border-radius: 3px; font-weight: 700; }
.hl-g { background: #bbf7d0; padding: 0 4px; border-radius: 3px; font-weight: 700; }
.hl-b { background: #bfdbfe; padding: 0 4px; border-radius: 3px; font-weight: 700; }

.row { display: flex; gap: 10px; align-items: stretch; }
.col { flex: 1; display: flex; flex-direction: column; }
.col-6 { flex: 1.18; display: flex; flex-direction: column; }
.col-4 { flex: 0.82; display: flex; flex-direction: column; }

.card {
  background: rgba(255, 255, 255, 0.96);
  border: 1.8px solid #334155;
  border-radius: 10px;
  padding: 9px 12px;
  box-shadow: 2px 2px 0 rgba(15, 23, 42, 0.12);
}
.col > .card, .col-6 > .card, .col-4 > .card {
  flex: 1;
}

.card-blue { background: #f8fbff; border-color: #2563eb; }
.card-green { background: #f6fef9; border-color: #16a34a; }
.card-amber { background: #fffdf5; border-color: #d97706; }
.card-purple { background: #faf8ff; border-color: #7c3aed; }

.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; }
.grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 9px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 7px; }

p, li {
  font-size: 14.4px;
  line-height: 1.35;
}

ul.ticks { list-style: none; }
ul.ticks li::before { content: "✔ "; color: #16a34a; font-weight: 700; }
ul.cross { list-style: none; }
ul.cross li::before { content: "✘ "; color: #dc2626; font-weight: 700; }

table.nb-tbl {
  width: 100%;
  border-collapse: collapse;
  font-size: 13.6px;
  background: #ffffff;
  border: 1.8px solid #334155;
  border-radius: 8px;
  overflow: hidden;
}
table.nb-tbl th {
  background: #0f172a;
  color: #ffffff;
  padding: 6px 9px;
  text-align: left;
  font-size: 13.8px;
}
table.nb-tbl td {
  padding: 5.5px 9px;
  border-bottom: 1px solid #cbd5e1;
  vertical-align: top;
}
table.nb-tbl tr:nth-child(even) td {
  background: #f8fafc;
}

.code-term {
  background: #0f172a;
  color: #e2e8f0;
  border-radius: 9px;
  padding: 10px 13px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 11.5px;
  line-height: 1.48;
  border: 2px solid #334155;
  white-space: pre-wrap;
}
.kw { color: #38bdf8; font-weight: 700; }
.fn { color: #fcd34d; font-weight: 700; }
.str { color: #86efac; }
.cmt { color: #94a3b8; }

code {
  font-family: 'JetBrains Mono', monospace;
  font-size: 11.4px;
  background: #e2e8f0;
  color: #0f172a;
  padding: 0 4px;
  border-radius: 4px;
  font-weight: 700;
}

.flow-box {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
}
.f-step {
  flex: 1;
  background: #ffffff;
  border: 1.8px solid #1e293b;
  border-radius: 9px;
  padding: 8px 6px;
  text-align: center;
}
.f-arr {
  font-size: 21px;
  font-weight: 700;
  color: #2563eb;
  flex-shrink: 0;
}

.footer-banner {
  background: #0f172a;
  color: #ffffff;
  border-radius: 99px;
  padding: 5px 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  font-size: 13.5px;
  font-weight: 700;
  border: 2px solid #1e293b;
  position: relative;
  z-index: 2;
  margin-top: 6px;
}
.footer-pill {
  background: #fde047;
  color: #0f172a;
  padding: 1px 12px;
  border-radius: 99px;
  font-size: 13px;
}
"""

SPIRAL_HTML = '<div class="spiral">' + ('<div class="ring"></div>' * 24) + '</div>'


def wrap_page(page_num: int, title: str, subtitle: str, body_html: str) -> str:
    return f"""
    <section class="sheet">
      {SPIRAL_HTML}
      <div class="watermark">RTechLab · rtechlab.vercel.app/notes</div>
      <div class="top-bar">
        <div class="page-badge">Page<br>{page_num} of 10</div>
        <div class="title-wrap">
          <div class="main-title">{title}</div><br>
          <div class="sub-pill">✦ {subtitle} ✦</div>
        </div>
        <div class="dl-stamp">Download<br>from<br>rtechlab.vercel.app</div>
      </div>
      <div class="content">
        {body_html}
      </div>
      <div class="footer-banner">
        <span>⬇ Download Full 10-Page Git &amp; GitHub Handwritten Notes from</span>
        <span class="footer-pill">rtechlab.vercel.app/notes</span>
      </div>
    </section>
    """


def build_git_pages() -> str:
    pages = []

    # ── PAGE 1: WHAT IS GIT & GITHUB? (WITH CARTOON DEV + LAPTOP SVG) ──
    p1 = """
    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-blue">1. What is Git &amp; GitHub?</div>
        <div class="card">
          <p><span class="hl-y">Git</span> is a free, distributed <b>Version Control System</b> installed on your laptop that tracks every code change like a time machine.</p>
          <p style="margin-top:6px;"><span class="hl-g">GitHub</span> is the cloud platform where developers host Git repositories, collaborate via Pull Requests, and automate CI/CD deployments.</p>
          <p style="margin-top:6px;">Think of Git as your <span class="hl-b">local save-game system</span>, and GitHub as your <b>cloud portfolio &amp; team hub</b>!</p>
        </div>
      </div>
      <div class="col-4">
        <div class="card card-amber" style="text-align:center;">
          <!-- Cute Cartoon Developer Character + Laptop SVG -->
          <svg viewBox="0 0 220 130" width="100%" height="122">
            <!-- Speech bubbles -->
            <rect x="4" y="6" width="66" height="22" rx="6" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/>
            <text x="37" y="21" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#1e3a8a">git commit!</text>
            <rect x="148" y="6" width="68" height="22" rx="6" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6"/>
            <text x="182" y="21" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#14532d">git push 🚀</text>
            <!-- Cartoon Dev Head & Hoodie -->
            <circle cx="110" cy="40" r="21" fill="#fde68a" stroke="#0f172a" stroke-width="2.2"/>
            <path d="M89,36 Q110,10 131,36" fill="#0f172a"/>
            <!-- Glasses -->
            <rect x="95" y="34" width="12" height="9" rx="2" fill="#fff" stroke="#0f172a" stroke-width="1.8"/>
            <rect x="113" y="34" width="12" height="9" rx="2" fill="#fff" stroke="#0f172a" stroke-width="1.8"/>
            <line x1="107" y1="38" x2="113" y2="38" stroke="#0f172a" stroke-width="1.8"/>
            <circle cx="101" cy="38" r="2" fill="#0f172a"/>
            <circle cx="119" cy="38" r="2" fill="#0f172a"/>
            <path d="M104,49 Q110,54 116,49" fill="none" stroke="#0f172a" stroke-width="1.8"/>
            <!-- Hoodie Body -->
            <path d="M74,88 Q74,62 110,62 Q146,62 146,88 Z" fill="#2563eb" stroke="#0f172a" stroke-width="2.2"/>
            <!-- Laptop -->
            <rect x="68" y="80" width="84" height="44" rx="5" fill="#1e293b" stroke="#0f172a" stroke-width="2.2"/>
            <circle cx="110" cy="102" r="10" fill="#fde047"/>
            <text x="110" y="106" text-anchor="middle" font-size="10" font-weight="bold" fill="#0f172a">&lt;/&gt;</text>
          </svg>
          <ul class="ticks" style="text-align:left; margin-top:2px;">
            <li>Save Code Safely</li>
            <li>Work in Teams</li>
            <li>Build Dev Resume</li>
          </ul>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-amber">2. Git vs GitHub (Quick Comparison)</div>
        <table class="nb-tbl">
          <thead><tr><th>Git (Local Tool)</th><th>GitHub (Cloud Platform)</th></tr></thead>
          <tbody>
            <tr><td>Runs offline on Windows / Mac / Linux</td><td>Runs online at <code>github.com</code></td></tr>
            <tr><td>Tracks commits, branches &amp; diffs</td><td>Hosts repos, Issues, PRs &amp; CI/CD</td></tr>
            <tr><td>Open-source CLI by Linus Torvalds</td><td>100M+ developers &amp; open-source hub</td></tr>
            <tr><td>Saves snapshots in hidden <code>.git</code> folder</td><td>Provides cloud backup &amp; code review</td></tr>
          </tbody>
        </table>
      </div>
      <div class="col">
        <div class="sec-h bg-green">3. Why Students &amp; Devs Need Git</div>
        <div class="card card-green">
          <p>● <b>No More <code>final_v2_new.zip</code>:</b> One clean project folder forever.</p>
          <p>● <b>Undo Anything:</b> Broke your working app? Jump back in 2 seconds.</p>
          <p>● <b>MNC &amp; Internship Must:</b> Every tech interview tests Git &amp; PRs.</p>
          <p>● <b>Free Hosting:</b> Deploy websites free via GitHub Pages / Vercel.</p>
        </div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-cyan">4. Real-World GitHub Use Cases</div>
      <div class="grid-5">
        <div class="card" style="text-align:center;"><b>💻 Web Apps</b><br><span style="font-size:12px;">React, Next.js &amp; APIs</span></div>
        <div class="card" style="text-align:center;"><b>🤖 AI &amp; ML</b><br><span style="font-size:12px;">Python &amp; Notebooks</span></div>
        <div class="card" style="text-align:center;"><b>📱 Mobile Apps</b><br><span style="font-size:12px;">Android &amp; Flutter</span></div>
        <div class="card" style="text-align:center;"><b>⚙️ DevOps</b><br><span style="font-size:12px;">CI/CD &amp; Docker</span></div>
        <div class="card" style="text-align:center;"><b>🌍 Open Source</b><br><span style="font-size:12px;">GSoC &amp; Global PRs</span></div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-purple">5. Key Terms You Should Know</div>
      <div class="card">
        <div class="grid-2">
          <div>
            <p>● <span class="hl-y">Repository (Repo)</span> → Project folder + full <code>.git</code> history.</p>
            <p>● <span class="hl-b">Commit</span> → Permanent snapshot with a unique SHA hash.</p>
            <p>● <span class="hl-g">Staging Area</span> → Basket where you pick files before committing.</p>
          </div>
          <div>
            <p>● <span class="hl-y">Branch</span> → Safe parallel timeline for building new features.</p>
            <p>● <span class="hl-b">Remote (origin)</span> → Your cloud GitHub repository URL.</p>
            <p>● <span class="hl-g">HEAD</span> → Pointer showing your current active branch/commit.</p>
          </div>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(1, "GIT & GITHUB MASTERY", "Complete Handwritten Notes · Page 1", p1))

    # ── PAGE 2: 4-ZONE ARCHITECTURE, SETUP & .GITIGNORE ──
    p2 = """
    <div>
      <div class="sec-h bg-blue">1. The 4-Zone Git Flowchart (How Code Moves)</div>
      <div class="card card-blue">
        <div class="flow-box">
          <div class="f-step"><b>1. Working Dir</b><br><span style="font-size:12px;">Edit code locally</span></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#eff6ff;border-color:#2563eb;"><b>2. Staging Area</b><br><code>git add .</code></div><div class="f-arr">→</div>
          <div class="f-step"><b>3. Local Repo</b><br><code>git commit</code></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#dcfce7;border-color:#16a34a;"><b>4. GitHub Cloud</b><br><code>git push</code></div>
        </div>
        <p style="text-align:center;margin-top:8px;"><span class="hl-y">Reverse Flow:</span> <code>git fetch</code> (safe download) · <code>git pull</code> (download + merge) · <code>git restore</code> (undo local edit)</p>
      </div>
    </div>

    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-green">2. One-Time Laptop Setup (Run Once)</div>
        <div class="code-term"><span class="cmt"># 1. Set your identity for every commit</span>
<span class="kw">git config</span> --global user.name <span class="str">"Rahul Patel"</span>
<span class="kw">git config</span> --global user.email <span class="str">"you@example.com"</span>
<span class="kw">git config</span> --global init.defaultBranch main

<span class="cmt"># 2. Generate SSH Key for password-less GitHub push</span>
<span class="fn">ssh-keygen</span> -t ed25519 -C <span class="str">"you@example.com"</span>
<span class="fn">ssh</span> -T git@github.com   <span class="cmt"># Test connection!</span></div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-amber">3. Cartoon Vault Rule 🔐</div>
        <div class="card card-amber" style="text-align:center;">
          <svg viewBox="0 0 180 95" width="100%" height="90">
            <rect x="20" y="18" width="58" height="62" rx="8" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
            <text x="49" y="45" text-anchor="middle" font-size="13" font-weight="bold" fill="#991b1b">.env</text>
            <text x="49" y="63" text-anchor="middle" font-size="10" fill="#991b1b">API Keys!</text>
            <path d="M85,48 L108,48" stroke="#dc2626" stroke-width="2.5"/>
            <circle cx="138" cy="48" r="24" fill="#dcfce7" stroke="#16a34a" stroke-width="2.2"/>
            <text x="138" y="45" text-anchor="middle" font-size="11" font-weight="bold" fill="#14532d">BLOCKED</text>
            <text x="138" y="59" text-anchor="middle" font-size="9.5" fill="#14532d">.gitignore</text>
          </svg>
          <p style="font-size:12.8px;">Keep secrets out of GitHub forever using <code>.gitignore</code>!</p>
        </div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-purple">4. What Never Goes Into Git (.gitignore Cheat Sheet)</div>
      <table class="nb-tbl">
        <thead><tr><th>Pattern in .gitignore</th><th>What It Blocks</th><th>Why You Must Ignore It</th></tr></thead>
        <tbody>
          <tr><td><code>.env</code> / <code>*.key</code> / <code>*.pem</code></td><td>Environment &amp; private keys</td><td>Prevents hackers from stealing Razorpay/DB passwords</td></tr>
          <tr><td><code>node_modules/</code> / <code>venv/</code></td><td>Installed libraries</td><td>Thousands of heavy files — reinstallable via <code>package.json</code></td></tr>
          <tr><td><code>dist/</code> / <code>build/</code> / <code>out/</code></td><td>Compiled production bundles</td><td>Auto-generated on server; clutters commit diffs</td></tr>
          <tr><td><code>.DS_Store</code> / <code>*.log</code></td><td>OS &amp; runtime log files</td><td>Personal machine junk teammates don't need</td></tr>
        </tbody>
      </table>
    </div>

    <div class="row">
      <div class="col">
        <div class="card card-green">
          <div class="sec-h bg-green">Do's (✔)</div>
          <ul class="ticks">
            <li>Create <code>.gitignore</code> BEFORE your very first <code>git add .</code></li>
            <li>Use SSH keys (<code>ed25519</code>) instead of typing passwords.</li>
          </ul>
        </div>
      </div>
      <div class="col">
        <div class="card card-amber">
          <div class="sec-h bg-amber">Don'ts (✘)</div>
          <ul class="cross">
            <li>Never commit <code>.env</code> — deleting it later still leaves it in <code>.git</code> history!</li>
            <li>Never track large video/ZIP binaries directly in normal Git.</li>
          </ul>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(2, "GIT ARCHITECTURE", "4-Zone Flowchart, Setup & .gitignore", p2))

    # ── PAGE 3: DAILY 6-COMMAND LOOP ──
    p3 = """
    <div>
      <div class="sec-h bg-blue">1. The Daily 6-Command Loop (90% of Software Engineering)</div>
      <table class="nb-tbl">
        <thead><tr><th>Step</th><th>Command</th><th>What It Actually Does</th></tr></thead>
        <tbody>
          <tr><td><b>1</b></td><td><code>git init</code></td><td>Initializes a brand-new Git repository in current folder</td></tr>
          <tr><td><b>2</b></td><td><code>git clone &lt;url&gt;</code></td><td>Downloads an existing GitHub repository to your laptop</td></tr>
          <tr><td><b>3</b></td><td><code>git status</code></td><td>Shows modified, untracked &amp; staged files (run this often!)</td></tr>
          <tr><td><b>4</b></td><td><code>git add .</code></td><td>Moves all changed files into the Staging Area</td></tr>
          <tr><td><b>5</b></td><td><code>git commit -m "msg"</code></td><td>Saves a permanent, labeled snapshot in local history</td></tr>
          <tr><td><b>6</b></td><td><code>git push origin main</code></td><td>Uploads your local commits to GitHub cloud</td></tr>
          <tr><td><b>7</b></td><td><code>git pull origin main</code></td><td>Downloads &amp; merges teammates' latest GitHub commits</td></tr>
        </tbody>
      </table>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-green">2. Write Pro Commit Messages (Conventional Commits)</div>
        <table class="nb-tbl">
          <thead><tr><th>Prefix</th><th>When to Use</th><th>Clean Example</th></tr></thead>
          <tbody>
            <tr><td><code>feat:</code></td><td>Adding a new feature or page</td><td><code>feat: add UPI QR checkout</code></td></tr>
            <tr><td><code>fix:</code></td><td>Fixing a bug or broken UI</td><td><code>fix: mobile scroll freeze</code></td></tr>
            <tr><td><code>docs:</code></td><td>Updating README or notes</td><td><code>docs: update setup steps</code></td></tr>
            <tr><td><code>refactor:</code></td><td>Cleaning code cleanly</td><td><code>refactor: extract auth helper</code></td></tr>
            <tr><td><code>chore:</code></td><td>Configs / dependencies</td><td><code>chore: bump vite to v8</code></td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-purple">3. Real Terminal Session Example</div>
        <div class="code-term"><span class="kw">git status</span>                       <span class="cmt"># Check what changed</span>
<span class="kw">git add</span> src/App.jsx              <span class="cmt"># Stage specific file (or 'git add .')</span>
<span class="kw">git commit</span> -m <span class="str">"feat: add dark mode toggle"</span>
<span class="kw">git push</span> origin main             <span class="cmt"># Live on GitHub!</span></div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-amber">4. Pro Habit 💡</div>
        <div class="card card-amber">
          <ul class="ticks">
            <li>Commit small, logical changes often.</li>
            <li>Always pull before starting new work.</li>
            <li>Never write <code>"asdf"</code> or <code>"update"</code> as commit messages!</li>
          </ul>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(3, "DAILY COMMANDS", "The 6-Command Loop & Commit Hygiene", p3))

    # ── PAGE 4: BRANCHING, MERGING & CONFLICTS ──
    p4 = """
    <div>
      <div class="sec-h bg-blue">1. Branch → Build → Merge Flowchart (Never Break Main!)</div>
      <div class="card card-blue">
        <div class="flow-box">
          <div class="f-step"><b>1. main</b><br><span style="font-size:12px;">Live production code</span></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#eff6ff;border-color:#2563eb;"><b>2. feature/ui</b><br><code>git switch -c</code></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#fef3c7;border-color:#d97706;"><b>3. Test &amp; Review</b><br><span style="font-size:12px;">Zero bugs!</span></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#dcfce7;border-color:#16a34a;"><b>4. Merged!</b><br><code>git merge</code></div>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-amber">2. Essential Branching Commands</div>
        <table class="nb-tbl">
          <thead><tr><th>Command</th><th>Purpose</th></tr></thead>
          <tbody>
            <tr><td><code>git branch</code></td><td>List all local branches (<code>*</code> = active)</td></tr>
            <tr><td><code>git switch -c feat/login</code></td><td>Create &amp; switch to new branch</td></tr>
            <tr><td><code>git switch main</code></td><td>Switch back to <code>main</code> branch</td></tr>
            <tr><td><code>git merge feat/login</code></td><td>Merge feature commits into current branch</td></tr>
            <tr><td><code>git rebase main</code></td><td>Replay commits cleanly on top of <code>main</code></td></tr>
            <tr><td><code>git branch -d feat/login</code></td><td>Delete branch after safe merge</td></tr>
          </tbody>
        </table>
      </div>
      <div class="col-4">
        <div class="sec-h bg-green">3. Cartoon Branch Tree 🌳</div>
        <div class="card card-green" style="text-align:center;">
          <svg viewBox="0 0 180 120" width="100%" height="112">
            <!-- main trunk -->
            <line x1="25" y1="90" x2="160" y2="90" stroke="#0f172a" stroke-width="3.5"/>
            <circle cx="35" cy="90" r="8" fill="#2563eb" stroke="#0f172a" stroke-width="2"/>
            <circle cx="70" cy="90" r="8" fill="#2563eb" stroke="#0f172a" stroke-width="2"/>
            <circle cx="145" cy="90" r="9" fill="#16a34a" stroke="#0f172a" stroke-width="2"/>
            <!-- feature branch -->
            <path d="M70,90 Q85,38 100,38 L125,38 Q138,38 145,90" fill="none" stroke="#d97706" stroke-width="3"/>
            <circle cx="102" cy="38" r="7" fill="#fde047" stroke="#0f172a" stroke-width="2"/>
            <circle cx="126" cy="38" r="7" fill="#fde047" stroke="#0f172a" stroke-width="2"/>
            <text x="114" y="22" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400e">feature/ui</text>
            <text x="45" y="110" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f172a">main</text>
            <text x="145" y="110" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#14532d">Merged!</text>
          </svg>
          <p style="font-size:12.5px;"><b>Merge</b> keeps full history; <b>Rebase</b> makes it a straight line.</p>
        </div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-purple">4. How to Fix a Merge Conflict in 4 Simple Steps</div>
      <div class="code-term">1. Open the conflicted file — look for &lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD and &gt;&gt;&gt;&gt;&gt;&gt;&gt; feature/ui
2. Keep the exact code you want &amp; delete the conflict marker lines (&lt;&lt;&lt; === &gt;&gt;&gt;)
3. Stage the resolved file:   <span class="kw">git add</span> &lt;filename&gt;
4. Complete the merge commit:  <span class="kw">git commit</span> -m <span class="str">"fix: resolve merge conflict"</span></div>
    </div>
    """
    pages.append(wrap_page(4, "BRANCHING & MERGING", "Safe Parallel Work & Conflict Resolution", p4))

    # ── PAGE 5: UNDOING MISTAKES & REFLOG ──
    p5 = """
    <div>
      <div class="sec-h bg-blue">1. Which Undo Command Should You Run? (Zero-Panic Table)</div>
      <table class="nb-tbl">
        <thead><tr><th>Your Situation</th><th>Run This Exact Command</th><th>Safety Level</th></tr></thead>
        <tbody>
          <tr><td>Discard edits in an uncommitted file</td><td><code>git restore app.js</code></td><td>Overwrites local edits</td></tr>
          <tr><td>Unstage a file before committing</td><td><code>git restore --staged .</code></td><td><span class="hl-g">100% Safe</span></td></tr>
          <tr><td>Fix typo in last commit message</td><td><code>git commit --amend -m "new"</code></td><td>Local branch only</td></tr>
          <tr><td>Undo last commit, keep code staged</td><td><code>git reset --soft HEAD~1</code></td><td><span class="hl-g">100% Safe</span></td></tr>
          <tr><td>Undo last commit, keep code unstaged</td><td><code>git reset --mixed HEAD~1</code></td><td>Safe locally</td></tr>
          <tr><td>Safely undo a pushed public commit</td><td><code>git revert &lt;commit-hash&gt;</code></td><td><span class="hl-b">Best for teams!</span></td></tr>
          <tr><td>Save unfinished work before switching</td><td><code>git stash push -m "wip"</code></td><td><span class="hl-g">100% Safe</span></td></tr>
          <tr><td>Bring stashed work back later</td><td><code>git stash pop</code></td><td><span class="hl-g">100% Safe</span></td></tr>
        </tbody>
      </table>
    </div>

    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-purple">2. Time Travel Rescue: git reflog</div>
        <div class="code-term"><span class="cmt"># Accidentally ran git reset --hard? Don't panic!</span>
<span class="kw">git reflog</span>                      <span class="cmt"># Shows every HEAD movement</span>
<span class="kw">git switch</span> -c rescue HEAD@{2}   <span class="cmt"># Saves lost commits safely!</span></div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-amber">3. Time Machine ⏰</div>
        <div class="card card-amber" style="text-align:center;">
          <svg viewBox="0 0 160 80" width="100%" height="76">
            <circle cx="80" cy="40" r="28" fill="#fef08a" stroke="#0f172a" stroke-width="2.4"/>
            <line x1="80" y1="40" x2="80" y2="21" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/>
            <line x1="80" y1="40" x2="95" y2="46" stroke="#2563eb" stroke-width="2.5" stroke-linecap="round"/>
            <path d="M40,26 A45,45 0 0,0 40,56" fill="none" stroke="#16a34a" stroke-width="2.5"/>
          </svg>
          <p style="font-size:12.5px;"><code>reflog</code> keeps deleted commits for 30+ days locally!</p>
        </div>
      </div>
    </div>

    <div class="card card-green">
      <p><b>⚠ Golden Team Rule:</b> On a shared GitHub branch, NEVER run <code>git reset --hard</code> + <code>git push --force</code>. Always use <code>git revert</code> so your teammates' commit history never breaks!</p>
    </div>
    """
    pages.append(wrap_page(5, "UNDO & TIME TRAVEL", "restore, reset, revert, stash & git reflog", p5))

    # ── PAGE 6: GITHUB PULL REQUESTS ──
    p6 = """
    <div>
      <div class="sec-h bg-blue">1. The 6-Step Fork &amp; Pull Request Flowchart</div>
      <div class="card card-blue">
        <div class="flow-box" style="margin-bottom:8px;">
          <div class="f-step"><b>1. FORK</b><br><span style="font-size:11.5px;">Copy repo on GitHub</span></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#eff6ff;border-color:#2563eb;"><b>2. CLONE</b><br><code>git clone</code></div><div class="f-arr">→</div>
          <div class="f-step"><b>3. BRANCH</b><br><code>switch -c fix</code></div>
        </div>
        <div class="flow-box">
          <div class="f-step"><b>4. COMMIT</b><br><code>add &amp; commit</code></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#fef3c7;border-color:#d97706;"><b>5. PUSH</b><br><code>push origin</code></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#dcfce7;border-color:#16a34a;"><b>6. PULL REQUEST</b><br><span style="font-size:11.5px;">Review &amp; Merged! 🎉</span></div>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-green">2. Fast Terminal Control with GitHub CLI (gh)</div>
        <table class="nb-tbl">
          <thead><tr><th>CLI Command</th><th>What It Does</th></tr></thead>
          <tbody>
            <tr><td><code>gh auth login</code></td><td>Authenticate GitHub CLI cleanly in 10 seconds</td></tr>
            <tr><td><code>gh repo fork --clone</code></td><td>Fork any repo &amp; clone locally in one step</td></tr>
            <tr><td><code>gh pr create --fill</code></td><td>Open a Pull Request directly from terminal</td></tr>
            <tr><td><code>gh pr status</code></td><td>Check CI checks and reviewer approvals</td></tr>
            <tr><td><code>gh pr merge --squash</code></td><td>Squash commits &amp; merge an approved PR</td></tr>
          </tbody>
        </table>
      </div>
      <div class="col-4">
        <div class="sec-h bg-amber">3. PR Merged Trophy 🏆</div>
        <div class="card card-amber" style="text-align:center;">
          <svg viewBox="0 0 150 95" width="100%" height="88">
            <path d="M50,20 L100,20 L93,54 Q75,68 57,54 Z" fill="#fde047" stroke="#0f172a" stroke-width="2.2"/>
            <rect x="69" y="60" width="12" height="16" fill="#f59e0b" stroke="#0f172a" stroke-width="1.8"/>
            <rect x="54" y="76" width="42" height="10" rx="3" fill="#0f172a"/>
            <text x="75" y="42" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f172a">PR #1</text>
          </svg>
          <p style="font-size:12.5px;">Write clear PR titles, screenshots &amp; link Issue numbers (<code>Closes #12</code>).</p>
        </div>
      </div>
    </div>

    <div class="card card-purple">
      <p><b>🔄 Keeping Your Fork Synced with Upstream:</b><br><code>git remote add upstream &lt;original-url&gt;</code> → <code>git fetch upstream</code> → <code>git merge upstream/main</code></p>
    </div>
    """
    pages.append(wrap_page(6, "PULL REQUESTS", "Open-Source Workflow & GitHub CLI (gh)", p6))

    # ── PAGE 7: GITHUB ACTIONS (CI/CD) ──
    p7 = """
    <div>
      <div class="sec-h bg-blue">1. CI/CD Automation Flowchart (Auto-Test &amp; Auto-Deploy)</div>
      <div class="card card-blue">
        <div class="flow-box">
          <div class="f-step"><b>TRIGGER</b><br><code>git push</code> / PR</div><div class="f-arr">→</div>
          <div class="f-step" style="background:#eff6ff;border-color:#2563eb;"><b>BUILD</b><br><code>npm ci &amp; build</code></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#fef3c7;border-color:#d97706;"><b>TEST</b><br><span style="font-size:12px;">Lint &amp; Unit Tests</span></div><div class="f-arr">→</div>
          <div class="f-step" style="background:#dcfce7;border-color:#16a34a;"><b>DEPLOY</b><br><span style="font-size:12px;">Live Website! 🚀</span></div>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-green">2. Minimal .github/workflows/ci.yml</div>
        <div class="code-term"><span class="kw">name:</span> CI Build &amp; Test
<span class="kw">on:</span> [push, pull_request]
<span class="kw">jobs:</span>
  build:
    <span class="kw">runs-on:</span> ubuntu-latest
    <span class="kw">steps:</span>
      - <span class="fn">uses:</span> actions/checkout@v4
      - <span class="fn">uses:</span> actions/setup-node@v4
        <span class="kw">with:</span> { node-version: 20 }
      - <span class="kw">run:</span> npm ci &amp;&amp; npm test &amp;&amp; npm run build</div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-amber">3. Cartoon CI Robot 🤖</div>
        <div class="card card-amber" style="text-align:center;">
          <svg viewBox="0 0 160 105" width="100%" height="98">
            <line x1="80" y1="10" x2="80" y2="24" stroke="#0f172a" stroke-width="2.5"/>
            <circle cx="80" cy="8" r="5" fill="#2563eb" stroke="#0f172a" stroke-width="1.5"/>
            <rect x="48" y="24" width="64" height="46" rx="10" fill="#dbeafe" stroke="#0f172a" stroke-width="2.2"/>
            <circle cx="67" cy="44" r="6" fill="#0f172a"/>
            <circle cx="93" cy="44" r="6" fill="#0f172a"/>
            <rect x="64" y="57" width="32" height="5" rx="2" fill="#16a34a"/>
            <rect x="54" y="74" width="52" height="22" rx="6" fill="#fde047" stroke="#0f172a" stroke-width="2"/>
            <text x="80" y="89" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#0f172a">PASS ✔</text>
          </svg>
          <p style="font-size:12.5px;">GitHub runs your tests on a fresh Ubuntu server automatically!</p>
        </div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-purple">4. Release Versioning (Semantic Tags) &amp; Team Flows</div>
      <div class="grid-2">
        <div class="card">
          <p>● <code>git tag v1.0.0</code> → Mark a stable production release</p>
          <p>● <code>git push origin v1.0.0</code> → Publish to GitHub Releases</p>
          <p>● <code>v2.1.4</code> = <b>MAJOR.MINOR.PATCH</b></p>
        </div>
        <div class="card card-green">
          <p>● <b>GitHub Flow:</b> <code>main</code> + short feature branches + PRs (Best for web apps!).</p>
          <p>● <b>Git Flow:</b> <code>main</code> + <code>develop</code> + <code>release</code> (Best for mobile/enterprise apps).</p>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(7, "GITHUB ACTIONS", "CI/CD Pipelines, Semantic Tags & Team Flows", p7))

    # ── PAGE 8: PRO DEBUGGING & GIT BISECT ──
    p8 = """
    <div>
      <div class="sec-h bg-blue">1. Inspecting Changes &amp; Logs Fast</div>
      <table class="nb-tbl">
        <thead><tr><th>Command</th><th>What It Reveals</th></tr></thead>
        <tbody>
          <tr><td><code>git log --oneline -n 10</code></td><td>Clean 1-line summary of the last 10 commits</td></tr>
          <tr><td><code>git log --graph --all</code></td><td>Visual ASCII branch &amp; merge tree in terminal</td></tr>
          <tr><td><code>git diff</code></td><td>Line-by-line unstaged changes before <code>git add</code></td></tr>
          <tr><td><code>git diff --staged</code></td><td>Exact changes queued inside your next commit</td></tr>
          <tr><td><code>git show &lt;hash&gt;</code></td><td>Full metadata and code diff of one specific commit</td></tr>
          <tr><td><code>git blame &lt;file&gt;</code></td><td>Shows who last edited each line &amp; in which commit</td></tr>
        </tbody>
      </table>
    </div>

    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-amber">2. Find Any Bug in O(log n) Steps with git bisect</div>
        <div class="code-term"><span class="kw">git bisect start</span>               <span class="cmt"># Start binary search in history</span>
<span class="kw">git bisect bad</span>                 <span class="cmt"># Current commit is broken</span>
<span class="kw">git bisect good v1.0.0</span>         <span class="cmt"># Last known working tag</span>
<span class="cmt"># Git checks out middle commits automatically — mark good/bad!</span>
<span class="kw">git bisect reset</span>               <span class="cmt"># Exit bisect mode when found</span></div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-green">3. Bug Detective 🔍</div>
        <div class="card card-green" style="text-align:center;">
          <svg viewBox="0 0 150 90" width="100%" height="84">
            <circle cx="62" cy="40" r="24" fill="#dbeafe" stroke="#0f172a" stroke-width="2.5"/>
            <line x1="80" y1="57" x2="105" y2="80" stroke="#0f172a" stroke-width="4.5" stroke-linecap="round"/>
            <!-- Cute Bug inside lens -->
            <ellipse cx="62" cy="42" rx="10" ry="12" fill="#ef4444" stroke="#0f172a" stroke-width="1.8"/>
            <line x1="48" y1="38" x2="76" y2="38" stroke="#0f172a" stroke-width="1.5"/>
            <line x1="48" y1="46" x2="76" y2="46" stroke="#0f172a" stroke-width="1.5"/>
          </svg>
          <p style="font-size:12.5px;">Search 1,000 commits in just <b>10 steps</b>!</p>
        </div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-purple">4. Git Hooks (Auto-Lint Before Commit) &amp; AI + Git</div>
      <div class="grid-2">
        <div class="card card-purple">
          <p>● <b>Pre-Commit Hook:</b> Runs ESLint / Prettier automatically in <code>.git/hooks/pre-commit</code> — blocks bad code from ever being committed!</p>
          <p>● <b>Husky + lint-staged:</b> Industry-standard JS/TS hook setup.</p>
        </div>
        <div class="card card-blue">
          <p>● <b>🤖 AI + Git Pro Tip:</b> Run <code>git diff --staged</code> and paste only the diff to an AI assistant to generate crisp release notes or catch edge-case bugs before pushing.</p>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(8, "PRO DEBUGGING", "git log, diff, blame, bisect & AI Workflows", p8))

    # ── PAGE 9: TOP 10 MOST-STARRED GITHUB REPOSITORIES ──
    p9 = """
    <div>
      <div class="sec-h bg-amber">1. Top 10 Most-Starred GitHub Repositories to Study &amp; Fork ⭐</div>
      <table class="nb-tbl">
        <thead><tr><th>#</th><th>Repository (github.com/...)</th><th>Why Developers Star &amp; Study It</th></tr></thead>
        <tbody>
          <tr><td><b>1</b></td><td><b>freeCodeCamp/freeCodeCamp</b></td><td>World's largest open-source coding curriculum &amp; PR practice</td></tr>
          <tr><td><b>2</b></td><td><b>codecrafters-io/build-your-own-x</b></td><td>Build Git, Docker, Redis &amp; Databases from scratch</td></tr>
          <tr><td><b>3</b></td><td><b>sindresorhus/awesome</b></td><td>Curated master directory of the best tech resources</td></tr>
          <tr><td><b>4</b></td><td><b>kamranahmedse/developer-roadmap</b></td><td>Interactive Frontend, Backend, DevOps &amp; AI roadmaps</td></tr>
          <tr><td><b>5</b></td><td><b>public-apis/public-apis</b></td><td>Free public REST APIs for portfolio &amp; hackathon apps</td></tr>
          <tr><td><b>6</b></td><td><b>jwasham/coding-interview-university</b></td><td>Complete CS &amp; DSA study plan used for FAANG prep</td></tr>
          <tr><td><b>7</b></td><td><b>donnemartin/system-design-primer</b></td><td>Scalability, caching &amp; system design interview diagrams</td></tr>
          <tr><td><b>8</b></td><td><b>Chalarangelo/30-seconds-of-code</b></td><td>Short, clean JS/Python snippets you can read in 30s</td></tr>
          <tr><td><b>9</b></td><td><b>torvalds/linux</b></td><td>The Linux kernel — created alongside Git by Linus Torvalds</td></tr>
          <tr><td><b>10</b></td><td><b>github/gitignore</b></td><td>Official <code>.gitignore</code> templates for every language</td></tr>
        </tbody>
      </table>
    </div>

    <div class="row">
      <div class="col">
        <div class="card card-blue">
          <div class="sec-h bg-blue">2. First Open-Source PR in 5 Minutes</div>
          <p>Search <code>firstcontributions/first-contributions</code> on GitHub — fork it, add your name, open a PR, and earn your first real merged open-source badge today!</p>
        </div>
      </div>
      <div class="col">
        <div class="card card-green">
          <div class="sec-h bg-green">3. GitHub Profile Readme Trick</div>
          <p>Create a repo with your exact GitHub username (<code>github.com/you/you</code>) and add a <code>README.md</code> — it appears on your profile homepage!</p>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(9, "TOP 10 REPOS", "Most-Starred GitHub Repos & Open-Source Career", p9))

    # ── PAGE 10: TOP 10 INTERVIEW Q&A + AUTHOR + 4 QRS + WHATSAPP DESK ──
    p10 = """
    <div>
      <div class="sec-h bg-blue">1. Top 10 Git &amp; GitHub Interview Questions</div>
      <div class="card">
        <div class="grid-2">
          <div>
            <p><b>1. Git vs GitHub?</b> Git = local VCS tool; GitHub = cloud repo &amp; PR platform.</p>
            <p><b>2. fetch vs pull?</b> <code>fetch</code> downloads safely; <code>pull</code> downloads + merges.</p>
            <p><b>3. merge vs rebase?</b> <code>merge</code> keeps branch graph; <code>rebase</code> makes linear history.</p>
            <p><b>4. reset vs revert?</b> <code>reset</code> rewrites local history; <code>revert</code> adds safe undo commit.</p>
            <p><b>5. --soft / --mixed / --hard?</b> Staged vs unstaged vs wiped edits.</p>
          </div>
          <div>
            <p><b>6. Staging Area?</b> Buffer between Working Dir &amp; Local Repo via <code>git add</code>.</p>
            <p><b>7. Detached HEAD?</b> Pointing to a raw commit hash; fix via <code>switch -c</code>.</p>
            <p><b>8. Merge Conflict?</b> Keep desired code, delete markers, <code>add</code> &amp; <code>commit</code>.</p>
            <p><b>9. git stash?</b> Temporarily shelves uncommitted edits (<code>stash pop</code>).</p>
            <p><b>10. Recover deleted commit?</b> Find SHA via <code>git reflog</code> &amp; branch it!</p>
          </div>
        </div>
      </div>
    </div>

    <div class="card card-amber">
      <div class="row" style="align-items:center;">
        <div style="flex:0 0 84px; text-align:center;">
          <img src="../DIGITAL/GIT_GITHUB_22RS/07_SOURCE_FILES/02_BRAND_ASSETS/rahul-patel.jpg" style="width:78px;height:78px;object-fit:cover;border-radius:10px;border:2px solid #0f172a;">
        </div>
        <div style="flex:1;">
          <p style="font-size:15.5px;"><b>Rahul Patel</b> <span class="hl-b">Founder &amp; Systems Architect, RTechLab</span></p>
          <p style="font-size:12.2px;">CEH (EC-Council) · CSCU · EHE &amp; SCSU · CompTIA Network+ &amp; CCNA Track · Director, IANT Computer Education, Palanpur · <b>10+ Years Experience · 3,000+ Students Trained</b></p>
          <p style="margin-top:4px;background:#fff;padding:4px 8px;border-left:3px solid #2563eb;border-radius:4px;font-size:12.5px;"><i>"Technology Made Practical — Code, Commit &amp; Ship. Built in India so every student gets ₹2,200-grade clarity for ₹22."</i></p>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="grid-4" style="text-align:center;">
        <div><img src="../DIGITAL/GIT_GITHUB_22RS/07_SOURCE_FILES/02_BRAND_ASSETS/qr_rahul_portfolio.png" style="width:68px;"><br><b style="font-size:11.5px;">rtechlab.vercel.app/tools</b></div>
        <div><img src="../DIGITAL/GIT_GITHUB_22RS/07_SOURCE_FILES/02_BRAND_ASSETS/qr_youtube_rtechlab.png" style="width:68px;"><br><b style="font-size:11.5px;">@RTechLabOfficial</b></div>
        <div><img src="../DIGITAL/GIT_GITHUB_22RS/07_SOURCE_FILES/02_BRAND_ASSETS/qr_instagram_rtechlab.png" style="width:68px;"><br><b style="font-size:11.5px;">@rtechlabofficial</b></div>
        <div><img src="../DIGITAL/GIT_GITHUB_22RS/07_SOURCE_FILES/02_BRAND_ASSETS/qr_whatsapp_community.png" style="width:68px;"><br><b style="font-size:11.5px;">WhatsApp: 7646892094</b></div>
      </div>
    </div>

    <div class="card card-green" style="display:flex;align-items:center;justify-content:space-between;padding:7px 12px;">
      <div>
        <b style="font-size:13.8px;">RTechLab Student Help Desk &amp; Career Guidance</b><br>
        <span style="font-size:12px;">Stuck on a Git merge conflict, SSH setup, or Open-Source PR? Message our desk!</span>
      </div>
      <span style="background:#16a34a;color:#fff;padding:5px 12px;border-radius:8px;font-weight:700;font-size:13px;">WhatsApp: +91 76468 92094</span>
    </div>
    """
    pages.append(wrap_page(10, "INTERVIEW Q&A & DESK", "Top 10 Questions, Author Profile & QR Links", p10))

    return "\n".join(pages)


def main() -> None:
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>RTechLab — Git & GitHub Mastery Handwritten Notes (10 Pages)</title>
<style>{CSS}</style>
</head>
<body>
{build_git_pages()}
</body>
</html>"""
    HTML_PATH.write_text(html_doc, encoding="utf-8")

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.goto(HTML_PATH.as_uri(), wait_until="networkidle")
        page.pdf(
            path=str(OUT_PDF),
            format="A4",
            print_background=True,
            margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
        )
        browser.close()

    print(f"Generated {OUT_PDF} ({OUT_PDF.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
