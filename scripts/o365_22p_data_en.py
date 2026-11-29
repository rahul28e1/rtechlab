#!/usr/bin/env python3
"""
English Single Source of Truth for RTechLab Microsoft Office 365 (22 Pages = ₹22 / ₹1 Per Page).
Used for both 2-Color Minimalist and Pure-White Handwritten Notebook editions.
"""

PAGES_DATA_EN = [
    {"page": 1, "type": "cover", "title": "Microsoft Office 365 Mastery Cover"},

    # PAGE 2: FULL 22-PAGE INDEX + ROADMAP
    {
        "page": 2,
        "kicker": "Page 02 · Complete Syllabus",
        "title": "Full 22-Page Index & Learning Map",
        "subtitle": "22 Pages · ₹1 Per Page · Word, Excel, PowerPoint, Outlook, Teams & Copilot Mastery",
        "cartoon": "books",
        "blocks": [
            {
                "type": "two_tables",
                "left_title": "Part 1: Word, Shortcuts & Excel Core (Pages 1–11)",
                "left_headers": ["Page", "Topic Covered"],
                "left_rows": [
                    ["01", "<b>Official Cover</b> — Microsoft Office 365 Edition"],
                    ["02", "<b>Full 22-Page Index</b> & Career Mastery Map"],
                    ["03", "<b>M365 Ecosystem:</b> Word, Excel, PPT, Outlook, Teams"],
                    ["04", "<b>30+ Universal Hotkeys</b> & Ribbon Productivity"],
                    ["05", "<b>Word 365 Layout,</b> Styles & TOC (Free Finale)"],
                    ["06", "<b>Mail Merge,</b> Track Changes & Legal Drafting"],
                    ["07", "<b>Excel Core:</b> Cell Referencing ($A$1) & Ranges"],
                    ["08", "<b>Top 20 Excel Formulas:</b> SUMIFS, IF, TEXT, DATE"],
                    ["09", "<b>Lookup Mastery:</b> XLOOKUP vs VLOOKUP vs INDEX"],
                    ["10", "<b>Dynamic Arrays:</b> FILTER, SORT, UNIQUE, LET"],
                    ["11", "<b>PivotTables,</b> Slicers & Interactive MIS Dashboards"],
                ],
                "right_title": "Part 2: Power Query, PPT, Cloud & AI (Pages 12–22)",
                "right_headers": ["Page", "Topic Covered"],
                "right_rows": [
                    ["12", "<b>Data Cleaning,</b> Conditional Formatting & Validation"],
                    ["13", "<b>Power Query (ETL):</b> 3-Click CSV/ERP Automation"],
                    ["14", "<b>MIS Date, Text & Financial</b> Formula Playbook"],
                    ["15", "<b>PowerPoint Slide Master,</b> Grid & Brand Themes"],
                    ["16", "<b>Morph Transition,</b> SmartArt & Executive Charts"],
                    ["17", "<b>Outlook 365 Inbox Zero:</b> Rules & Calendar"],
                    ["18", "<b>Teams, OneDrive</b> & Live Co-Authoring"],
                    ["19", "<b>M365 Copilot & AI Prompts</b> for Office Work"],
                    ["20", "<b>Security, Passwords,</b> Permissions & Audit Logs"],
                    ["21", "<b>Top 12 Office Mistakes</b> & Instant Error Fixes"],
                    ["22", "<b>Top 10 MIS Interview Q&A</b> + Author & QR Desk"],
                ],
            },
            {
                "type": "flow",
                "title": "4-Stage Office 365 Mastery Path",
                "steps": [
                    ("1. Word & Docs", "Styles, Mail Merge & Clean PDFs"),
                    ("2. Excel & MIS", "XLOOKUP, Pivots & Power Query"),
                    ("3. PPT & Outlook", "Slide Master, Morph & Rules"),
                    ("4. Cloud & AI", "OneDrive, Teams & Copilot"),
                ],
            },
            {
                "type": "table",
                "title": "Career Roles Unlocked After Mastering These 22 Pages",
                "headers": ["Job Role", "Daily M365 Skills Used", "Avg. Starting CTC (India)"],
                "rows": [
                    ["<b>MIS Executive / Analyst</b>", "XLOOKUP, PivotTables, Power Query, Dashboards", "₹3.0 – ₹5.5 LPA"],
                    ["<b>Back-Office / Admin Exec</b>", "Word Mail Merge, Outlook Rules, Teams, Excel", "₹2.4 – ₹4.0 LPA"],
                    ["<b>Operations / HR Coordinator</b>", "Payroll Sheets, Attendance Pivots, PPT Decks", "₹3.2 – ₹6.0 LPA"],
                ],
            },
            {
                "type": "dyk",
                "text": "<b>Did You Know?</b> Over <b>85% of corporate MIS & admin interviews</b> test Excel XLOOKUP/PivotTables, Word Mail Merge, and Outlook Calendar etiquette in practical rounds!",
            },
        ],
    },

    # PAGE 3: M365 ECOSYSTEM & CLOUD WORKFLOW
    {
        "page": 3,
        "kicker": "Page 03 · Cloud Suite",
        "title": "Microsoft 365 Ecosystem & Cloud Architecture",
        "subtitle": "How Word, Excel, PowerPoint, Outlook, Teams & OneDrive sync seamlessly across devices.",
        "cartoon": "tree",
        "blocks": [
            {
                "type": "table",
                "title": "Core Apps in Microsoft 365 & When to Use Which",
                "headers": ["App", "Primary Purpose", "Pro Feature Most Users Miss"],
                "rows": [
                    ["<b>Word 365</b>", "Reports, SOPs, Resumes, Legal Contracts", "Heading Styles + Auto Table of Contents"],
                    ["<b>Excel 365</b>", "MIS Dashboards, Billing, Data Analysis", "Dynamic Arrays (XLOOKUP/FILTER) + Power Query"],
                    ["<b>PowerPoint</b>", "Client Pitches, Board Decks, Training", "Slide Master + Morph Transition"],
                    ["<b>Outlook 365</b>", "Corporate Email, Meetings, Tasks", "Inbox Rules + Delay Delivery + Focus Time"],
                    ["<b>OneDrive / Teams</b>", "Cloud Storage, Live Co-Authoring, Calls", "AutoSave + 30-Day Version History"],
                ],
            },
            {
                "type": "image_card",
                "title": "Visual Architecture: Outlook + Teams + OneDrive Cloud Workflow",
                "image": "outlook_cloud",
                "caption": "Store once in OneDrive/SharePoint → share link in Teams/Outlook → zero duplicate 'Final_v2_FINAL.xlsx' files!",
            },
            {
                "type": "callout",
                "tone": "blue",
                "title": "Golden Cloud Rule: Link Sharing vs File Attachments",
                "text": "Never email 15 MB attachments back and forth. Upload to <b>OneDrive</b>, click <code>Share → Copy Link</code> (View or Edit), and collaborate live with full Version History.",
            },
        ],
    },

    # PAGE 4: 30+ UNIVERSAL HOTKEYS
    {
        "page": 4,
        "kicker": "Page 04 · Speed Mastery",
        "title": "30+ Universal M365 Shortcuts & Ribbon Hacks",
        "subtitle": "Save 45+ minutes every day by keeping your hands on the keyboard across all Office apps.",
        "cartoon": "keyboard",
        "blocks": [
            {
                "type": "two_tables",
                "left_title": "Universal Shortcuts (Word, Excel, PPT)",
                "left_headers": ["Shortcut", "Action"],
                "left_rows": [
                    ["<code>Ctrl + S / F12</code>", "Save / Save As dialog"],
                    ["<code>Ctrl + Z / Y</code>", "Undo / Redo last action"],
                    ["<code>Ctrl + F / H</code>", "Find / Find & Replace"],
                    ["<code>Ctrl + K</code>", "Insert clickable Hyperlink"],
                    ["<code>Ctrl + P</code>", "Print preview & PDF export"],
                    ["<code>Alt + F4</code>", "Close active window"],
                    ["<code>Ctrl + Shift + V</code>", "Paste Plain Text (no formatting)"],
                    ["<code>F4</code>", "Repeat last formatting action!"],
                ],
                "right_title": "Formatting & Navigation Boosters",
                "right_headers": ["Shortcut", "Action"],
                "right_rows": [
                    ["<code>Ctrl + B / I / U</code>", "Bold / Italic / Underline"],
                    ["<code>Ctrl + Shift + C/V</code>", "Copy / Paste Formatting (Painter)"],
                    ["<code>Alt</code> (Tap once)", "Show Ribbon KeyTips (no mouse!)"],
                    ["<code>Ctrl + Home / End</code>", "Jump to start / end of file"],
                    ["<code>Win + V</code>", "Open Clipboard History (25 items)"],
                    ["<code>Ctrl + L / E / R</code>", "Align Left / Center / Right"],
                    ["<code>Ctrl + ] / [</code>", "Increase / Decrease font size"],
                    ["<code>Shift + F3</code>", "Toggle UPPER / lower / Title Case"],
                ],
            },
            {
                "type": "callout",
                "tone": "amber",
                "title": "Pro Secret: The F4 Repeat Key & Alt-KeyTips",
                "text": "In Word, Excel, or PowerPoint, <code>F4</code> repeats your exact last command (e.g., applying yellow highlight or deleting a row). Tap <code>Alt</code> once to trigger any Ribbon button using letters!",
            },
        ],
    },

    # PAGE 5: WORD 365 LAYOUT & STYLES (FREE PREVIEW FINALE)
    {
        "page": 5,
        "kicker": "Page 05 · Word 365 Foundation (Free Finale)",
        "title": "Word 365 Page Setup, Styles & Auto TOC",
        "subtitle": "Format 50-page reports in 2 minutes using Heading Styles, Section Breaks & Navigation Pane.",
        "cartoon": "books",
        "blocks": [
            {
                "type": "image_card",
                "title": "Word 365 Clean Document Architecture",
                "image": "word_layout",
                "caption": "Margins + Header/Footer + Heading 1/2/3 Styles = Automatic Table of Contents & PDF Bookmarks.",
            },
            {
                "type": "table",
                "title": "Essential Word 365 Formatting Rules",
                "headers": ["Feature", "Where to Find", "Why Pros Use It"],
                "rows": [
                    ["<b>Heading 1 / 2 / 3</b>", "Home → Styles", "Generates 1-click Auto Table of Contents"],
                    ["<b>Section Break (Next Page)</b>", "Layout → Breaks", "Mix Portrait & Landscape pages in 1 file"],
                    ["<b>Page Break (Ctrl+Enter)</b>", "Insert → Page Break", "Never press Enter 10 times to start a new page"],
                    ["<b>Format Painter</b>", "Home (Double-Click)", "Lock brush to paint style across multiple lines"],
                ],
            },
            {
                "type": "free_cta",
            },
        ],
    },

    # PAGE 6: WORD MAIL MERGE & TRACK CHANGES
    {
        "page": 6,
        "kicker": "Page 06 · Word 365 Automation",
        "title": "Mail Merge, Track Changes & Legal Drafting",
        "subtitle": "Generate 500 personalized offer letters, certificates, or fee receipts from 1 Excel sheet.",
        "cartoon": "default",
        "blocks": [
            {
                "type": "flow",
                "title": "5-Step Mail Merge Pipeline (Word + Excel)",
                "steps": [
                    ("1. Excel List", "Clean headers: Name, Email, Role"),
                    ("2. Start Merge", "Mailings → Letters / Email"),
                    ("3. Select List", "Use an Existing List (.xlsx)"),
                    ("4. Insert Fields", "«Name», «Date», «Salary»"),
                    ("5. Finish", "Print PDFs or Send 500 Emails"),
                ],
            },
            {
                "type": "table",
                "title": "Review, Track Changes & Legal Document Tools",
                "headers": ["Tool", "Shortcut / Menu", "Real Office Use Case"],
                "rows": [
                    ["<b>Track Changes</b>", "<code>Ctrl + Shift + E</code>", "Highlights every edit in red for manager approval"],
                    ["<b>Compare Docs</b>", "Review → Compare", "Finds exact differences between v1 and v2 contracts"],
                    ["<b>Restrict Editing</b>", "Review → Protect", "Allow only comments or form filling (lock text)"],
                    ["<b>Watermark & PDF</b>", "Design → Watermark", "Add 'CONFIDENTIAL' & export searchable PDF"],
                ],
            },
            {
                "type": "dyk",
                "text": "<b>Did You Know?</b> Always format currency/dates inside Excel or use Word's <code>\\# \"#,##0\"</code> field switch during Mail Merge so numbers don't lose formatting!",
            },
        ],
    },

    # PAGE 7: EXCEL 365 CORE ANATOMY & REFERENCING
    {
        "page": 7,
        "kicker": "Page 07 · Excel Foundation",
        "title": "Excel Cell Referencing ($A$1) & Excel Tables",
        "subtitle": "Master Relative, Absolute & Mixed references plus Ctrl+T Tables — the #1 Excel skill.",
        "cartoon": "scale",
        "blocks": [
            {
                "type": "table",
                "title": "The 3 Cell Reference Types (Press F4 to Cycle)",
                "headers": ["Type", "Syntax", "What Locks When Dragged?", "Example Use Case"],
                "rows": [
                    ["<b>Relative</b>", "<code>A1</code>", "Nothing locks (shifts row & col)", "<code>=B2*C2</code> (Qty × Price per row)"],
                    ["<b>Absolute</b>", "<code>$A$1</code>", "Both Column & Row lock", "<code>=B2*$F$1</code> (Fixed 18% GST cell)"],
                    ["<b>Mixed (Col)</b>", "<code>$A1</code>", "Column A locked, Row shifts", "Multi-month commission matrix"],
                    ["<b>Mixed (Row)</b>", "<code>A$1</code>", "Row 1 locked, Column shifts", "Horizontal rate header lookup"],
                ],
            },
            {
                "type": "callout",
                "tone": "blue",
                "title": "Why You Should ALWAYS Convert Data to an Excel Table (Ctrl + T)",
                "text": "1) Formulas auto-fill down new rows · 2) Headers stay visible when scrolling · 3) Charts & PivotTables auto-expand when new data is added · 4) Structured names like <code>Sales[Amount]</code>.",
            },
            {
                "type": "table",
                "title": "Fastest Excel Navigation & Selection Shortcuts",
                "headers": ["Shortcut", "Action"],
                "rows": [
                    ["<code>Ctrl + Arrow</code>", "Jump to edge of data block (row 1 to 50,000 in 0.1s)"],
                    ["<code>Ctrl + Shift + Arrow</code>", "Select entire column/row of data"],
                    ["<code>Ctrl + Space / Shift + Space</code>", "Select entire Column / entire Row"],
                    ["<code>Alt + =</code>", "Instant AutoSum at bottom of column"],
                ],
            },
        ],
    },

    # PAGE 8: TOP 20 EXCEL FORMULAS
    {
        "page": 8,
        "kicker": "Page 08 · Core Formulas",
        "title": "Top 20 Essential Excel Formulas for Daily Work",
        "subtitle": "Math, Logic, Text & Date formulas that handle 90% of office billing and MIS tasks.",
        "cartoon": "default",
        "blocks": [
            {
                "type": "two_tables",
                "left_title": "Aggregation & Conditional Math",
                "left_headers": ["Formula", "What It Does"],
                "left_rows": [
                    ["<code>=SUM(A2:A50)</code>", "Total of range"],
                    ["<code>=SUMIFS(sum,c1,v1)</code>", "Sum with multiple criteria"],
                    ["<code>=COUNTIFS(c1,v1)</code>", "Count matching rows"],
                    ["<code>=AVERAGEIFS(...)</code>", "Average with conditions"],
                    ["<code>=ROUND(val, 2)</code>", "Round to 2 decimals"],
                    ["<code>=SUBTOTAL(9, rng)</code>", "Sum ONLY visible filtered rows!"],
                ],
                "right_title": "Logic, Text & Error Handling",
                "right_headers": ["Formula", "What It Does"],
                "right_rows": [
                    ["<code>=IF(cond, T, F)</code>", "Basic Pass/Fail decision"],
                    ["<code>=IFS(c1,r1,c2,r2)</code>", "Clean multi-tier grading"],
                    ["<code>=AND(c1,c2) / OR()</code>", "Combine multiple tests"],
                    ["<code>=IFERROR(val, \"\")</code>", "Hide ugly #N/A or #DIV/0!"],
                    ["<code>=TRIM(CLEAN(A2))</code>", "Remove extra spaces/breaks"],
                    ["<code>=TEXTJOIN(\",\",1,rng)</code>", "Combine cells with comma"],
                ],
            },
            {
                "type": "callout",
                "tone": "amber",
                "title": "Interview Favorite: SUM vs SUBTOTAL(9, ...) vs SUBTOTAL(109, ...)",
                "text": "<code>=SUM()</code> adds hidden/filtered rows too. Use <code>=SUBTOTAL(9, A2:A100)</code> so totals automatically update when you apply AutoFilter!",
            },
        ],
    },

    # PAGE 9: LOOKUP MASTERY (XLOOKUP vs VLOOKUP vs INDEX+MATCH)
    {
        "page": 9,
        "kicker": "Page 09 · Lookup Engine",
        "title": "XLOOKUP vs VLOOKUP vs INDEX+MATCH",
        "subtitle": "Never break a lookup formula again when someone inserts a new column.",
        "cartoon": "scale",
        "blocks": [
            {
                "type": "table",
                "title": "Side-by-Side Lookup Comparison",
                "headers": ["Feature", "VLOOKUP (Legacy)", "INDEX + MATCH", "XLOOKUP (Modern 365)"],
                "rows": [
                    ["<b>Syntax</b>", "<code>=VLOOKUP(id, tbl, 3, 0)</code>", "<code>=INDEX(ret, MATCH(id, col, 0))</code>", "<code>=XLOOKUP(id, look, ret, \"NF\")</code>"],
                    ["<b>Look Left?</b>", "❌ No (Right only)", "✅ Yes (Any direction)", "✅ Yes (Any direction)"],
                    ["<b>Insert Col Safe?</b>", "❌ Breaks col_index", "✅ Safe", "✅ Safe"],
                    ["<b>Built-in Not Found?</b>", "❌ Needs IFERROR", "❌ Needs IFERROR", "✅ 4th argument built-in"],
                    ["<b>Return Multi-Cols?</b>", "❌ Single col only", "❌ Single col only", "✅ Spills entire row!"],
                ],
            },
            {
                "type": "callout",
                "tone": "blue",
                "title": "Real Example: Fetch Price & GST% in One XLOOKUP Formula",
                "text": "<code>=XLOOKUP(A2, Products[SKU], Products[[Price]:[GST%]], \"SKU Missing\")</code> — Looks up SKU in column A and spills both Price and GST% automatically!",
            },
            {
                "type": "dyk",
                "text": "<b>Did You Know?</b> <code>VLOOKUP</code> defaults to Approximate Match (<code>TRUE</code>) if you forget the <code>0</code> or <code>FALSE</code> at the end — whereas <code>XLOOKUP</code> defaults to Exact Match!",
            },
        ],
    },

    # PAGE 10: DYNAMIC ARRAYS (FILTER, SORT, UNIQUE, LET)
    {
        "page": 10,
        "kicker": "Page 10 · Excel 365 Superpower",
        "title": "Dynamic Array Formulas: FILTER, SORT & UNIQUE",
        "subtitle": "Write one formula in one cell — Excel spills the entire live report automatically.",
        "cartoon": "keyboard",
        "blocks": [
            {
                "type": "image_card",
                "title": "Dynamic Array Spill Grid in Excel 365",
                "image": "excel_arrays",
                "caption": "One formula in cell F2 spills matching rows dynamically. Use # (e.g., F2#) to reference the full spilled range.",
            },
            {
                "type": "table",
                "title": "Top 5 Dynamic Array Formulas",
                "headers": ["Formula", "Syntax", "Real Business Output"],
                "rows": [
                    ["<b>FILTER</b>", "<code>=FILTER(A2:D99, C2:C99=\"West\", \"None\")</code>", "Live filtered table of West region sales"],
                    ["<b>UNIQUE</b>", "<code>=UNIQUE(B2:B99)</code>", "Instant list of distinct customers/products"],
                    ["<b>SORT</b>", "<code>=SORT(A2:D99, 4, -1)</code>", "Auto-sort table by 4th column descending"],
                    ["<b>TEXTSPLIT</b>", "<code>=TEXTSPLIT(A2, \",\")</code>", "Split CSV text into separate columns"],
                    ["<b>LET</b>", "<code>=LET(x, SUM(A:A), x*0.18)</code>", "Name variables inside a formula for speed"],
                ],
            },
            {
                "type": "callout",
                "tone": "amber",
                "title": "Fixing #SPILL! Error in 2 Seconds",
                "text": "<code>#SPILL!</code> simply means there is text or a merged cell blocking the area where the array wants to expand. Clear the cells below/right, and it resolves instantly!",
            },
        ],
    },

    # PAGE 11: PIVOTTABLES, SLICERS & MIS DASHBOARDS
    {
        "page": 11,
        "kicker": "Page 11 · MIS & Analytics",
        "title": "PivotTables, Slicers & Interactive Dashboards",
        "subtitle": "Summarize 100,000+ rows into executive-ready reports in under 60 seconds without formulas.",
        "cartoon": "books",
        "blocks": [
            {
                "type": "flow",
                "title": "4-Quadrant PivotTable Builder Rules",
                "steps": [
                    ("1. Filters", "Top page filter (Year / Branch)"),
                    ("2. Columns", "Horizontal buckets (Jan–Dec)"),
                    ("3. Rows", "Categories (Product / Rep)"),
                    ("4. Values", "Numbers (Sum / Count / % of Total)"),
                ],
            },
            {
                "type": "table",
                "title": "Pro PivotTable Features for MIS Analysts",
                "headers": ["Feature", "How to Enable", "Impact on Dashboard"],
                "rows": [
                    ["<b>Slicers & Timelines</b>", "PivotAnalyze → Insert Slicer", "Clickable visual filter buttons for managers"],
                    ["<b>Report Connections</b>", "Right-Click Slicer → Connections", "1 Slicer controls 4 PivotTables & Charts together"],
                    ["<b>Show Values As %</b>", "Right-Click Value → % of Grand Total", "Instant contribution % without helper columns"],
                    ["<b>Group Dates</b>", "Right-Click Date → Group (Months/Qtr)", "Auto-create Monthly & Quarterly summaries"],
                ],
            },
            {
                "type": "dyk",
                "text": "<b>Did You Know?</b> Always press <code>Alt + F5</code> (or Data → Refresh All) before sending a PivotTable report — PivotTables do NOT auto-refresh on edit!",
            },
        ],
    },

    # PAGE 12: DATA CLEANING & CONDITIONAL FORMATTING
    {
        "page": 12,
        "kicker": "Page 12 · Data Hygiene",
        "title": "Data Cleaning, Validation & Conditional Formatting",
        "subtitle": "Stop garbage data at entry and highlight exceptions, duplicates & overdue bills visually.",
        "cartoon": "default",
        "blocks": [
            {
                "type": "two_tables",
                "left_title": "Instant Data Cleaning Toolkit",
                "left_headers": ["Tool / Shortcut", "What It Fixes"],
                "left_rows": [
                    ["<code>Ctrl + E</code> (Flash Fill)", "Splits/combines names, emails, PINs by example"],
                    ["Data → Remove Duplicates", "Deletes duplicate invoice/phone rows"],
                    ["Data → Text to Columns", "Fixes numbers stored as text or splits CSV"],
                    ["<code>Ctrl + H</code> (Replace)", "Bulk-fix spaces, hyphens, or currency text"],
                ],
                "right_title": "Validation & Visual Alerts",
                "right_headers": ["Feature", "Real Office Use"],
                "right_rows": [
                    ["Data Validation → List", "Create clean dropdown menus (Status/Dept)"],
                    ["Highlight Duplicates", "Spot double-billed invoices in red"],
                    ["Data Bars / Color Scales", "In-cell visual progress & heatmaps"],
                    ["Formula Rule: <code>=$D2&lt;TODAY()</code>", "Auto-highlight overdue payment rows"],
                ],
            },
            {
                "type": "callout",
                "tone": "blue",
                "title": "Flash Fill (Ctrl + E) Magic",
                "text": "Type the first formatted output in the adjacent column (e.g., <code>rahul.patel</code> from <code>Rahul Patel</code>) and press <code>Ctrl + E</code> — Excel fills 10,000 rows in 1 second!",
            },
        ],
    },

    # PAGE 13: POWER QUERY (ETL AUTOMATION)
    {
        "page": 13,
        "kicker": "Page 13 · Zero-Code Automation",
        "title": "Power Query (ETL): Automate Raw ERP/CSV Exports",
        "subtitle": "Clean, unpivot, merge & append 50 monthly files in 1 click — no VBA macros required.",
        "cartoon": "tree",
        "blocks": [
            {
                "type": "flow",
                "title": "Power Query 4-Step Automation Loop",
                "steps": [
                    ("1. Get Data", "From Folder / CSV / Web / PDF"),
                    ("2. Transform", "Remove blanks, Split, Unpivot"),
                    ("3. Applied Steps", "Every click is recorded forever"),
                    ("4. Close & Load", "Next month: just click Refresh!"),
                ],
            },
            {
                "type": "table",
                "title": "Top 5 Power Query Transformations",
                "headers": ["Task", "Power Query Button", "Why It Beats Manual Excel"],
                "rows": [
                    ["<b>Combine 12 Monthly CSVs</b>", "Get Data → From Folder", "Auto-merges new monthly files dropped in folder"],
                    ["<b>Fix Cross-Tab Reports</b>", "Transform → Unpivot Other Columns", "Converts wide Jan–Dec columns into Pivot-ready rows"],
                    ["<b>Join 2 Tables (SQL Style)</b>", "Home → Merge Queries", "Replaces slow VLOOKUPs on 500k+ row datasets"],
                    ["<b>Extract From PDF Table</b>", "Get Data → From PDF", "Pulls clean tables out of bank/GST PDFs"],
                    ["<b>Fill Down Blank Cells</b>", "Transform → Fill → Down", "Fixes Tally/SAP grouped exports in 1 click"],
                ],
            },
        ],
    },

    # PAGE 14: MIS DATE, TEXT & FINANCIAL FORMULAS
    {
        "page": 14,
        "kicker": "Page 14 · MIS Formula Playbook",
        "title": "Date, Text & Financial Formulas for Analysts",
        "subtitle": "Calculate ageing buckets, EMIs, working days & clean MIS labels effortlessly.",
        "cartoon": "scale",
        "blocks": [
            {
                "type": "table",
                "title": "Essential MIS Date, Text & Finance Functions",
                "headers": ["Category", "Formula", "Output / Real Use Case"],
                "rows": [
                    ["<b>Date</b>", "<code>=DATEDIF(start, TODAY(), \"Y\")</code>", "Exact employee age or tenure in years"],
                    ["<b>Date</b>", "<code>=EOMONTH(A2, 0)</code>", "Last day of the month (billing cycles)"],
                    ["<b>Date</b>", "<code>=NETWORKDAYS(s, e, hols)</code>", "Actual working days excluding weekends/holidays"],
                    ["<b>Text</b>", "<code>=TEXT(A2, \"dd-mmm-yyyy\")</code>", "Format date cleanly inside text strings"],
                    ["<b>Finance</b>", "<code>=PMT(rate/12, months, -loan)</code>", "Monthly Loan EMI calculator"],
                    ["<b>Finance</b>", "<code>=XIRR(cashflows, dates)</code>", "True annualized return on irregular investments"],
                ],
            },
            {
                "type": "callout",
                "tone": "amber",
                "title": "Ageing Bucket Formula for Accounts Receivable",
                "text": "<code>=IFS(A2<=30,\"0-30 Days\", A2<=60,\"31-60 Days\", A2<=90,\"61-90 Days\", TRUE,\"90+ Overdue\")</code> — Instant customer credit ageing!",
            },
        ],
    },

    # PAGE 15: POWERPOINT SLIDE MASTER & BRAND THEMES
    {
        "page": 15,
        "kicker": "Page 15 · Presentation Architecture",
        "title": "PowerPoint 365: Slide Master, Grids & Themes",
        "subtitle": "Build consistent 40-slide corporate decks where logo, fonts & colors update globally.",
        "cartoon": "books",
        "blocks": [
            {
                "type": "image_card",
                "title": "Slide Master Hierarchy & Morph Workflow",
                "image": "ppt_master",
                "caption": "Edit the Parent Slide Master once (View → Slide Master) to lock brand logo, footer, and typography across all layouts.",
            },
            {
                "type": "table",
                "title": "Pro PowerPoint Setup Checklist",
                "headers": ["Setting", "Shortcut / Location", "Executive Standard"],
                "rows": [
                    ["<b>Slide Size</b>", "Design → Slide Size", "16:9 Widescreen (Always for modern screens)"],
                    ["<b>Guides & Gridlines</b>", "<code>Alt + F9</code> / <code>Shift + F9</code>", "Align every box & chart to clean margins"],
                    ["<b>Selection Pane</b>", "<code>Alt + F10</code>", "Rename & hide overlapping shapes/layers"],
                    ["<b>Group / Ungroup</b>", "<code>Ctrl + G</code> / <code>Ctrl + Shift + G</code>", "Move multi-part diagrams as 1 clean unit"],
                ],
            },
        ],
    },

    # PAGE 16: POWERPOINT MORPH & EXECUTIVE DECK RULES
    {
        "page": 16,
        "kicker": "Page 16 · Visual Storytelling",
        "title": "Morph Transition, Charts & 10-Second Deck Rules",
        "subtitle": "Turn boring bullet-point slides into cinematic executive presentations.",
        "cartoon": "keyboard",
        "blocks": [
            {
                "type": "table",
                "title": "How to Create Cinematic Morph Animations in 15 Seconds",
                "headers": ["Step", "Action", "Pro Tip (!! Naming Trick)"],
                "rows": [
                    ["<b>Step 1</b>", "Design Slide 1 with objects/icons", "Keep layout clean with plenty of whitespace"],
                    ["<b>Step 2</b>", "Duplicate Slide (<code>Ctrl + D</code>)", "Move, resize, or rotate objects on Slide 2"],
                    ["<b>Step 3</b>", "Transitions → Select <b>Morph</b>", "PowerPoint smoothly animates between positions"],
                    ["<b>Pro Trick</b>", "Name matching objects <code>!!hero</code>", "In Selection Pane (<code>Alt+F10</code>), morphs even different shapes!"],
                ],
            },
            {
                "type": "callout",
                "tone": "blue",
                "title": "The 10-Second Executive Slide Rule (6×6 Rule)",
                "text": "1) Max <b>1 key takeaway</b> per slide (put the conclusion in the title) · 2) Max <b>6 bullets × 6 words</b> · 3) Paste Excel charts using <b>Keep Source Formatting & Link Data</b> so numbers stay live!",
            },
            {
                "type": "dyk",
                "text": "<b>Did You Know?</b> Pressing <code>B</code> (Black screen) or <code>W</code> (White screen) during a live slideshow pauses the screen so the audience focuses on you!",
            },
        ],
    },

    # PAGE 17: OUTLOOK 365 INBOX ZERO & CALENDAR
    {
        "page": 17,
        "kicker": "Page 17 · Corporate Communication",
        "title": "Outlook 365 Inbox Zero: Rules & Calendar Mastery",
        "subtitle": "Automate email sorting, schedule across time zones & never miss a follow-up.",
        "cartoon": "default",
        "blocks": [
            {
                "type": "table",
                "title": "Outlook 365 Productivity Power Tools",
                "headers": ["Feature", "Shortcut / Path", "How It Saves 30 Mins/Day"],
                "rows": [
                    ["<b>Inbox Rules</b>", "Home → Rules → Create Rule", "Auto-move newsletters/CCs to folders"],
                    ["<b>Quick Steps</b>", "Home → Quick Steps", "1 click = Move + Mark Read + Forward to team"],
                    ["<b>Delay Delivery</b>", "Options → Delay Delivery", "Write at 11 PM, schedule send for 9:00 AM"],
                    ["<b>Scheduling Assistant</b>", "New Meeting → Assistant", "See teammates' free/busy slots before inviting"],
                    ["<b>Quick Shortcuts</b>", "<code>Ctrl+1 / 2 / 3 / 4</code>", "Switch Mail / Calendar / Contacts / Tasks"],
                ],
            },
            {
                "type": "callout",
                "tone": "amber",
                "title": "Professional Email Etiquette Checklist",
                "text": "1) Clear action-based Subject (e.g., <code>[Action Required] Q3 MIS Sheet by 5 PM</code>) · 2) Put key ask in first 2 lines · 3) Use <b>Reply All</b> only when everyone needs the update!",
            },
        ],
    },

    # PAGE 18: TEAMS, ONEDRIVE & LIVE CO-AUTHORING
    {
        "page": 18,
        "kicker": "Page 18 · Cloud Collaboration",
        "title": "Microsoft Teams, OneDrive & Live Co-Authoring",
        "subtitle": "Work simultaneously in the same Excel/Word file with zero version conflicts.",
        "cartoon": "tree",
        "blocks": [
            {
                "type": "table",
                "title": "OneDrive & Teams Essential Collaboration Workflows",
                "headers": ["Feature", "Where to Use", "Why Teams Rely on It"],
                "rows": [
                    ["<b>AutoSave & Version History</b>", "Title Bar → File Name → History", "Restore any previous version up to 30 days back"],
                    ["<b>@Mentions in Comments</b>", "Review → New Comment → <code>@Name</code>", "Sends instant email + Teams ping to assign tasks"],
                    ["<b>Teams Shortcuts</b>", "<code>Ctrl+Shift+M</code> / <code>Ctrl+Shift+O</code>", "Instant Mute/Unmute Mic & Toggle Camera"],
                    ["<b>SharePoint / Channels</b>", "Teams → Files Tab", "Central team drive (survives even if staff leaves)"],
                ],
            },
            {
                "type": "callout",
                "tone": "blue",
                "title": "Sheet View in Shared Excel Files",
                "text": "When 5 people are filtering the same shared Excel sheet, click <b>View → Sheet View → New</b> so your sorting/filtering doesn't disrupt anyone else's screen!",
            },
        ],
    },

    # PAGE 19: MICROSOFT 365 COPILOT & AI PROMPTS
    {
        "page": 19,
        "kicker": "Page 19 · AI-Powered Office",
        "title": "Microsoft 365 Copilot & Ready-to-Use Prompts",
        "subtitle": "Use AI inside Word, Excel, PowerPoint & Outlook to draft, analyze & summarize 5x faster.",
        "cartoon": "keyboard",
        "blocks": [
            {
                "type": "table",
                "title": "High-Impact Copy-Paste Prompts Across M365 Apps",
                "headers": ["App", "Prompt Example", "Result Delivered"],
                "rows": [
                    ["<b>Word</b>", "\"Draft a 1-page client proposal from these 5 bullets in formal tone\"", "Structured executive proposal with headings"],
                    ["<b>Excel</b>", "\"Show top 3 revenue anomalies by region and add a formula column\"", "Instant insights + dynamic Excel column"],
                    ["<b>PowerPoint</b>", "\"Create a 6-slide presentation based on [Proposal.docx]\"", "Full deck with speaker notes & icons"],
                    ["<b>Outlook</b>", "\"Summarize this 20-email thread and list action items for me\"", "3-bullet summary + owner deadlines"],
                    ["<b>Teams</b>", "\"Recap key decisions & unresolved questions from this meeting\"", "Automated Minutes of Meeting (MoM)"],
                ],
            },
            {
                "type": "dyk",
                "text": "<b>Did You Know?</b> Even without a paid Copilot license, you can use <b>Excel Analyze Data</b> (Home → Analyze Data) to ask plain-English questions and auto-generate PivotTables!",
            },
        ],
    },

    # PAGE 20: SECURITY, PASSWORDS & AUDIT LOGS
    {
        "page": 20,
        "kicker": "Page 20 · Data Protection",
        "title": "Security, Password Protection & Document Hygiene",
        "subtitle": "Protect confidential salary sheets, contracts & client databases before sharing externally.",
        "cartoon": "scale",
        "blocks": [
            {
                "type": "table",
                "title": "4 Layers of Office 365 File Protection",
                "headers": ["Protection Level", "How to Apply", "What It Prevents"],
                "rows": [
                    ["<b>Encrypt with Password</b>", "File → Info → Protect → Encrypt", "AES-256 lock; file cannot be opened without password"],
                    ["<b>Protect Sheet / Range</b>", "Review → Protect Sheet", "Allows typing in input cells while locking formulas"],
                    ["<b>Inspect Document</b>", "File → Info → Check for Issues", "Strips hidden author metadata, comments & hidden rows"],
                    ["<b>OneDrive Link Expiry</b>", "Share → Link Settings → Set Expiry", "Auto-revokes external client access after 7/30 days"],
                ],
            },
            {
                "type": "callout",
                "tone": "amber",
                "title": "Never Forget: Hidden Rows ≠ Deleted Data!",
                "text": "Before emailing an Excel file to a client, run <b>Check for Issues → Inspect Document</b> so hidden salary sheets or internal comments aren't accidentally leaked.",
            },
        ],
    },

    # PAGE 21: TOP 12 OFFICE MISTAKES & INSTANT FIXES
    {
        "page": 21,
        "kicker": "Page 21 · Troubleshooting",
        "title": "Top 12 Office 365 Mistakes & Instant Fixes",
        "subtitle": "Solve #N/A, #REF!, #SPILL!, broken links & ugly print cutoffs in seconds.",
        "cartoon": "default",
        "blocks": [
            {
                "type": "table",
                "title": "Common Errors & Exact 10-Second Fixes",
                "headers": ["#", "Mistake / Error", "Instant Fix"],
                "rows": [
                    ["01", "<code>#N/A</code> in XLOOKUP/VLOOKUP", "Extra spaces or text-vs-number mismatch → wrap with <code>TRIM()</code> or <code>VALUE()</code>"],
                    ["02", "<code>#REF!</code> error", "A referenced cell/column was deleted → Undo (<code>Ctrl+Z</code>) or use <code>INDEX/XLOOKUP</code>"],
                    ["03", "<code>#VALUE!</code> error", "Doing math on text (e.g., \"100 rs\" + 50) → clean text out of numeric cells"],
                    ["04", "<code>###</code> shown in Excel cell", "Column is too narrow or negative date → double-click column border"],
                    ["05", "Excel prints 1 column per page", "Page Layout → Scale to Fit → <b>Width: 1 page</b>"],
                    ["06", "Leading zero disappears (00123)", "Format cell as <b>Text (@)</b> or start with apostrophe <code>'00123</code>"],
                    ["07", "Date flips DD/MM vs MM/DD", "Use Data → Text to Columns (Step 3: Date DMY) to standardize"],
                    ["08", "Word table splits awkwardly", "Table Properties → Uncheck <i>Allow row to break across pages</i>"],
                    ["09", "PPT fonts break on client PC", "File → Options → Save → Check <b>Embed fonts in the file</b>"],
                    ["10", "Forgot to attach file in Outlook", "Outlook warns automatically if body says \"attached\" with no file!"],
                    ["11", "Merged cells break sorting/Pivot", "Never merge cells in data! Use <b>Center Across Selection</b> instead"],
                    ["12", "Slow 50 MB Excel workbook", "Save as <b>Excel Binary (.xlsb)</b> & delete unused formatting beyond last row"],
                ],
            },
        ],
    },

    # PAGE 22: TOP 10 INTERVIEW Q&A + AUTHOR DESK
    {
        "page": 22,
        "kicker": "Page 22 · Interview & Author Desk",
        "title": "Top 10 M365 Interview Q&A & Author Desk",
        "subtitle": "Crack any MIS Executive, Data Analyst, or Office Admin interview with confidence.",
        "cartoon": "books",
        "blocks": [
            {
                "type": "qa_grid",
                "title": "Top 10 Microsoft Office 365 & MIS Interview Questions",
                "items": [
                    ("1. XLOOKUP vs VLOOKUP?", "XLOOKUP looks left/right, defaults to exact match, and won't break on column insert."),
                    ("2. What is $A$1 vs A1?", "$A$1 locks both row & column (Absolute); A1 shifts when dragged (Relative)."),
                    ("3. Why use PivotTables?", "Summarize 100k+ rows dynamically by drag-and-drop with Slicers & zero formulas."),
                    ("4. SUBTOTAL vs SUM?", "SUBTOTAL(9,...) ignores hidden/filtered rows; SUM() adds everything."),
                    ("5. What is Power Query?", "Zero-code ETL tool to clean, unpivot & merge CSV/PDF/folder files in 1 click."),
                    ("6. What causes #SPILL!?", "Blocked cells preventing a Dynamic Array formula (FILTER/UNIQUE) from expanding."),
                    ("7. Word Mail Merge use?", "Bulk-generate personalized letters/emails from 1 Word template + 1 Excel list."),
                    ("8. What is Slide Master?", "Master layout controlling global logo, fonts & footers across all PPT slides."),
                    ("9. Ctrl+Shift+V vs Ctrl+V?", "Ctrl+Shift+V pastes plain unformatted text matching destination style."),
                    ("10. How to fix merged cell issues?", "Avoid merging in datasets; use Format Cells → Alignment → Center Across Selection."),
                ],
            },
            {
                "type": "author_desk",
            },
        ],
    },
]

FREE_PAGE_5_CTA_EN = {
    "type": "free_cta",
    "badge": "5-PAGE FREE PREVIEW COMPLETE",
    "headline": "Enjoyed Pages 1–5? Unlock All 22 Pages for Just ₹22!",
    "sub": "Get Pages 6–22 instantly: Mail Merge, XLOOKUP, Dynamic Arrays (FILTER/SORT), PivotTables, Power Query, Slide Master, Outlook Rules, Copilot Prompts & Top 10 Interview Q&A.",
    "btn_text": "Unlock Full 22 Pages — ₹22 →",
    "url": "https://rtechlab.vercel.app/notes?book=office-365&plan=cheatsheet",
}
