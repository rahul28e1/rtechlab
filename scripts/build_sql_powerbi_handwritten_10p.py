#!/usr/bin/env python3
"""
Generate a 10-Page Illustrated Handwritten Notebook / Sketchnote PDF:
  Topic: SQL Database & Power BI (Complete Beginner to Job-Ready Notes)
  Brand: RTechLab (rtechlab.vercel.app/notes)

Rendered via Playwright Chromium for crisp vector typography, zero typos,
copy-pasteable SQL/DAX code, SVG diagrams, and authentic ruled-notebook look.
"""

from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT_PDF = ROOT / "public" / "downloads" / "SQL-Database-PowerBI-Handwritten-Notes-10Page.pdf"
HTML_PATH = ROOT / "scripts" / "_sql_powerbi_handwritten_10p.html"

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
  color: #1e293b;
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
  /* Ruled horizontal notebook lines */
  background-image:
    linear-gradient(to right, transparent 42px, #93c5fd 42px, #93c5fd 43.5px, transparent 43.5px),
    repeating-linear-gradient(to bottom, transparent 0px, transparent 22px, #e2e8f0 22px, #e2e8f0 23px);
  padding: 16px 20px 14px 56px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.sheet:last-child {
  page-break-after: auto;
}

/* Spiral binder rings on left margin */
.spiral {
  position: absolute;
  left: 6px;
  top: 18px;
  bottom: 18px;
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
  background: linear-gradient(90deg, #94a3b8 0%, #e2e8f0 45%, #475569 100%);
  box-shadow: 1px 1px 2px rgba(0,0,0,0.22);
}

/* Subtle diagonal watermark */
.watermark {
  position: absolute;
  top: 50%;
  left: 52%;
  transform: translate(-50%, -50%) rotate(-30deg);
  font-size: 54px;
  font-weight: 700;
  color: rgba(15, 23, 42, 0.045);
  letter-spacing: 3px;
  white-space: nowrap;
  pointer-events: none;
  z-index: 1;
}

/* Header row */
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
  padding: 2px 16px;
  border-radius: 10px;
  border: 2px solid #0f172a;
  box-shadow: 3px 3px 0 #0f172a;
  letter-spacing: 0.5px;
  line-height: 1.1;
}

.main-title.powerbi {
  background: #fcd34d;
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

/* Main content area */
.content {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-evenly;
  gap: 10px;
  position: relative;
  z-index: 2;
  padding: 4px 0;
}

/* Section Headings */
.sec-h {
  display: inline-block;
  font-size: 16px;
  font-weight: 700;
  color: #0f172a;
  padding: 1px 10px;
  border-radius: 7px;
  margin-bottom: 4px;
  border: 1.5px solid #334155;
}
.bg-blue { background: #dbeafe; border-color: #2563eb; color: #1e3a8a; }
.bg-pink { background: #fce7f3; border-color: #db2777; color: #831843; }
.bg-green { background: #dcfce7; border-color: #16a34a; color: #14532d; }
.bg-amber { background: #fef3c7; border-color: #d97706; color: #78350f; }
.bg-purple { background: #ede9fe; border-color: #7c3aed; color: #4c1d95; }
.bg-cyan { background: #cffafe; border-color: #0891b2; color: #164e63; }

/* Highlighter spans */
.hl-y { background: #fef08a; padding: 0 4px; border-radius: 3px; font-weight: 700; }
.hl-g { background: #bbf7d0; padding: 0 4px; border-radius: 3px; font-weight: 700; }
.hl-b { background: #bfdbfe; padding: 0 4px; border-radius: 3px; font-weight: 700; }
.hl-p { background: #fbcfe8; padding: 0 4px; border-radius: 3px; font-weight: 700; }

/* Cards & Grids */
.row {
  display: flex;
  gap: 10px;
  align-items: stretch;
}
.col { flex: 1; }
.col-6 { flex: 1.15; }
.col-4 { flex: 0.85; }

.card {
  background: rgba(255, 255, 255, 0.92);
  border: 1.8px solid #334155;
  border-radius: 10px;
  padding: 10px 13px;
  box-shadow: 2px 2px 0 rgba(15, 23, 42, 0.12);
}

.card-blue { background: #eff6ff; border-color: #2563eb; }
.card-green { background: #f0fdf4; border-color: #16a34a; }
.card-amber { background: #fffbeb; border-color: #d97706; }
.card-pink { background: #fdf2f8; border-color: #db2777; }
.card-purple { background: #f5f3ff; border-color: #7c3aed; }

.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; }
.grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; }

p, li {
  font-size: 14.3px;
  line-height: 1.34;
}

ul.ticks { list-style: none; }
ul.ticks li::before { content: "✔ "; color: #16a34a; font-weight: 700; }
ul.cross li { list-style: none; }
ul.cross li::before { content: "✘ "; color: #dc2626; font-weight: 700; }
ul.dots { padding-left: 15px; }

/* Tables */
table.nb-tbl {
  width: 100%;
  border-collapse: collapse;
  font-size: 12.6px;
  background: #ffffff;
  border: 1.8px solid #334155;
  border-radius: 8px;
  overflow: hidden;
}
table.nb-tbl th {
  background: #0f172a;
  color: #ffffff;
  padding: 5px 8px;
  text-align: left;
  font-size: 12.8px;
}
table.nb-tbl td {
  padding: 4.5px 8px;
  border-bottom: 1px solid #cbd5e1;
  vertical-align: top;
}
table.nb-tbl tr:nth-child(even) td {
  background: #f8fafc;
}

/* Code / SQL / DAX terminal boxes */
.code-term {
  background: #0f172a;
  color: #e2e8f0;
  border-radius: 9px;
  padding: 10px 13px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 11.4px;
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
  font-size: 11px;
  background: #e2e8f0;
  color: #0f172a;
  padding: 0 4px;
  border-radius: 4px;
  font-weight: 700;
}

/* Numbered circles */
.num-row {
  display: flex;
  align-items: flex-start;
  gap: 7px;
  margin-bottom: 4px;
}
.num-c {
  width: 19px;
  height: 19px;
  border-radius: 50%;
  color: #fff;
  font-size: 12px;
  font-weight: 700;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  margin-top: 1px;
}
.c1 { background: #ec4899; }
.c2 { background: #3b82f6; }
.c3 { background: #16a34a; }
.c4 { background: #f97316; }
.c5 { background: #8b5cf6; }
.c6 { background: #0891b2; }

/* Flow steps */
.flow-box {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 5px;
}
.f-step {
  flex: 1;
  background: #ffffff;
  border: 1.8px solid #1e293b;
  border-radius: 9px;
  padding: 6px 5px;
  text-align: center;
}
.f-arr {
  font-size: 20px;
  font-weight: 700;
  color: #dc2626;
  flex-shrink: 0;
}

/* Bottom CTA banner */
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


def wrap_page(page_num: int, title: str, subtitle: str, body_html: str, is_powerbi: bool = False) -> str:
    cls = "main-title powerbi" if is_powerbi else "main-title"
    return f"""
    <section class="sheet">
      {SPIRAL_HTML}
      <div class="watermark">RTechLab · rtechlab.vercel.app/notes</div>
      <div class="top-bar">
        <div class="page-badge">Page<br>{page_num} of 10</div>
        <div class="title-wrap">
          <div class="{cls}">{title}</div><br>
          <div class="sub-pill">✦ {subtitle} ✦</div>
        </div>
        <div class="dl-stamp">Download<br>from<br>rtechlab.vercel.app</div>
      </div>
      <div class="content">
        {body_html}
      </div>
      <div class="footer-banner">
        <span>⬇ Download Full 10-Page SQL &amp; Power BI Handwritten Notes from</span>
        <span class="footer-pill">rtechlab.vercel.app/notes</span>
      </div>
    </section>
    """


def build_pages() -> str:
    pages = []

    # ── PAGE 1: WHAT IS SQL & RDBMS? ──
    p1 = """
    <div class="row">
      <div class="col-6">
        <div class="sec-h bg-blue">1. What is SQL &amp; Database?</div>
        <div class="card">
          <p><span class="hl-y">Database</span> is an organized collection of data stored electronically so you can search, update &amp; analyze it in milliseconds.</p>
          <p style="margin-top:5px;"><span class="hl-g">SQL (Structured Query Language)</span> is the universal language used to talk to Relational Databases (RDBMS) like <b>MySQL, PostgreSQL, SQL Server &amp; Oracle</b>.</p>
          <p style="margin-top:5px;">Unlike Excel (which slows down at 1M rows), SQL handles <span class="hl-b">billions of rows</span> safely with multiple users!</p>
        </div>
      </div>
      <div class="col-4">
        <div class="card card-amber" style="text-align:center; height:100%; display:flex; flex-direction:column; justify-content:center;">
          <svg viewBox="0 0 220 115" width="100%" height="110">
            <ellipse cx="110" cy="24" rx="58" ry="15" fill="#3b82f6" stroke="#0f172a" stroke-width="2.2"/>
            <path d="M52,24 L52,90 C52,98 168,98 168,90 L168,24" fill="#dbeafe" stroke="#0f172a" stroke-width="2.2"/>
            <path d="M52,46 C52,54 168,54 168,46" fill="none" stroke="#1e40af" stroke-width="2"/>
            <path d="M52,68 C52,76 168,76 168,68" fill="none" stroke="#1e40af" stroke-width="2"/>
            <text x="110" y="27" text-anchor="middle" font-size="12.5" font-weight="bold" fill="#fff">RDBMS</text>
            <text x="110" y="61" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f172a">Tables + Rows</text>
            <text x="110" y="83" text-anchor="middle" font-size="11" font-weight="bold" fill="#0f172a">PK &amp; FK Keys</text>
          </svg>
          <ul class="ticks" style="text-align:left; margin-top:4px;">
            <li>Fast Querying (ms)</li>
            <li>Zero Data Duplication</li>
            <li>ACID Safe Transactions</li>
          </ul>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-pink">2. Excel vs SQL Database</div>
        <table class="nb-tbl">
          <thead><tr><th>Excel Spreadsheet</th><th>SQL Database</th></tr></thead>
          <tbody>
            <tr><td>Row limit ~10 Lakh rows</td><td>Handles <span class="hl-g">Billions</span> of rows</td></tr>
            <tr><td>Manual copy-paste edits</td><td>Automated repeatable queries</td></tr>
            <tr><td>Hard for 20 users together</td><td>Multi-user + role security</td></tr>
            <tr><td>Prone to accidental overwrite</td><td>ACID transaction rollback</td></tr>
          </tbody>
        </table>
      </div>
      <div class="col">
        <div class="sec-h bg-amber">3. Primary Key vs Foreign Key</div>
        <div class="card card-green">
          <div class="num-row"><span class="num-c c1">PK</span><div><b>Primary Key:</b> Uniquely identifies every row in a table (No NULL, No Duplicates). Ex: <code>student_id</code></div></div>
          <div class="num-row"><span class="num-c c2">FK</span><div><b>Foreign Key:</b> Links one table to another table's Primary Key! Ex: <code>orders.cust_id → customers.id</code></div></div>
          <div class="num-row"><span class="num-c c3">UK</span><div><b>Unique Key:</b> Allows 1 NULL, prevents duplicate emails/phones.</div></div>
        </div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-cyan">4. Real-World SQL Applications</div>
      <div class="grid-5">
        <div class="card" style="text-align:center;"><b>🏦 Banks &amp; UPI</b><br><span style="font-size:11.5px;">Account Balances &amp; Ledgers</span></div>
        <div class="card" style="text-align:center;"><b>🛒 E-Commerce</b><br><span style="font-size:11.5px;">Orders, Cart &amp; Inventory</span></div>
        <div class="card" style="text-align:center;"><b>🏥 Hospitals</b><br><span style="font-size:11.5px;">Patient &amp; Lab Records</span></div>
        <div class="card" style="text-align:center;"><b>🎬 OTT Apps</b><br><span style="font-size:11.5px;">Watch History &amp; Users</span></div>
        <div class="card" style="text-align:center;"><b>📊 Analytics</b><br><span style="font-size:11.5px;">Power BI Data Source</span></div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-green">5. Key SQL Terms You Should Know</div>
      <div class="card">
        <div class="grid-2">
          <div>
            <p>● <span class="hl-y">Table / Relation</span> → Grid of Rows (Records) &amp; Columns (Fields).</p>
            <p>● <span class="hl-b">Schema</span> → Blueprint/structure of tables &amp; data types.</p>
            <p>● <span class="hl-g">Query</span> → Question or command sent to the database.</p>
          </div>
          <div>
            <p>● <span class="hl-p">NULL</span> → Missing / unknown value (NOT equal to 0 or "").</p>
            <p>● <span class="hl-y">ACID</span> → Atomicity, Consistency, Isolation, Durability.</p>
            <p>● <span class="hl-b">Normalization</span> → Splitting big tables to remove duplicate data.</p>
          </div>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(1, "SQL DATABASE", "Complete Beginner Notes · Part 1 (SQL)", p1))

    # ── PAGE 2: SQL COMMANDS (DDL, DML, DQL) & DATA TYPES ──
    p2 = """
    <div>
      <div class="sec-h bg-blue">1. The 5 Pillars of SQL Commands</div>
      <div class="grid-5">
        <div class="card card-blue" style="text-align:center;"><b>DDL (Structure)</b><br><code>CREATE</code><br><code>ALTER</code><br><code>DROP</code><br><code>TRUNCATE</code></div>
        <div class="card card-green" style="text-align:center;"><b>DML (Data)</b><br><code>INSERT</code><br><code>UPDATE</code><br><code>DELETE</code></div>
        <div class="card card-amber" style="text-align:center;"><b>DQL (Read)</b><br><code>SELECT</code><br><code>FROM</code><br><code>WHERE</code></div>
        <div class="card card-pink" style="text-align:center;"><b>DCL (Access)</b><br><code>GRANT</code><br><code>REVOKE</code></div>
        <div class="card card-purple" style="text-align:center;"><b>TCL (Save)</b><br><code>COMMIT</code><br><code>ROLLBACK</code><br><code>SAVEPOINT</code></div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-amber">2. Essential SQL Data Types</div>
        <table class="nb-tbl">
          <thead><tr><th>Data Type</th><th>Stores What?</th><th>Example</th></tr></thead>
          <tbody>
            <tr><td><code>INT</code></td><td>Whole numbers</td><td><code>101, 2500</code></td></tr>
            <tr><td><code>DECIMAL(10,2)</code></td><td>Exact money/prices</td><td><code>499.50</code></td></tr>
            <tr><td><code>VARCHAR(50)</code></td><td>Variable text</td><td><code>'Rahul Patel'</code></td></tr>
            <tr><td><code>DATE</code></td><td>Calendar date</td><td><code>'2027-01-15'</code></td></tr>
            <tr><td><code>BOOLEAN</code></td><td>True / False flag</td><td><code>TRUE / FALSE</code></td></tr>
          </tbody>
        </table>
      </div>
      <div class="col">
        <div class="sec-h bg-green">3. Create &amp; Insert Syntax</div>
        <div class="code-term"><span class="kw">CREATE TABLE</span> students (
  id <span class="fn">INT PRIMARY KEY</span>,
  name <span class="fn">VARCHAR</span>(50) <span class="kw">NOT NULL</span>,
  city <span class="fn">VARCHAR</span>(30) <span class="kw">DEFAULT</span> <span class="str">'Palanpur'</span>,
  fee <span class="fn">DECIMAL</span>(8,2)
);

<span class="kw">INSERT INTO</span> students (id, name, fee)
<span class="kw">VALUES</span> (1, <span class="str">'Aarav'</span>, 22.00);</div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-purple">4. Update &amp; Delete Safely</div>
        <div class="code-term"><span class="cmt">-- Always use WHERE!</span>
<span class="kw">UPDATE</span> students <span class="kw">SET</span> fee = 49.00 <span class="kw">WHERE</span> id = 1;
<span class="kw">DELETE FROM</span> students <span class="kw">WHERE</span> id = 1;</div>
      </div>
      <div class="col">
        <div class="sec-h bg-pink">5. DELETE vs TRUNCATE vs DROP</div>
        <div class="card">
          <p>● <code>DELETE</code> → Removes selected rows (can Rollback).</p>
          <p>● <code>TRUNCATE</code> → Wipes ALL rows fast, keeps table structure.</p>
          <p>● <code>DROP</code> → Deletes entire table + structure permanently!</p>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="card card-green">
          <div class="sec-h bg-green">Do's (✔)</div>
          <ul class="ticks">
            <li>Always write <code>WHERE</code> before <code>UPDATE</code> / <code>DELETE</code>.</li>
            <li>Use <code>DECIMAL</code> for money, never <code>FLOAT</code>.</li>
          </ul>
        </div>
      </div>
      <div class="col">
        <div class="card card-pink">
          <div class="sec-h bg-pink">Don'ts (✘)</div>
          <ul class="cross">
            <li>Never run <code>SELECT *</code> on huge production tables.</li>
            <li>Never store passwords in plain text; hash them!</li>
          </ul>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(2, "SQL COMMANDS", "DDL, DML, DQL & Safe Table Design", p2))

    # ── PAGE 3: QUERY EXECUTION ORDER, FILTERING & AGGREGATIONS ──
    p3 = """
    <div>
      <div class="sec-h bg-blue">1. SQL Query Execution Order (Interview Favorite!)</div>
      <div class="flow-box">
        <div class="f-step"><b>1. FROM</b><br><span style="font-size:11px;">Pick Table</span></div><div class="f-arr">→</div>
        <div class="f-step" style="background:#eff6ff;border-color:#2563eb;"><b>2. WHERE</b><br><span style="font-size:11px;">Filter Rows</span></div><div class="f-arr">→</div>
        <div class="f-step"><b>3. GROUP BY</b><br><span style="font-size:11px;">Make Buckets</span></div><div class="f-arr">→</div>
        <div class="f-step" style="background:#fef3c7;border-color:#d97706;"><b>4. HAVING</b><br><span style="font-size:11px;">Filter Groups</span></div><div class="f-arr">→</div>
        <div class="f-step"><b>5. SELECT</b><br><span style="font-size:11px;">Pick Columns</span></div><div class="f-arr">→</div>
        <div class="f-step" style="background:#dcfce7;border-color:#16a34a;"><b>6. ORDER/LIMIT</b><br><span style="font-size:11px;">Sort &amp; Top N</span></div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-amber">2. Filtering Operators</div>
        <table class="nb-tbl">
          <thead><tr><th>Operator</th><th>Example</th><th>Meaning</th></tr></thead>
          <tbody>
            <tr><td><code>IN</code></td><td><code>city IN ('Delhi','Surat')</code></td><td>Match any in list</td></tr>
            <tr><td><code>BETWEEN</code></td><td><code>fee BETWEEN 20 AND 100</code></td><td>Inclusive range</td></tr>
            <tr><td><code>LIKE</code></td><td><code>name LIKE 'R%'</code></td><td>Starts with R</td></tr>
            <tr><td><code>IS NULL</code></td><td><code>email IS NULL</code></td><td>Check empty field</td></tr>
            <tr><td><code>DISTINCT</code></td><td><code>SELECT DISTINCT city</code></td><td>Remove duplicates</td></tr>
          </tbody>
        </table>
      </div>
      <div class="col">
        <div class="sec-h bg-green">3. Aggregate Functions</div>
        <div class="card card-green">
          <p>● <code>COUNT(*)</code> → Total number of rows</p>
          <p>● <code>SUM(amount)</code> → Total sum of a column</p>
          <p>● <code>AVG(score)</code> → Average value</p>
          <p>● <code>MIN(price)</code> / <code>MAX(price)</code> → Lowest / Highest</p>
          <p style="margin-top:6px;"><span class="hl-y">Rule:</span> Every non-aggregated column in <code>SELECT</code> must be in <code>GROUP BY</code>!</p>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-purple">4. Real Aggregation Query Example</div>
        <div class="code-term"><span class="kw">SELECT</span> city, <span class="fn">COUNT</span>(*) <span class="kw">AS</span> total_orders, <span class="fn">SUM</span>(amount) <span class="kw">AS</span> revenue
<span class="kw">FROM</span> orders
<span class="kw">WHERE</span> status = <span class="str">'PAID'</span>         <span class="cmt">-- filters individual rows</span>
<span class="kw">GROUP BY</span> city
<span class="kw">HAVING</span> <span class="fn">SUM</span>(amount) &gt; 50000    <span class="cmt">-- filters grouped buckets</span>
<span class="kw">ORDER BY</span> revenue <span class="kw">DESC</span>
<span class="kw">LIMIT</span> 5;</div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-pink">5. WHERE vs HAVING</div>
        <div class="card card-pink">
          <p><b>WHERE:</b> Runs <span class="hl-p">BEFORE</span> <code>GROUP BY</code>. Cannot use <code>SUM()</code> or <code>COUNT()</code>.</p>
          <p style="margin-top:6px;"><b>HAVING:</b> Runs <span class="hl-g">AFTER</span> <code>GROUP BY</code>. Built specifically for aggregate filters!</p>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(3, "SELECT & GROUP BY", "Filtering, Sorting & Aggregations", p3))

    # ── PAGE 4: SQL JOINS & SUBQUERIES (VENN DIAGRAMS) ──
    p4 = """
    <div>
      <div class="sec-h bg-blue">1. Visual Guide to SQL Joins (Combining Multiple Tables)</div>
      <div class="grid-4">
        <div class="card" style="text-align:center;">
          <svg viewBox="0 0 120 70" width="100%" height="62">
            <circle cx="45" cy="35" r="24" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/>
            <circle cx="75" cy="35" r="24" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/>
            <path d="M60,16 A24,24 0 0,1 60,54 A24,24 0 0,1 60,16" fill="#2563eb" opacity="0.85"/>
          </svg>
          <b>INNER JOIN</b><br><span style="font-size:11.5px;">Only matching rows in both A &amp; B</span>
        </div>
        <div class="card" style="text-align:center;">
          <svg viewBox="0 0 120 70" width="100%" height="62">
            <circle cx="45" cy="35" r="24" fill="#16a34a" opacity="0.8" stroke="#0f172a" stroke-width="2"/>
            <circle cx="75" cy="35" r="24" fill="none" stroke="#0f172a" stroke-width="2"/>
          </svg>
          <b>LEFT JOIN</b><br><span style="font-size:11.5px;">All rows from A + matching from B</span>
        </div>
        <div class="card" style="text-align:center;">
          <svg viewBox="0 0 120 70" width="100%" height="62">
            <circle cx="45" cy="35" r="24" fill="none" stroke="#0f172a" stroke-width="2"/>
            <circle cx="75" cy="35" r="24" fill="#f59e0b" opacity="0.8" stroke="#0f172a" stroke-width="2"/>
          </svg>
          <b>RIGHT JOIN</b><br><span style="font-size:11.5px;">All rows from B + matching from A</span>
        </div>
        <div class="card" style="text-align:center;">
          <svg viewBox="0 0 120 70" width="100%" height="62">
            <circle cx="45" cy="35" r="24" fill="#8b5cf6" opacity="0.7" stroke="#0f172a" stroke-width="2"/>
            <circle cx="75" cy="35" r="24" fill="#8b5cf6" opacity="0.7" stroke="#0f172a" stroke-width="2"/>
          </svg>
          <b>FULL JOIN</b><br><span style="font-size:11.5px;">Everything from both A &amp; B</span>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-green">2. Join Query Syntax</div>
        <div class="code-term"><span class="kw">SELECT</span> c.name, o.order_id, o.amount
<span class="kw">FROM</span> customers c
<span class="kw">LEFT JOIN</span> orders o
  <span class="kw">ON</span> c.id = o.cust_id;</div>
      </div>
      <div class="col">
        <div class="sec-h bg-amber">3. UNION vs UNION ALL</div>
        <div class="card card-amber">
          <p>● <code>UNION</code> → Stacks results vertically &amp; <span class="hl-y">removes duplicates</span> (slower).</p>
          <p style="margin-top:4px;">● <code>UNION ALL</code> → Stacks results &amp; <span class="hl-g">keeps all rows</span> (much faster!).</p>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-purple">4. Clean CTEs (WITH Clause) — Better Than Nested Subqueries!</div>
        <div class="code-term"><span class="kw">WITH</span> top_buyers <span class="kw">AS</span> (
  <span class="kw">SELECT</span> cust_id, <span class="fn">SUM</span>(amount) <span class="kw">AS</span> total_spent
  <span class="kw">FROM</span> orders <span class="kw">GROUP BY</span> cust_id
)
<span class="kw">SELECT</span> c.name, t.total_spent
<span class="kw">FROM</span> customers c <span class="kw">JOIN</span> top_buyers t <span class="kw">ON</span> c.id = t.cust_id
<span class="kw">WHERE</span> t.total_spent &gt; 10000;</div>
      </div>
    </div>
    """
    pages.append(wrap_page(4, "SQL JOINS & CTEs", "Venn Diagrams, Joins, UNION & Subqueries", p4))

    # ── PAGE 5: WINDOW FUNCTIONS, INDEXES & SQL INTERVIEW Q&A ──
    p5 = """
    <div class="row">
      <div class="col">
        <div class="sec-h bg-blue">1. Window Functions (Rank Without Collapsing Rows!)</div>
        <div class="code-term"><span class="kw">SELECT</span> name, dept, salary,
  <span class="fn">ROW_NUMBER()</span> <span class="kw">OVER</span>(<span class="kw">PARTITION BY</span> dept <span class="kw">ORDER BY</span> salary <span class="kw">DESC</span>) <span class="kw">AS</span> rn,
  <span class="fn">DENSE_RANK()</span> <span class="kw">OVER</span>(<span class="kw">PARTITION BY</span> dept <span class="kw">ORDER BY</span> salary <span class="kw">DESC</span>) <span class="kw">AS</span> drk
<span class="kw">FROM</span> employees;</div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-amber">2. Ranking Comparison</div>
        <table class="nb-tbl">
          <thead><tr><th>Salary</th><th>ROW_NUM</th><th>RANK</th><th>DENSE_RANK</th></tr></thead>
          <tbody>
            <tr><td>90k</td><td>1</td><td>1</td><td>1</td></tr>
            <tr><td>80k</td><td>2</td><td>2</td><td>2</td></tr>
            <tr><td>80k</td><td>3</td><td>2</td><td>2</td></tr>
            <tr><td>70k</td><td>4</td><td><b>4</b> (gap!)</td><td><b>3</b> (no gap)</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-green">3. Indexes = Book Index for Speed</div>
        <div class="card card-green">
          <p>Without an index, SQL does a <span class="hl-p">Full Table Scan</span> (slow!). Adding an index creates a fast B-Tree lookup:</p>
          <p style="margin-top:4px;"><code>CREATE INDEX idx_cust_email ON customers(email);</code></p>
          <p style="margin-top:4px;"><span class="hl-y">Trade-off:</span> Indexes make <code>SELECT</code> 100x faster, but slightly slow down <code>INSERT/UPDATE</code>.</p>
        </div>
      </div>
      <div class="col">
        <div class="sec-h bg-purple">4. LAG() &amp; LEAD() for Growth</div>
        <div class="card card-purple">
          <p>● <code>LAG(sales) OVER (ORDER BY month)</code> → Previous month's sales (for MoM % growth!).</p>
          <p style="margin-top:5px;">● <code>LEAD(sales) OVER (ORDER BY month)</code> → Next month's sales.</p>
        </div>
      </div>
    </div>

    <div>
      <div class="sec-h bg-pink">5. Top 5 SQL Interview Questions</div>
      <div class="card">
        <p><b>1. 2nd Highest Salary?</b> Use <code>DENSE_RANK() OVER (ORDER BY salary DESC)</code> and filter <code>WHERE rnk = 2</code>.</p>
        <p><b>2. Find Duplicate Emails?</b> <code>SELECT email FROM users GROUP BY email HAVING COUNT(*) &gt; 1;</code></p>
        <p><b>3. Primary Key vs Unique?</b> PK cannot be NULL; Unique allows 1 NULL.</p>
        <p><b>4. GROUP BY vs Window Function?</b> GROUP BY collapses rows; Window keeps every row intact.</p>
        <p><b>5. What is a View?</b> A saved virtual table based on a <code>SELECT</code> query (reusable &amp; secure).</p>
      </div>
    </div>
    """
    pages.append(wrap_page(5, "ADVANCED SQL", "Window Functions, Indexes & Interview Prep", p5))

    # ── PAGE 6: WHAT IS POWER BI & END-TO-END WORKFLOW ──
    p6 = """
    <div>
      <div class="sec-h bg-amber">1. What is Power BI?</div>
      <div class="card">
        <p><span class="hl-y">Microsoft Power BI</span> is the world's #1 Business Intelligence tool that turns messy spreadsheets &amp; SQL databases into <span class="hl-g">interactive live dashboards</span> for CEOs &amp; managers.</p>
      </div>
    </div>

    <div>
      <div class="sec-h bg-blue">2. End-to-End Power BI Workflow (Must Know!)</div>
      <div class="flow-box">
        <div class="f-step"><b>1. Connect</b><br><span style="font-size:11px;">SQL, Excel, Web</span></div><div class="f-arr">→</div>
        <div class="f-step" style="background:#eff6ff;border-color:#2563eb;"><b>2. Power Query</b><br><span style="font-size:11px;">Clean Data (ETL)</span></div><div class="f-arr">→</div>
        <div class="f-step"><b>3. Data Model</b><br><span style="font-size:11px;">Star Schema</span></div><div class="f-arr">→</div>
        <div class="f-step" style="background:#fef3c7;border-color:#d97706;"><b>4. DAX</b><br><span style="font-size:11px;">KPI Formulas</span></div><div class="f-arr">→</div>
        <div class="f-step" style="background:#dcfce7;border-color:#16a34a;"><b>5. Report</b><br><span style="font-size:11px;">Charts &amp; Publish</span></div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-green">3. Power BI Ecosystem (3 Parts)</div>
        <div class="grid-3">
          <div class="card card-blue"><b>Power BI Desktop</b><br><span style="font-size:11.5px;">Free Windows app where you build models &amp; reports (.pbix).</span></div>
          <div class="card card-amber"><b>Power BI Service</b><br><span style="font-size:11.5px;">Cloud (app.powerbi.com) to share &amp; auto-refresh reports.</span></div>
          <div class="card card-green"><b>Power BI Mobile</b><br><span style="font-size:11.5px;">iOS/Android app for live executive KPIs on the go.</span></div>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-pink">4. Import Mode vs DirectQuery</div>
        <table class="nb-tbl">
          <thead><tr><th>Feature</th><th>Import Mode (Default)</th><th>DirectQuery</th></tr></thead>
          <tbody>
            <tr><td>Speed</td><td><span class="hl-g">Blazing Fast</span> (in-memory)</td><td>Depends on SQL speed</td></tr>
            <tr><td>Data Freshness</td><td>Scheduled refresh (8x/day)</td><td>Real-time live SQL</td></tr>
            <tr><td>DAX Support</td><td>Full 100% DAX</td><td>Limited DAX functions</td></tr>
          </tbody>
        </table>
      </div>
      <div class="col-4">
        <div class="sec-h bg-purple">5. SQL + Power BI = Superpower</div>
        <div class="card card-purple">
          <ul class="ticks">
            <li>Use SQL to filter &amp; join heavy data on server.</li>
            <li>Use Power BI for Star Schema, DAX &amp; executive visuals!</li>
          </ul>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(6, "POWER BI BASICS", "BI Ecosystem, Workflow & Import vs DirectQuery", p6, is_powerbi=True))

    # ── PAGE 7: POWER QUERY (ETL) & DATA CLEANING ──
    p7 = """
    <div>
      <div class="sec-h bg-blue">1. Power Query = Your Data Cleaning Engine (ETL)</div>
      <div class="card">
        <p><span class="hl-b">ETL = Extract → Transform → Load</span>. Every cleaning click you do in Power Query records a step in <b>M Language</b> automatically — so next month when new data arrives, you just click <span class="hl-g">Refresh</span>!</p>
      </div>
    </div>

    <div>
      <div class="sec-h bg-amber">2. Top 8 Power Query Cleaning Moves</div>
      <div class="grid-2">
        <div class="card card-blue">
          <p><b>1. Promote Headers:</b> First row as column names.</p>
          <p><b>2. Fix Data Types:</b> Date, Whole Number, Currency.</p>
          <p><b>3. Remove Duplicates &amp; Blank Rows:</b> Clean noise fast.</p>
          <p><b>4. Trim &amp; Clean:</b> Remove hidden spaces &amp; line breaks.</p>
        </div>
        <div class="card card-green">
          <p><b>5. Split Column:</b> Split <code>"Rahul Patel"</code> by space.</p>
          <p><b>6. Replace Values:</b> Fix typos or <code>NULL → 0</code>.</p>
          <p><b>7. Unpivot Columns:</b> Turn Jan/Feb/Mar columns into 2 clean rows (Month, Value)!</p>
          <p><b>8. Conditional Column:</b> No-code <code>IF / ELSE</code> tagging.</p>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-pink">3. Append vs Merge Queries (Like SQL!)</div>
        <table class="nb-tbl">
          <thead><tr><th>Operation</th><th>What It Does</th><th>SQL Equivalent</th></tr></thead>
          <tbody>
            <tr><td><b>Append Queries</b></td><td>Stacks tables vertically (Jan + Feb + Mar)</td><td><code>UNION ALL</code></td></tr>
            <tr><td><b>Merge Queries</b></td><td>Joins two tables horizontally by key ID</td><td><code>LEFT / INNER JOIN</code></td></tr>
          </tbody>
        </table>
      </div>
      <div class="col-4">
        <div class="sec-h bg-purple">4. Pro Tip: Query Folding</div>
        <div class="card card-amber">
          <p><span class="hl-y">Query Folding</span> pushes your Power Query filters directly back to the SQL Server so Power BI loads 10x faster!</p>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(7, "POWER QUERY (ETL)", "Data Cleaning, Unpivot, Append & Merge", p7, is_powerbi=True))

    # ── PAGE 8: DATA MODELING & STAR SCHEMA ──
    p8 = """
    <div class="row">
      <div class="col">
        <div class="sec-h bg-blue">1. Star Schema (The Golden Rule of Power BI Modeling)</div>
        <div class="card" style="text-align:center;">
          <svg viewBox="0 0 540 165" width="100%" height="150">
            <!-- Lines -->
            <line x1="125" y1="38" x2="210" y2="72" stroke="#2563eb" stroke-width="2.5"/>
            <line x1="125" y1="128" x2="210" y2="95" stroke="#2563eb" stroke-width="2.5"/>
            <line x1="415" y1="38" x2="330" y2="72" stroke="#2563eb" stroke-width="2.5"/>
            <line x1="415" y1="128" x2="330" y2="95" stroke="#2563eb" stroke-width="2.5"/>
            <!-- Dim Left Top -->
            <rect x="18" y="14" width="115" height="44" rx="8" fill="#dbeafe" stroke="#1e3a8a" stroke-width="2"/>
            <text x="75" y="33" text-anchor="middle" font-size="12" font-weight="bold" fill="#0f172a">Dim_Customer</text>
            <text x="75" y="48" text-anchor="middle" font-size="10" fill="#1e3a8a">1 (Filter)</text>
            <!-- Dim Left Bottom -->
            <rect x="18" y="108" width="115" height="44" rx="8" fill="#dbeafe" stroke="#1e3a8a" stroke-width="2"/>
            <text x="75" y="127" text-anchor="middle" font-size="12" font-weight="bold" fill="#0f172a">Dim_Product</text>
            <text x="75" y="142" text-anchor="middle" font-size="10" fill="#1e3a8a">1 (Filter)</text>
            <!-- Fact Center -->
            <rect x="200" y="52" width="140" height="62" rx="10" fill="#fde047" stroke="#0f172a" stroke-width="2.5"/>
            <text x="270" y="75" text-anchor="middle" font-size="14" font-weight="bold" fill="#0f172a">Fact_Sales</text>
            <text x="270" y="92" text-anchor="middle" font-size="10.5" fill="#0f172a">* (Many Rows)</text>
            <text x="270" y="106" text-anchor="middle" font-size="10" fill="#334155">Qty, Revenue, Profit</text>
            <!-- Dim Right Top -->
            <rect x="407" y="14" width="115" height="44" rx="8" fill="#dcfce7" stroke="#14532d" stroke-width="2"/>
            <text x="464" y="33" text-anchor="middle" font-size="12" font-weight="bold" fill="#0f172a">Dim_Date</text>
            <text x="464" y="48" text-anchor="middle" font-size="10" fill="#14532d">1 (Calendar)</text>
            <!-- Dim Right Bottom -->
            <rect x="407" y="108" width="115" height="44" rx="8" fill="#dcfce7" stroke="#14532d" stroke-width="2"/>
            <text x="464" y="127" text-anchor="middle" font-size="12" font-weight="bold" fill="#0f172a">Dim_Store</text>
            <text x="464" y="142" text-anchor="middle" font-size="10" fill="#14532d">1 (City/Region)</text>
          </svg>
        </div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-amber">2. Fact Table vs Dimension Table</div>
        <table class="nb-tbl">
          <thead><tr><th>Fact Table (Center)</th><th>Dimension Table (Edges)</th></tr></thead>
          <tbody>
            <tr><td>Stores <span class="hl-y">Numbers &amp; Events</span> (Sales, Qty)</td><td>Stores <span class="hl-g">Descriptive Info</span> (Name, City)</td></tr>
            <tr><td>Tall &amp; Narrow (Millions of rows)</td><td>Short &amp; Wide (Fewer rows)</td></tr>
            <tr><td>Contains Foreign Keys (<code>*</code> side)</td><td>Contains Primary Keys (<code>1</code> side)</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-green">3. Relationship Cardinality</div>
        <div class="card card-green">
          <p>● <b>One-to-Many (1 : *):</b> Best practice! Dim filters Fact.</p>
          <p>● <b>Single Filter Direction:</b> Keeps DAX fast &amp; bug-free.</p>
          <p>● <b>Avoid Many-to-Many (* : *):</b> Use a bridge table instead.</p>
        </div>
      </div>
      <div class="col">
        <div class="sec-h bg-pink">4. Always Build a Date Table!</div>
        <div class="card card-pink">
          <p>Never rely on Power BI's Auto Date/Time! Create a dedicated <code>Dim_Date</code> table with <code>CALENDARAUTO()</code> and mark it as Date Table for YTD &amp; YoY.</p>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(8, "DATA MODELING", "Star Schema, Fact vs Dimension & Cardinality", p8, is_powerbi=True))

    # ── PAGE 9: DAX FORMULAS & TIME INTELLIGENCE ──
    p9 = """
    <div class="row">
      <div class="col">
        <div class="sec-h bg-pink">1. Calculated Column vs Measure (Most Asked!)</div>
        <table class="nb-tbl">
          <thead><tr><th>Calculated Column</th><th>Measure (Best Practice ✔)</th></tr></thead>
          <tbody>
            <tr><td>Evaluated <span class="hl-p">Row-by-Row</span> during refresh</td><td>Evaluated <span class="hl-g">Dynamically</span> on filter/slicer</td></tr>
            <tr><td>Consumes RAM / File Size</td><td>Uses ZERO extra storage!</td></tr>
            <tr><td>Use for slicers &amp; categories</td><td>Use for KPIs (Total Sales, Margin %)</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-blue">2. Must-Know DAX Measures</div>
        <div class="code-term"><span class="cmt">// 1. Basic Aggregation</span>
Total Sales = <span class="fn">SUM</span>(Fact_Sales[Revenue])

<span class="cmt">// 2. Row-by-Row Iterator (Price x Qty)</span>
Total Revenue = <span class="fn">SUMX</span>(Fact_Sales, Fact_Sales[Qty] * Fact_Sales[Price])

<span class="cmt">// 3. The King of DAX: CALCULATE (Modifies Filter Context!)</span>
Online Sales = <span class="fn">CALCULATE</span>([Total Sales], Dim_Store[Channel] = <span class="str">"Online"</span>)

<span class="cmt">// 4. Safe Division (Avoids Divide-by-Zero Errors!)</span>
Profit Margin % = <span class="fn">DIVIDE</span>([Total Profit], [Total Sales], 0)</div>
      </div>
    </div>

    <div class="row">
      <div class="col">
        <div class="sec-h bg-amber">3. Time Intelligence DAX (Requires Dim_Date)</div>
        <div class="code-term">YTD Sales = <span class="fn">TOTALYTD</span>([Total Sales], Dim_Date[Date])
Last Year Sales = <span class="fn">CALCULATE</span>([Total Sales], <span class="fn">SAMEPERIODLASTYEAR</span>(Dim_Date[Date]))
YoY Growth % = <span class="fn">DIVIDE</span>([Total Sales] - [Last Year Sales], [Last Year Sales], 0)</div>
      </div>
      <div class="col-4">
        <div class="sec-h bg-green">4. Filter Modifiers</div>
        <div class="card card-green">
          <p>● <code>ALL(Table)</code> → Ignores all slicers (great for % of Total!).</p>
          <p>● <code>RELATED()</code> → Pulls a column from 1-side Dim table.</p>
        </div>
      </div>
    </div>
    """
    pages.append(wrap_page(9, "DAX FORMULAS", "Measures, CALCULATE() & Time Intelligence", p9, is_powerbi=True))

    # ── PAGE 10: DASHBOARD DESIGN, ROADMAP, SALARY & AUTHOR DESK ──
    p10 = """
    <div class="row">
      <div class="col">
        <div class="sec-h bg-blue">1. Which Chart Should You Pick?</div>
        <table class="nb-tbl">
          <thead><tr><th>Goal</th><th>Best Visual</th></tr></thead>
          <tbody>
            <tr><td>Show 1 Big Number</td><td><b>KPI Card</b> (Revenue, Profit)</td></tr>
            <tr><td>Trend Over Time</td><td><b>Line / Area Chart</b></td></tr>
            <tr><td>Compare Categories</td><td><b>Horizontal Bar Chart</b></td></tr>
            <tr><td>Part-to-Whole (≤4 items)</td><td><b>Donut Chart</b> (never 10 slices!)</td></tr>
          </tbody>
        </table>
      </div>
      <div class="col">
        <div class="sec-h bg-green">2. Data Analyst Salary (India)</div>
        <div class="card card-green" style="text-align:center;">
          <div class="grid-4" style="margin-top:4px;">
            <div style="background:#dbeafe;padding:5px;border-radius:6px;"><b>Fresher</b><br>₹4–6 LPA</div>
            <div style="background:#bbf7d0;padding:5px;border-radius:6px;"><b>Mid (2-4y)</b><br>₹7–12 LPA</div>
            <div style="background:#fef08a;padding:5px;border-radius:6px;"><b>Senior</b><br>₹13–18 LPA</div>
            <div style="background:#fbcfe8;padding:5px;border-radius:6px;"><b>BI Lead</b><br>₹20+ LPA</div>
          </div>
          <p style="margin-top:6px;"><span class="hl-y">Roadmap:</span> Excel → SQL Joins/Window → Power Query → Star Schema → DAX → 3 Portfolio Dashboards!</p>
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
          <p style="font-size:12px;">CEH (EC-Council) · CSCU · CompTIA Network+ &amp; CCNA Track · Director, IANT Computer Education, Palanpur · <b>10+ Years Experience · 3,000+ Students Trained</b></p>
          <p style="margin-top:4px;background:#fff;padding:4px 8px;border-left:3px solid #2563eb;border-radius:4px;font-size:12.5px;"><i>"Technology Made Practical — Learn SQL &amp; Power BI with real business projects. Built in India so every student gets ₹2,200-grade clarity for ₹22."</i></p>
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
    """
    pages.append(wrap_page(10, "DASHBOARDS & CAREER", "Chart Rules, Salary Roadmap & RTechLab Desk", p10, is_powerbi=True))

    return "\n".join(pages)


def main() -> None:
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>RTechLab — SQL Database & Power BI Handwritten Notes (10 Pages)</title>
<style>{CSS}</style>
</head>
<body>
{build_pages()}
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
