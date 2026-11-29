#!/usr/bin/env python3
"""
22-Page Dual-Style Data for Python Programming & Automation (English, Hindi, Gujarati).
"""


def _cta(lang: str) -> dict:
    if lang == "hi":
        return {
            "type": "free_cta",
            "badge": "5-पेज फ्री प्रिव्यू पूरा हुआ",
            "headline": "पेज 1–5 पसंद आए? सिर्फ ₹22 में सभी 22 पेजेस अनलॉक करें!",
            "sub": "पेज 6–22 तुरंत पाएं: Lists/Dicts, Functions, OOPs, File/JSON, Pandas, FastAPI, Automation Scripts, Decorators व टॉप 10 Python इंटरव्यू Q&A।",
            "btn_text": "पूरे 22 पेजेस अनलॉक करें — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=python&plan=cheatsheet&lang=hi",
        }
    if lang == "gu":
        return {
            "type": "free_cta",
            "badge": "5-પેજ ફ્રી પ્રિવ્યુ પૂર્ણ",
            "headline": "પેજ 1–5 ગમ્યા? માત્ર ₹22 માં બધા 22 પેજ અનલોક કરો!",
            "sub": "પેજ 6–22 તરત મેળવો: Lists/Dicts, Functions, OOPs, File/JSON, Pandas, FastAPI, Automation Scripts, Decorators અને ટોપ 10 Python ઇન્ટરવ્યુ Q&A.",
            "btn_text": "બધા 22 પેજ અનલોક કરો — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=python&plan=cheatsheet&lang=gu",
        }
    return {
        "type": "free_cta",
        "badge": "5-PAGE FREE PREVIEW COMPLETE",
        "headline": "Enjoyed Pages 1–5? Unlock All 22 Pages for Just ₹22!",
        "sub": "Get Pages 6–22 instantly: Lists & Dicts, Functions, OOPs, File & JSON I/O, Pandas, FastAPI, Automation Scripts, Decorators & Top 10 Python Interview Q&A.",
        "btn_text": "Unlock Full 22 Pages — ₹22 →",
        "url": "https://rtechlab.vercel.app/notes?book=python&plan=cheatsheet",
    }


def _pages_en() -> list:
    return [
        {"page": 1, "type": "cover", "title": "Python Programming & Automation"},
        {
            "page": 2,
            "kicker": "Page 02 · Complete Syllabus",
            "title": "Full 22-Page Index & Python Career Map",
            "subtitle": "22 Pages · ₹1 Per Page · Core Python 3, Automation, Data & Backend Interviews",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Part 1: Core Syntax & Data Structures (Pages 1–11)",
                    "left_headers": ["Page", "Topic Covered"],
                    "left_rows": [
                        ["01", "<b>Official Cover</b> — Python 3 Desk Edition"],
                        ["02", "<b>Full 22-Page Index</b> & Developer Career Map"],
                        ["03", "<b>Python Setup, venv & pip</b> Best Practices"],
                        ["04", "<b>Data Types, Variables & f-Strings</b>"],
                        ["05", "<b>Conditionals, Loops & List Comprehensions</b> (Free)"],
                        ["06", "<b>Lists, Tuples & Sets</b> Operations Cheat Sheet"],
                        ["07", "<b>Dictionaries Mastery:</b> .get(), .items(), Merge"],
                        ["08", "<b>Functions, *args, **kwargs</b> & Lambda"],
                        ["09", "<b>Error Handling:</b> try/except/finally & Custom Errors"],
                        ["10", "<b>Modules, Packages & Standard Library</b> (os, pathlib)"],
                        ["11", "<b>File I/O, CSV & JSON</b> Parsing Mastery"],
                    ],
                    "right_title": "Part 2: OOP, APIs, Data & Automation (Pages 12–22)",
                    "right_headers": ["Page", "Topic Covered"],
                    "right_rows": [
                        ["12", "<b>OOPs in Python:</b> Class, __init__, Inheritance"],
                        ["13", "<b>Decorators, Generators</b> & Context Managers"],
                        ["14", "<b>Regex (re) & Datetime</b> Parsing Playbook"],
                        ["15", "<b>HTTP APIs with requests</b> & Web Scraping"],
                        ["16", "<b>Pandas DataFrames:</b> Filter, GroupBy & Excel"],
                        ["17", "<b>FastAPI / Flask</b> REST API in 15 Lines"],
                        ["18", "<b>Office & File Automation</b> (openpyxl, shutil)"],
                        ["19", "<b>Testing with pytest</b> & Clean Code (PEP 8)"],
                        ["20", "<b>Asyncio & Multithreading</b> (I/O vs CPU)"],
                        ["21", "<b>Top 12 Python Bugs</b> & Instant Fixes"],
                        ["22", "<b>Top 10 Python Interview Q&A</b> + Author & QR Desk"],
                    ],
                },
                {
                    "type": "flow",
                    "title": "4-Stage Python Mastery Path",
                    "steps": [
                        ("1. Core Python", "Types, Loops & Dicts"),
                        ("2. Clean Code", "Funcs, OOP & Errors"),
                        ("3. Real Data", "JSON, Pandas & APIs"),
                        ("4. Ship & Auto", "FastAPI, pytest & Scripts"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Career Roles Unlocked After Mastering These 22 Pages",
                    "headers": ["Job Role", "Daily Python Skills Used", "Avg. Starting CTC (India)"],
                    "rows": [
                        ["<b>Python Backend Developer</b>", "FastAPI/Django, OOP, SQL, pytest, REST APIs", "₹4.5 – ₹9.0 LPA"],
                        ["<b>Data Analyst / Engineer</b>", "Pandas, CSV/JSON ETL, openpyxl, SQL", "₹4.0 – ₹8.5 LPA"],
                        ["<b>QA / DevOps Automation</b>", "pytest, requests, os/pathlib, Selenium/Playwright", "₹4.5 – ₹8.0 LPA"],
                    ],
                },
            ],
        },
        {
            "page": 3,
            "kicker": "Page 03 · Environment",
            "title": "Python Setup, Virtual Environments (venv) & pip",
            "subtitle": "Isolate project dependencies cleanly so packages never clash across projects.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Essential venv & pip Workflow Commands",
                    "headers": ["Task", "Command (Windows / Linux)"],
                    "rows": [
                        ["Check version", "<code>python --version</code> or <code>python3 --version</code>"],
                        ["Create venv", "<code>python -m venv .venv</code>"],
                        ["Activate (Win / Mac)", "<code>.venv\\Scripts\\activate</code> · <code>source .venv/bin/activate</code>"],
                        ["Install package", "<code>pip install requests pandas fastapi</code>"],
                        ["Freeze deps", "<code>pip freeze &gt; requirements.txt</code>"],
                        ["Install from file", "<code>pip install -r requirements.txt</code>"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Never Install Project Packages Globally!",
                    "text": "Always activate <code>.venv</code> first and add <code>.venv/</code> to your <code>.gitignore</code>!",
                },
            ],
        },
        {
            "page": 4,
            "kicker": "Page 04 · Core Types",
            "title": "Data Types, Type Casting & f-String Formatting",
            "subtitle": "Master int, float, str, bool, None, and clean f-strings.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Built-In Data Types & String Methods",
                    "headers": ["Type / Method", "Example", "Result"],
                    "rows": [
                        ["<code>int / float / bool</code>", "<code>int('42')</code> · <code>bool('')</code>", "<code>42</code> · <code>False</code> (empty = falsy)"],
                        ["<code>f-string</code>", "<code>f\"{name}: ₹{amt:,.2f}\"</code>", "<code>Rahul: ₹1,250.00</code>"],
                        ["<code>.strip().lower()</code>", "<code>\"  Admin \".strip().lower()</code>", "<code>'admin'</code>"],
                        ["<code>.split() / .join()</code>", "<code>\", \".join(['a', 'b'])</code>", "<code>'a, b'</code>"],
                        ["<code>Slicing [start:stop]</code>", "<code>\"RTechLab\"[1:5]</code>", "<code>'Tech'</code>"],
                    ],
                },
            ],
        },
        {
            "page": 5,
            "kicker": "Page 05 · Control Flow (Free Finale)",
            "title": "Conditionals, Loops & List Comprehensions",
            "subtitle": "Write Pythonic loops using enumerate(), zip(), and 1-line comprehensions.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Modern Python Loop Patterns",
                    "headers": ["Pattern", "Code Example", "Why Use It"],
                    "rows": [
                        ["<b>enumerate()</b>", "<code>for i, v in enumerate(items, 1):</code>", "Index + value without <code>range(len())</code>"],
                        ["<b>zip()</b>", "<code>for k, v in zip(keys, vals):</code>", "Loop over 2 lists in parallel"],
                        ["<b>List Comp</b>", "<code>[x*x for x in nums if x &gt; 0]</code>", "2x faster &amp; cleaner than append loop"],
                        ["<b>Ternary</b>", "<code>tag = 'Pass' if m &gt;= 40 else 'Fail'</code>", "Clean 1-line if/else"],
                    ],
                },
                {"type": "free_cta"},
            ],
        },
        {
            "page": 6,
            "kicker": "Page 06 · Collections",
            "title": "Lists, Tuples & Sets Cheat Sheet",
            "subtitle": "Pick the right data structure for speed (O(1) set lookup vs O(n) list scan).",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "List vs Tuple vs Set Comparison",
                    "headers": ["Structure", "Mutable?", "Ordered?", "Key Methods & Use"],
                    "rows": [
                        ["<b>List</b> <code>[1, 2]</code>", "✅ Yes", "✅ Yes", "<code>.append()</code>, <code>.pop()</code>, <code>.sort()</code>"],
                        ["<b>Tuple</b> <code>(1, 2)</code>", "❌ No", "✅ Yes", "Fixed coords, dict keys, fast &amp; safe"],
                        ["<b>Set</b> <code>{1, 2}</code>", "✅ Yes", "❌ No", "Unique items! <code>a &amp; b</code> (inter), <code>a - b</code> (diff)"],
                    ],
                },
            ],
        },
        {
            "page": 7,
            "kicker": "Page 07 · Dictionaries",
            "title": "Dictionaries Mastery: .get(), .items() & Dict Comps",
            "subtitle": "Lookup any key in O(1) time without KeyError crashes.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Essential Dictionary Operations",
                    "headers": ["Operation", "Code", "Behavior"],
                    "rows": [
                        ["Safe lookup", "<code>user.get('role', 'guest')</code>", "Returns 'guest' instead of KeyError"],
                        ["Loop K+V", "<code>for k, v in d.items():</code>", "Iterates keys &amp; values together"],
                        ["Merge (3.9+)", "<code>merged = d1 | d2</code>", "Combines two dicts cleanly"],
                        ["Dict Comp", "<code>{k: v*2 for k, v in prices.items()}</code>", "Transform values in 1 line"],
                    ],
                },
            ],
        },
        {
            "page": 8,
            "kicker": "Page 08 · Functions",
            "title": "Functions, Type Hints, *args, **kwargs & Lambda",
            "subtitle": "Write self-documenting, reusable functions with safe default arguments.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Clean Function Signature with Type Hints",
                    "lines": [
                        "def calc_gst(amount: float, rate: float = 0.18) -> float:",
                        "    \"\"\"Return GST-inclusive total.\"\"\"",
                        "    return round(amount * (1 + rate), 2)",
                        "",
                        "def log_event(event: str, *tags: str, **meta) -> None:",
                        "    print(event, tags, meta)",
                    ],
                },
                {
                    "type": "callout",
                    "tone": "amber",
                    "title": "Famous Python Trap: Never Use Mutable Default Args!",
                    "text": "NEVER write <code>def add(x, items=[]):</code> — the list is shared across calls! Always use <code>items: list | None = None</code>.",
                },
            ],
        },
        {
            "page": 9,
            "kicker": "Page 09 · Error Handling",
            "title": "Exception Handling: try / except / else / finally",
            "subtitle": "Catch specific errors cleanly and never swallow exceptions silently.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Production Error Handling Pattern",
                    "lines": [
                        "try:",
                        "    data = int(user_input)",
                        "except ValueError as e:",
                        "    print(f'Invalid number: {e}')",
                        "else:",
                        "    print('Runs ONLY if no exception occurred!')",
                        "finally:",
                        "    print('Always runs (cleanup / close connections)')",
                    ],
                },
            ],
        },
        {
            "page": 10,
            "kicker": "Page 10 · Standard Library",
            "title": "Modules, pathlib, os & Built-In Superpowers",
            "subtitle": "Use Python's batteries-included standard library instead of fragile shell hacks.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top Standard Library Modules",
                    "headers": ["Module", "Example", "Purpose"],
                    "rows": [
                        ["<code>pathlib</code>", "<code>Path('data').glob('*.csv')</code>", "Modern cross-platform file paths"],
                        ["<code>os</code>", "<code>os.getenv('API_KEY')</code>", "Read environment variables securely"],
                        ["<code>collections</code>", "<code>Counter(words).most_common(5)</code>", "Instant frequency counts"],
                        ["<code>itertools</code>", "<code>itertools.chain(a, b)</code>", "Memory-efficient iterators"],
                    ],
                },
            ],
        },
        {
            "page": 11,
            "kicker": "Page 11 · Files & JSON",
            "title": "File I/O, CSV & JSON Parsing Mastery",
            "subtitle": "Read and write UTF-8 files, CSVs, and nested JSON safely using 'with open()'.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Safe JSON & File Read/Write",
                    "lines": [
                        "import json",
                        "from pathlib import Path",
                        "",
                        "cfg = json.loads(Path('config.json').read_text(encoding='utf-8'))",
                        "Path('out.json').write_text(json.dumps(cfg, indent=2), encoding='utf-8')",
                    ],
                },
            ],
        },
        {
            "page": 12,
            "kicker": "Page 12 · OOPs",
            "title": "Object-Oriented Python: Classes, __init__ & Dataclasses",
            "subtitle": "Model clean business entities with @dataclass and inheritance.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Modern @dataclass vs Traditional Class",
                    "lines": [
                        "from dataclasses import dataclass",
                        "",
                        "@dataclass",
                        "class Invoice:",
                        "    number: str",
                        "    amount: float",
                        "    def with_gst(self) -> float:",
                        "        return round(self.amount * 1.18, 2)",
                    ],
                },
            ],
        },
        {
            "page": 13,
            "kicker": "Page 13 · Intermediate Python",
            "title": "Decorators, Generators (yield) & Context Managers",
            "subtitle": "Process 10 GB files with 10 MB RAM using generators and wrap functions with decorators.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "3 Senior Python Concepts",
                    "headers": ["Concept", "Syntax / Keyword", "Why It Matters"],
                    "rows": [
                        ["<b>Decorator</b>", "<code>@timer</code> / <code>functools.wraps</code>", "Add logging, auth, or timing without changing function body"],
                        ["<b>Generator</b>", "<code>yield row</code> / <code>(x for x in big)</code>", "Lazy evaluation — streams huge files with near-zero RAM"],
                        ["<b>Context Mgr</b>", "<code>with open(...) as f:</code>", "Guarantees files/DB sockets close even on crash"],
                    ],
                },
            ],
        },
        {
            "page": 14,
            "kicker": "Page 14 · Regex & Dates",
            "title": "Regex (re) & Datetime Parsing Playbook",
            "subtitle": "Extract emails, GSTINs, and phone numbers, and format dates reliably.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Common Regex & Datetime Snippets",
                    "headers": ["Task", "Code"],
                    "rows": [
                        ["Find all emails", "<code>re.findall(r'[\\w.-]+@[\\w.-]+\\.\\w+', text)</code>"],
                        ["Validate 10-digit phone", "<code>re.fullmatch(r'[6-9]\\d{9}', phone)</code>"],
                        ["Parse date string", "<code>datetime.strptime('27-11-2026', '%d-%m-%Y')</code>"],
                        ["Add 30 days", "<code>datetime.now() + timedelta(days=30)</code>"],
                    ],
                },
            ],
        },
        {
            "page": 15,
            "kicker": "Page 15 · Web & APIs",
            "title": "Calling REST APIs with requests & Parsing HTML",
            "subtitle": "Fetch JSON APIs with timeouts, headers, and status checks.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Production requests.get() Pattern",
                    "lines": [
                        "import requests",
                        "r = requests.get('https://api.github.com/users/octocat', timeout=10)",
                        "r.raise_for_status()  # Raises error on 4xx/5xx",
                        "data = r.json()",
                    ],
                },
            ],
        },
        {
            "page": 16,
            "kicker": "Page 16 · Data Analysis",
            "title": "Pandas DataFrames: Read, Filter, GroupBy & Export",
            "subtitle": "Analyze 1 million CSV/Excel rows in 5 lines of Python.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Pandas 5-Line MIS Pipeline",
                    "lines": [
                        "import pandas as pd",
                        "df = pd.read_excel('sales.xlsx')",
                        "top = df[df['Amount'] > 5000].groupby('State')['Amount'].sum()",
                        "top.sort_values(ascending=False).to_excel('summary.xlsx')",
                    ],
                },
            ],
        },
        {
            "page": 17,
            "kicker": "Page 17 · Backend APIs",
            "title": "Build a FastAPI REST API in 15 Lines",
            "subtitle": "Automatic Swagger docs, Pydantic validation, and async speed out of the box.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "FastAPI Minimal Production Server",
                    "lines": [
                        "from fastapi import FastAPI",
                        "app = FastAPI()",
                        "",
                        "@app.get('/health')",
                        "def health():",
                        "    return {'status': 'ok', 'service': 'rtechlab'}",
                        "# Run: uvicorn main:app --reload",
                    ],
                },
            ],
        },
        {
            "page": 18,
            "kicker": "Page 18 · Automation",
            "title": "Real-World File, PDF & Excel Automation",
            "subtitle": "Auto-organize Downloads, merge PDFs, and bulk-generate Excel reports.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top Python Automation Libraries",
                    "headers": ["Library", "What It Automates"],
                    "rows": [
                        ["<code>shutil</code> + <code>pathlib</code>", "Bulk rename, move &amp; zip folders automatically"],
                        ["<code>openpyxl</code>", "Style Excel sheets, formulas &amp; charts from Python"],
                        ["<code>pymupdf (fitz)</code>", "Extract text, merge, split &amp; watermark PDFs"],
                        ["<code>playwright</code>", "Headless browser automation &amp; testing"],
                    ],
                },
            ],
        },
        {
            "page": 19,
            "kicker": "Page 19 · Testing & Quality",
            "title": "Unit Testing with pytest & PEP 8 Clean Code",
            "subtitle": "Ship bug-free functions with automated pytest assertions.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Clean pytest Test File (test_tax.py)",
                    "lines": [
                        "import pytest",
                        "from billing import calc_gst",
                        "",
                        "def test_calc_gst_standard():",
                        "    assert calc_gst(1000, 0.18) == 1180.0",
                        "# Run: pytest -v",
                    ],
                },
            ],
        },
        {
            "page": 20,
            "kicker": "Page 20 · Concurrency",
            "title": "Asyncio vs Threading vs Multiprocessing",
            "subtitle": "Understand the GIL and pick the right concurrency model.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Which Concurrency Model Should You Pick?",
                    "headers": ["Workload", "Best Tool", "Why"],
                    "rows": [
                        ["<b>1,000 API / DB calls</b>", "<code>asyncio</code> / <code>aiohttp</code>", "Single-thread event loop, minimal memory"],
                        ["<b>Blocking I/O (requests)</b>", "<code>ThreadPoolExecutor</code>", "GIL released during network/disk wait"],
                        ["<b>Heavy CPU / Math</b>", "<code>ProcessPoolExecutor</code>", "Bypasses GIL across true multi-core CPUs"],
                    ],
                },
            ],
        },
        {
            "page": 21,
            "kicker": "Page 21 · Troubleshooting",
            "title": "Top 12 Python Bugs & Instant Fixes",
            "subtitle": "Eliminate IndentationError, mutable default args, circular imports & encoding crashes.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Common Python Mistakes & Exact Fixes",
                    "headers": ["#", "Bug / Mistake", "Instant Fix"],
                    "rows": [
                        ["01", "Mutable default arg <code>def f(a=[])</code>", "Use <code>a=None</code> and <code>a = a or []</code> inside"],
                        ["02", "Modifying a list while looping over it", "Loop over a copy <code>for x in items[:]:</code> or list comp"],
                        ["03", "<code>UnicodeDecodeError</code> on Windows", "Always pass <code>encoding='utf-8'</code> to <code>open()</code>"],
                        ["04", "<code>==</code> instead of <code>is None</code>", "Always use <code>if x is None:</code> (identity check)"],
                        ["05", "Circular import error", "Move shared types to <code>models.py</code> or import inside function"],
                        ["06", "Bare <code>except:</code> hiding bugs", "Catch specific errors e.g. <code>except ValueError:</code>"],
                        ["07", "Hardcoding API keys in <code>.py</code>", "Use <code>os.getenv()</code> + <code>.env</code> in <code>.gitignore</code>"],
                        ["08", "Floating point <code>0.1 + 0.2 != 0.3</code>", "Use <code>Decimal</code> for money/accounting math!"],
                    ],
                },
            ],
        },
        {
            "page": 22,
            "kicker": "Page 22 · Interview & Author Desk",
            "title": "Top 10 Python Interview Q&A & Author Desk",
            "subtitle": "Crack Python Developer, Backend & Data interviews with crisp answers.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "qa_grid",
                    "title": "Top 10 Python Interview Questions",
                    "items": [
                        ("1. List vs Tuple?", "List is mutable & dynamic; Tuple is immutable, faster & hashable (usable as dict key)."),
                        ("2. Deep Copy vs Shallow Copy?", "Shallow copies outer container only; Deep copy recursively clones nested objects too."),
                        ("3. What is the GIL?", "Global Interpreter Lock: allows 1 thread to execute Python bytecode at a time in CPython."),
                        ("4. *args vs **kwargs?", "*args collects positional args as tuple; **kwargs collects keyword args as dict."),
                        ("5. What is a Decorator?", "A higher-order function wrapping another function to extend behavior without modifying it."),
                        ("6. Generator vs List?", "List builds all items in RAM; Generator yields 1 item lazily at a time (O(1) memory)."),
                        ("7. is vs ==?", "== compares values; 'is' checks if two variables point to the exact same object in memory."),
                        ("8. What is __init__?", "Initializer method called automatically after a new class instance is created."),
                        ("9. Dict lookup complexity?", "Average O(1) constant time using hash tables."),
                        ("10. What is a Virtual Env?", "Isolated Python directory keeping per-project pip dependencies separate."),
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
CTAS_BY_LANG = {"en": _cta("en"), "hi": _cta("hi"), "gu": _cta("gu")}
HELP_BY_LANG = {
    "en": "Stuck on Python, Pandas, FastAPI, or Automation scripts? Message our desk directly!",
    "hi": "Python, Pandas, FastAPI या Automation scripts में मदद चाहिए? सीधे मैसेज करें!",
    "gu": "Python, Pandas, FastAPI કે Automation scripts માં મદદ જોઈએ છે? સીધો મેસેજ કરો!",
}
