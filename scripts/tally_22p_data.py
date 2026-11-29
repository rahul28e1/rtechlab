#!/usr/bin/env python3
"""
Enriched Single Source of Truth for RTechLab Tally Prime (22 Pages = ₹22 / ₹1 Per Page).
Every page (2-22) is calibrated to fill 92-98% of A4 height in BOTH themes:
  1. 2-Color Minimalist Editorial Theme (Deep Slate #0F172A + Electric Blue #2563EB)
  2. Pure-White Handwritten Notebook Theme (Spiral + Ruled Lines + Cartoons)
"""

PAGES_DATA = [
    {"page": 1, "type": "cover", "title": "Tally Prime Mastery Cover"},

    # PAGE 2: FULL 22-PAGE INDEX + ROADMAP + WHO THIS IS FOR
    {
        "page": 2,
        "kicker": "Page 02 · Complete Syllabus",
        "title": "Full 22-Page Index & Learning Map",
        "subtitle": "22 Pages · ₹1 Per Page · Everything a Working Accountant & Commerce Student Needs",
        "cartoon": "books",
        "blocks": [
            {
                "type": "two_tables",
                "left_title": "Part 1: Core Accounting & Setup (Pages 1–11)",
                "left_headers": ["Page", "Topic Covered"],
                "left_rows": [
                    ["01", "<b>Official Cover</b> — Tally Prime Desk Edition"],
                    ["02", "<b>Full 22-Page Index</b> & Mastery Roadmap"],
                    ["03", "<b>3 Golden Rules</b> & Double-Entry Accounting"],
                    ["04", "<b>28 Predefined Groups</b> (15 Primary + 13 Sub)"],
                    ["05", "<b>24 Vouchers & 35 Pro Hotkeys</b> (Free Finale)"],
                    ["06", "<b>Company Creation</b> & F11 Essential Features"],
                    ["07", "<b>Ledgers, Cost Centres</b> & Opening Balances"],
                    ["08", "<b>Inventory Mastery:</b> Units, Godowns & Stock"],
                    ["09", "<b>Purchase-to-Pay (P2P)</b> & Order-to-Cash Flow"],
                    ["10", "<b>Modern GST (0%/5%/18%/40%)</b> & Tax Math"],
                    ["11", "<b>E-Way Bill (₹50k)</b> & E-Invoice (IRN/QR Rules)"],
                ],
                "right_title": "Part 2: Tax, Banking, Audit & Career (Pages 12–22)",
                "right_headers": ["Page", "Topic Covered"],
                "right_rows": [
                    ["12", "<b>TDS & Form 26Q</b> (194C, 194J, 194H, 194I)"],
                    ["13", "<b>ITC Set-Off Order</b> & Reverse Charge (RCM)"],
                    ["14", "<b>Cheque & Bank Reconciliation (BRS)</b> Mastery"],
                    ["15", "<b>Debit Note, Credit Note</b> & GST Adjustments"],
                    ["16", "<b>Payroll, PF, ESI</b> & Attendance Vouchers"],
                    ["17", "<b>Security Control, TallyVault</b> & Auto Backup"],
                    ["18", "<b>Reading Balance Sheet & P&L</b> Like a CA"],
                    ["19", "<b>GSTR-1, GSTR-3B & GSTR-2B</b> Reconciliation"],
                    ["20", "<b>Year-End Closing</b> & Audit Checklist (March 31)"],
                    ["21", "<b>Top 12 Accountant Mistakes</b> & Instant Fixes"],
                    ["22", "<b>Top 10 Interview Q&A</b> + Author & QR Desk"],
                ],
            },
            {
                "type": "flow",
                "title": "How to Master Tally Prime in 4 Practical Stages",
                "steps": [
                    ("Stage 1 (P 3–7)", "Rules, Groups & Ledgers", "Foundation"),
                    ("Stage 2 (P 8–11)", "Inventory, GST & E-Invoice", "Daily Billing"),
                    ("Stage 3 (P 12–17)", "TDS, BRS, Payroll & Vault", "Office Pro"),
                    ("Stage 4 (P 18–22)", "GSTR, Audit & Interview", "CA-Ready"),
                ],
            },
            {
                "type": "table",
                "title": "Career Roles Unlocked After Mastering These 22 Pages",
                "headers": ["Job Role", "Key Skills Used Daily", "Avg. Starting CTC (India)"],
                "rows": [
                    ["<b>Accounts Executive</b>", "Sales/Purchase, BRS, Petty Cash, Party Follow-up", "₹2.4 – ₹4.2 LPA"],
                    ["<b>GST & TDS Billing Specialist</b>", "GSTR-1/2B/3B, E-Invoice, E-Way Bill, Form 26Q", "₹3.5 – ₹6.0 LPA"],
                    ["<b>Senior Accountant / MIS</b>", "Balance Sheet, Audit Trail, Payroll, Cost Centres", "₹5.5 – ₹9.5 LPA+"],
                ],
            },
            {
                "type": "dyk",
                "text": "Over <b>2.3 million+ Indian businesses</b> and CA firms run their daily billing, GST returns, and payroll on Tally Prime — making Tally + GST one of the fastest job-getting skills in India!"
            },
        ],
    },

    # PAGE 3: 3 GOLDEN RULES & DOUBLE-ENTRY ACCOUNTING
    {
        "page": 3,
        "kicker": "Page 03 · Accounting Foundation",
        "title": "3 Golden Rules & Double-Entry System",
        "subtitle": "Every journal entry in Tally Prime is built on these 3 timeless rules — master them once, never guess Dr/Cr again.",
        "cartoon": "scale",
        "blocks": [
            {
                "type": "table",
                "title": "The 3 Golden Rules of Accounting (Personal, Real, Nominal)",
                "headers": ["Account Type", "Debit (Dr) Rule", "Credit (Cr) Rule", "Real Tally Examples"],
                "rows": [
                    ["<b>Personal Account</b><br>(People & Companies)", "<b>Debit the Receiver</b>", "<b>Credit the Giver</b>", "<code>Rahul Traders</code>, <code>HDFC Bank</code>, <code>Capital A/c</code>"],
                    ["<b>Real Account</b><br>(Assets & Property)", "<b>Debit What Comes In</b>", "<b>Credit What Goes Out</b>", "<code>Cash A/c</code>, <code>Laptop A/c</code>, <code>Furniture</code>"],
                    ["<b>Nominal Account</b><br>(Expenses & Income)", "<b>Debit All Expenses & Losses</b>", "<b>Credit All Incomes & Gains</b>", "<code>Office Rent</code>, <code>Salary</code>, <code>Sales A/c</code>"],
                ],
            },
            {
                "type": "table",
                "title": "6 Worked Practical Journal Entries (How Tally Thinks Behind the Scenes)",
                "headers": ["Business Transaction", "Debit (Dr) Account", "Credit (Cr) Account", "Voucher"],
                "rows": [
                    ["Started business with ₹5,00,000 Cash", "<code>Cash A/c</code> (Real - Comes in)", "<code>Capital A/c</code> (Personal - Giver)", "<code>F6 Receipt</code>"],
                    ["Paid Office Rent ₹15,000 via UPI", "<code>Office Rent</code> (Nominal - Expense)", "<code>HDFC Bank</code> (Personal - Giver)", "<code>F5 Payment</code>"],
                    ["Bought Laptop ₹45,000 from Dell", "<code>Laptop A/c</code> (Real - Comes in)", "<code>Dell India</code> (Personal - Giver)", "<code>F9 / F7</code>"],
                    ["Sold Goods ₹25,000 to Verma on Credit", "<code>Verma Traders</code> (Receiver)", "<code>Sales A/c</code> (Nominal - Income)", "<code>F8 Sales</code>"],
                    ["Deposited ₹20,000 Cash into Bank", "<code>HDFC Bank</code> (Receiver)", "<code>Cash A/c</code> (Real - Goes out)", "<code>F4 Contra</code>"],
                    ["Received Commission ₹8,000 in Bank", "<code>HDFC Bank</code> (Receiver)", "<code>Commission Recd</code> (Income)", "<code>F6 Receipt</code>"],
                ],
            },
            {
                "type": "callout",
                "title": "The Golden Accounting Equation",
                "text": "<b>Assets = Liabilities + Capital</b>. In Tally Prime, every single entry keeps this equation 100% balanced — if Debit ≠ Credit, Tally will never let you save the voucher!"
            },
            {
                "type": "dyk",
                "text": "Double-entry bookkeeping was documented in <b>1494 by Luca Pacioli</b> in Venice — the exact same Debit/Credit logic powers modern Tally Prime & SAP ERP systems today!"
            },
        ],
    },

    # PAGE 4: 28 PREDEFINED GROUPS
    {
        "page": 4,
        "kicker": "Page 04 · Chart of Accounts",
        "title": "All 28 Predefined Groups in Tally Prime",
        "subtitle": "Putting a ledger in the wrong group breaks your Balance Sheet & P&L. Keep this 15+13 map on your desk.",
        "cartoon": "tree",
        "blocks": [
            {
                "type": "two_tables",
                "left_title": "15 Primary Groups (9 BS + 6 P&L)",
                "left_headers": ["#", "Primary Group", "Report Side"],
                "left_rows": [
                    ["1", "<b>Capital Account</b>", "Balance Sheet (Liab)"],
                    ["2", "<b>Current Assets</b>", "Balance Sheet (Asset)"],
                    ["3", "<b>Current Liabilities</b>", "Balance Sheet (Liab)"],
                    ["4", "<b>Fixed Assets</b>", "Balance Sheet (Asset)"],
                    ["5", "<b>Investments</b>", "Balance Sheet (Asset)"],
                    ["6", "<b>Loans (Liability)</b>", "Balance Sheet (Liab)"],
                    ["7", "<b>Suspense A/c</b>", "Balance Sheet (Liab)"],
                    ["8", "<b>Misc. Expenses (Asset)</b>", "Balance Sheet (Asset)"],
                    ["9", "<b>Branch / Divisions</b>", "Balance Sheet (Liab)"],
                    ["10", "<b>Sales Accounts</b>", "P&L (Direct Income)"],
                    ["11", "<b>Purchase Accounts</b>", "P&L (Direct Expense)"],
                    ["12", "<b>Direct Incomes</b>", "P&L (Trading Cr)"],
                    ["13", "<b>Direct Expenses</b>", "P&L (Trading Dr)"],
                    ["14", "<b>Indirect Incomes</b>", "P&L (Net Profit Cr)"],
                    ["15", "<b>Indirect Expenses</b>", "P&L (Net Profit Dr)"],
                ],
                "right_title": "13 Sub-Groups & Parent Group",
                "right_headers": ["#", "Sub-Group", "Under Primary"],
                "right_rows": [
                    ["1", "<b>Reserves & Surplus</b>", "Capital Account"],
                    ["2", "<b>Bank Accounts</b>", "Current Assets"],
                    ["3", "<b>Cash-in-Hand</b>", "Current Assets"],
                    ["4", "<b>Stock-in-Hand</b>", "Current Assets"],
                    ["5", "<b>Sundry Debtors</b> (Clients)", "Current Assets"],
                    ["6", "<b>Deposits (Asset)</b>", "Current Assets"],
                    ["7", "<b>Loans & Advances</b>", "Current Assets"],
                    ["8", "<b>Duties & Taxes</b> (GST/TDS)", "Current Liabilities"],
                    ["9", "<b>Provisions</b>", "Current Liabilities"],
                    ["10", "<b>Sundry Creditors</b> (Vendors)", "Current Liabilities"],
                    ["11", "<b>Bank OD A/c</b>", "Loans (Liability)"],
                    ["12", "<b>Secured Loans</b>", "Loans (Liability)"],
                    ["13", "<b>Unsecured Loans</b>", "Loans (Liability)"],
                ],
            },
            {
                "type": "table",
                "title": "Common Ledger Grouping Mistakes Beginners Make",
                "headers": ["Ledger Name", "Wrong Group (Avoid)", "Correct Group ✔"],
                "rows": [
                    ["<code>CGST / SGST / IGST</code>", "Indirect Expenses", "<b>Duties & Taxes</b> (Current Liabilities)"],
                    ["<code>Furniture / Laptop</code> (office use)", "Purchase Accounts", "<b>Fixed Assets</b> (Balance Sheet)"],
                    ["<code>Wages / Factory Power</code>", "Indirect Expenses", "<b>Direct Expenses</b> (Affects Gross Profit!)"],
                ],
            },
            {
                "type": "dyk",
                "text": "Tally comes with <b>2 pre-created ledgers</b> out of the box: <code>Cash</code> (under Cash-in-Hand) and <code>Profit &amp; Loss A/c</code>. You never need to create those two manually!"
            },
        ],
    },

    # PAGE 5: 24 VOUCHERS, 35 PRO HOTKEYS & FREE PREVIEW FINALE
    {
        "page": 5,
        "kicker": "Page 05 · Speed & Shortcuts",
        "title": "24 Vouchers & Top Pro Hotkeys",
        "subtitle": "Mouse users take 30 minutes; keyboard shortcut pros finish the same work in 4 minutes.",
        "cartoon": "keyboard",
        "blocks": [
            {
                "type": "two_tables",
                "left_title": "Core Accounting & Inventory Vouchers",
                "left_headers": ["Key", "Voucher Type", "Used For"],
                "left_rows": [
                    ["<code>F4</code>", "<b>Contra</b>", "Cash ↔ Bank / Bank ↔ Bank"],
                    ["<code>F5</code>", "<b>Payment</b>", "Paying rent, salary, vendors"],
                    ["<code>F6</code>", "<b>Receipt</b>", "Receiving cash/UPI from clients"],
                    ["<code>F7</code>", "<b>Journal</b>", "Adjustments, TDS, depreciation"],
                    ["<code>F8</code>", "<b>Sales</b>", "GST Tax Invoice to customer"],
                    ["<code>F9</code>", "<b>Purchase</b>", "Vendor bill & stock entry"],
                    ["<code>Alt+F5</code>", "<b>Debit Note</b>", "Purchase Return to supplier"],
                    ["<code>Alt+F6</code>", "<b>Credit Note</b>", "Sales Return from customer"],
                    ["<code>F10</code>", "<b>Other Vouchers</b>", "Sales/Purchase Order, Memo"],
                ],
                "right_title": "Must-Know Tally Prime Speed Hotkeys",
                "right_headers": ["Shortcut", "Instant Action"],
                "right_rows": [
                    ["<code>Alt+G</code>", "<b>Go To</b> anything from any screen!"],
                    ["<code>Alt+C</code>", "Create Master (Ledger/Item) on the fly"],
                    ["<code>Ctrl+Enter</code>", "Alter Master directly from voucher"],
                    ["<code>Alt+2</code>", "Duplicate an existing voucher"],
                    ["<code>Alt+A</code>", "Add new voucher / Tax Analysis"],
                    ["<code>Alt+D</code>", "Delete selected voucher/master"],
                    ["<code>Alt+X</code>", "Cancel voucher (keeps number!)"],
                    ["<code>Ctrl+A</code>", "Accept & Save screen immediately"],
                    ["<code>Alt+E / P</code>", "Export (PDF/Excel) or Print Invoice"],
                ],
            },
            {
                "type": "table",
                "title": "All 24 Vouchers Quick Classification",
                "headers": ["Category", "Included Vouchers in Tally Prime"],
                "rows": [
                    ["<b>Accounting (10)</b>", "Contra, Payment, Receipt, Journal, Sales, Purchase, Debit Note, Credit Note, Memorandum, Reversing Journal"],
                    ["<b>Inventory (8)</b>", "Stock Journal, Physical Stock, Delivery Note, Receipt Note, Rejections In, Rejections Out, Material In, Material Out"],
                    ["<b>Order & Payroll (6)</b>", "Sales Order, Purchase Order, Attendance, Payroll, Job Work In Order, Job Work Out Order"],
                ],
            },
            {
                "type": "dyk",
                "text": "Pressing <code>Alt + G</code> (Go To) anywhere in Tally Prime lets you jump to GSTR-1, Balance Sheet, or Day Book <b>without closing your half-typed invoice</b> — and brings you right back!"
            },
        ],
    },

    # PAGE 6: COMPANY CREATION & F11 ESSENTIAL FEATURES
    {
        "page": 6,
        "kicker": "Page 06 · Company Setup",
        "title": "Company Creation & F11 Features",
        "subtitle": "Configure your financial year, state, GSTIN, and F11 toggles correctly on Day 1 to avoid tax errors later.",
        "cartoon": "gear",
        "blocks": [
            {
                "type": "flow",
                "title": "Company Setup Flow (Alt+K → Create)",
                "steps": [
                    ("Step 1", "Company & Address", "Legal Name on GST"),
                    ("Step 2", "State & Country", "Controls CGST vs IGST"),
                    ("Step 3", "FY & Books Date", "1-Apr-2026 to 31-Mar-27"),
                    ("Step 4", "F11 GST & Security", "Enter 15-Digit GSTIN"),
                ],
            },
            {
                "type": "table",
                "title": "F11 Features Checklist (Press F11 on Gateway of Tally)",
                "headers": ["Section", "Feature Toggle", "When to Set YES"],
                "rows": [
                    ["<b>Accounting</b>", "Maintain Accounts / Bill-wise Entry", "<b>YES</b> — tracks pending customer/vendor bills!"],
                    ["<b>Accounting</b>", "Enable Cost Centres", "<b>YES</b> — for branch/project-wise profit tracking"],
                    ["<b>Inventory</b>", "Maintain Inventory & Batches", "<b>YES</b> — for trading/pharma expiry & godowns"],
                    ["<b>Taxation</b>", "Enable GST (Goods & Services Tax)", "<b>YES</b> — enter State, Reg Type & 15-char GSTIN"],
                    ["<b>Taxation</b>", "Enable TDS (Tax Deducted at Source)", "<b>YES</b> — if company deducts 194C/194J/194I"],
                    ["<b>Payroll</b>", "Maintain Payroll", "<b>YES</b> — for salary slips, PF, ESI & attendance"],
                ],
            },
            {
                "type": "table",
                "title": "Company Menu Shortcuts (Alt+K)",
                "headers": ["Option", "Purpose", "Pro Tip"],
                "rows": [
                    ["<b>Alter</b>", "Change Address, Phone, GSTIN or FY", "Never change Books Beginning Date mid-year!"],
                    ["<b>Shut (Ctrl+F3)</b>", "Close active company cleanly", "Always shut before unplugging USB drive"],
                    ["<b>Select (Alt+F3)</b>", "Open another company side-by-side", "Press <code>F3</code> to switch between companies"],
                ],
            },
            {
                "type": "callout",
                "title": "Critical Rule: State Selection",
                "text": "If your Company State is <b>Gujarat</b> and Customer State is <b>Gujarat</b>, Tally auto-calculates <b>CGST + SGST</b>. If Customer State is <b>Maharashtra</b>, Tally auto-calculates <b>IGST</b>!"
            },
            {
                "type": "dyk",
                "text": "In India, the official Financial Year always runs from <b>1st April to 31st March</b>. You can press <code>Alt + F2</code> anytime to change your viewing period!"
            },
        ],
    },

    # PAGE 7: LEDGERS, COST CENTRES & OPENING BALANCES
    {
        "page": 7,
        "kicker": "Page 07 · Master Creation",
        "title": "Ledgers, Cost Centres & Opening Balances",
        "subtitle": "Clean masters = error-free GST returns. Learn Single vs Multi-Ledger creation and Bill-wise tracking.",
        "cartoon": "folder",
        "blocks": [
            {
                "type": "table",
                "title": "Essential Ledger Fields & GST Setup",
                "headers": ["Ledger Type", "Under Group", "Must-Check Settings"],
                "rows": [
                    ["<b>Customer (B2B)</b>", "Sundry Debtors", "Maintain Bill-by-Bill = <b>YES</b> · Set State & 15-char GSTIN"],
                    ["<b>Supplier (Vendor)</b>", "Sundry Creditors", "Maintain Bill-by-Bill = <b>YES</b> · Set PAN & GSTIN"],
                    ["<b>Local Sales @ 18%</b>", "Sales Accounts", "GST Applicable · Set HSN & 18% Taxable rate"],
                    ["<b>CGST / SGST / IGST</b>", "Duties & Taxes", "Type = <b>GST</b> · Tax Type = Central / State / Integrated"],
                    ["<b>HDFC Current A/c</b>", "Bank Accounts", "Enter A/c No, IFSC Code & Enable Cheque Printing"],
                ],
            },
            {
                "type": "table",
                "title": "Bill-Wise Reference Types (Tracks Who Owes Whom)",
                "headers": ["Reference Type", "When Tally Uses It", "Real Example"],
                "rows": [
                    ["<b>New Ref</b>", "Creating a fresh credit Sales or Purchase bill", "Invoice <code>INV-001</code> for ₹50,000"],
                    ["<b>Agst Ref</b>", "Receiving/Paying money against an old pending bill", "Clearing <code>INV-001</code> via Receipt"],
                    ["<b>Advance</b>", "Receiving advance before raising final invoice", "Token advance ₹10,000 received"],
                    ["<b>On Account</b>", "Lump-sum payment without picking specific bill", "General round-figure payment"],
                ],
            },
            {
                "type": "table",
                "title": "Cost Centres Example (Track Branch/Department Profit)",
                "headers": ["Expense Ledger", "Total Paid", "Palanpur Branch (60%)", "Ahmedabad Branch (40%)"],
                "rows": [
                    ["<code>Office Rent</code>", "₹50,000", "₹30,000", "₹20,000"],
                    ["<code>Staff Salary</code>", "₹1,00,000", "₹60,000", "₹40,000"],
                ],
            },
            {
                "type": "callout",
                "title": "Multi-Create Shortcut (Chart of Accounts → Alt+H)",
                "text": "Need to create 20 expense ledgers fast? Go to <b>Chart of Accounts → Ledgers → Alt+H (Multi-Create)</b> to enter all 20 in one spreadsheet-like screen!"
            },
            {
                "type": "dyk",
                "text": "When migrating mid-year, always check <b>Difference in Opening Balances</b> at the bottom of the Ledger screen — it should be <b>Zero</b> once all Assets & Liabilities are entered!"
            },
        ],
    },

    # PAGE 8: INVENTORY MASTERY
    {
        "page": 8,
        "kicker": "Page 08 · Stock & Inventory",
        "title": "Inventory Mastery: Units, Godowns & Stock",
        "subtitle": "Track exact stock quantity, godown locations, batch expiry, and HSN codes without losing a single item.",
        "cartoon": "box",
        "blocks": [
            {
                "type": "flow",
                "title": "Inventory Creation Order (Follow This Exact Sequence!)",
                "steps": [
                    ("1. Stock Group", "Electronics / Pharma", "Category"),
                    ("2. Unit (UQC)", "Nos, Pcs, Kg, Box", "GST UQC Code"),
                    ("3. Godown", "Main / Surat Store", "Storage Place"),
                    ("4. Stock Item", "HP Laptop i5", "HSN + GST %"),
                ],
            },
            {
                "type": "table",
                "title": "Simple vs Compound Units & Valuation Methods",
                "headers": ["Concept", "How It Works in Tally Prime", "Example"],
                "rows": [
                    ["<b>Simple Unit</b>", "Single unit with GST UQC mapping", "<code>Pcs</code> (Pieces), <code>Kg</code> (Kilograms)"],
                    ["<b>Compound Unit</b>", "Conversion between two simple units", "<code>1 Box = 12 Pcs</code> (Buy Box, Sell Pcs!)"],
                    ["<b>FIFO Valuation</b>", "First-In First-Out (older stock sold first)", "Best for groceries, FMCG, electronics"],
                    ["<b>Avg. Cost</b>", "Weighted average of all purchase rates", "Default Tally valuation for general trade"],
                    ["<b>Batch & Expiry</b>", "Tracks Mfg Date, Batch No & Expiry Date", "Mandatory for Medical / Pharma stores"],
                ],
            },
            {
                "type": "table",
                "title": "Key Inventory Reports & Shortcuts",
                "headers": ["Report", "Shortcut / Path", "What It Shows"],
                "rows": [
                    ["<b>Stock Summary</b>", "Press <code>S</code> from Gateway", "Closing Qty, Rate & Stock Value"],
                    ["<b>Godown Summary</b>", "Display → Statements of Inventory", "Stock split across multiple warehouses"],
                    ["<b>Reorder Level</b>", "Alter Stock Item → F12", "Alerts when stock drops below min qty"],
                    ["<b>Negative Stock</b>", "Stock Summary → <code>F12</code>", "Alerts if you billed items before buying!"],
                ],
            },
            {
                "type": "dyk",
                "text": "Always map Tally's Unit to an official <b>GST UQC (Unique Quantity Code)</b> like <code>NOS-NUMBERS</code> or <code>KGS-KILOGRAMS</code> — otherwise your GSTR-1 HSN Summary will show an error!"
            },
        ],
    },

    # PAGE 9: PURCHASE-TO-PAY & ORDER-TO-CASH CYCLES
    {
        "page": 9,
        "kicker": "Page 09 · Business Cycles",
        "title": "Purchase-to-Pay & Order-to-Cash Cycles",
        "subtitle": "How real companies track orders, challans, invoices, and payments end-to-end inside Tally Prime.",
        "cartoon": "truck",
        "blocks": [
            {
                "type": "flow",
                "title": "Order-to-Cash (Sales Cycle — Revenue Flow)",
                "steps": [
                    ("1. Sales Order", "Customer PO", "No stock effect"),
                    ("2. Delivery Note", "Alt+F8 Challan", "Reduces Stock"),
                    ("3. Sales Invoice", "F8 Tax Bill", "Books Revenue + GST"),
                    ("4. Receipt", "F6 Payment In", "Clears Receivable"),
                ],
            },
            {
                "type": "flow",
                "title": "Purchase-to-Pay (Buying Cycle — Vendor Flow)",
                "steps": [
                    ("1. Purchase Order", "Ctrl+F9 Order", "Sent to Vendor"),
                    ("2. Receipt Note", "Alt+F9 GRN", "Adds Stock"),
                    ("3. Purchase Bill", "F9 Vendor Bill", "Books ITC + Payable"),
                    ("4. Payment", "F5 Bank/UPI", "Clears Payable"),
                ],
            },
            {
                "type": "table",
                "title": "Order, Challan & Invoice Comparison",
                "headers": ["Voucher", "Effect on Stock", "Effect on Books", "Shortcut"],
                "rows": [
                    ["<b>Purchase / Sales Order</b>", "No (Pending Order)", "No", "<code>F10</code> → Orders"],
                    ["<b>Receipt / Delivery Note</b>", "<b>Yes</b> (Goods In/Out)", "Pending Bill", "<code>Alt+F9</code> / <code>Alt+F8</code>"],
                    ["<b>Purchase / Sales Invoice</b>", "Yes (if no Note)", "<b>Yes (Final)</b>", "<code>F9</code> / <code>F8</code>"],
                    ["<b>Rejections In / Out</b>", "Reverses Challan Qty", "No", "<code>Ctrl+F6</code> / <code>Ctrl+F5</code>"],
                ],
            },
            {
                "type": "callout",
                "title": "How to Check Pending Orders",
                "text": "Go to <b>Display More Reports → Statements of Inventory → Sales/Purchase Order Outstandings</b> to see every undelivered order and overdue customer PO!"
            },
            {
                "type": "dyk",
                "text": "Using <b>Tracking Numbers</b> on Delivery Notes (Challan) automatically pulls all item quantities into your final <code>F8</code> Sales Invoice — zero double-typing!"
            },
        ],
    },

    # PAGE 10: MODERN GST SLABS & TAX CALCULATION
    {
        "page": 10,
        "kicker": "Page 10 · GST Mastery",
        "title": "Modern GST Slabs & Tax Calculation",
        "subtitle": "Clean CGST, SGST, IGST & Cess rules with real worked invoice math and HSN rules for Indian accountants.",
        "cartoon": "percent",
        "blocks": [
            {
                "type": "table",
                "title": "Current Indian GST Rate Structure",
                "headers": ["GST Slab", "Type of Goods / Services", "Real Examples"],
                "rows": [
                    ["<b>0% (Exempt)</b>", "Essential daily food & education", "Unpackaged grains, milk, fresh vegetables, books"],
                    ["<b>5%</b>", "Mass consumption & essentials", "Packaged foods, economy rail/air, coal, basic apparel"],
                    ["<b>18% (Standard)</b>", "Most goods, IT, B2B & corporate services", "Laptops, software, consulting, electronics, restaurants"],
                    ["<b>40% (Sin/Luxury)</b>", "Luxury & demerit goods (+ Cess)", "Luxury cars, tobacco, aerated/caffeinated drinks"],
                ],
            },
            {
                "type": "table",
                "title": "Intra-State vs Inter-State GST (Example: ₹10,000 Taxable Value @ 18%)",
                "headers": ["Transaction Type", "Company → Customer", "Tax Split on Invoice", "Total Bill"],
                "rows": [
                    ["<b>Intra-State</b> (Local)", "Gujarat → Gujarat", "<b>CGST 9%</b> (₹900) + <b>SGST 9%</b> (₹900)", "<b>₹11,800</b>"],
                    ["<b>Inter-State</b> (Outside)", "Gujarat → Maharashtra", "<b>IGST 18%</b> (₹1,800)", "<b>₹11,800</b>"],
                ],
            },
            {
                "type": "table",
                "title": "Mandatory HSN / SAC Digit Rules on Invoices",
                "headers": ["Annual Turnover (Previous FY)", "Minimum HSN Digits Required", "Applies To"],
                "rows": [
                    ["<b>Up to ₹5 Crore</b>", "<b>4 Digits</b> (B2B mandatory)", "Small & Medium Businesses"],
                    ["<b>More than ₹5 Crore</b>", "<b>6 Digits</b> (B2B & B2C mandatory)", "Large Traders & Manufacturers"],
                ],
            },
            {
                "type": "callout",
                "title": "Verify Tax Before Saving (Alt+A → Alt+F1)",
                "text": "Inside any Sales or Purchase voucher, press <code>Alt + A</code> (GST Tax Analysis) and <code>Alt + F1</code> (Detailed) to see exact HSN-wise CGST/SGST/IGST breakdown before saving!"
            },
            {
                "type": "dyk",
                "text": "<b>GSTIN Anatomy (15 Characters):</b> First 2 digits = State Code (<code>24</code> Gujarat, <code>27</code> Maharashtra), next 10 = PAN, 13th = Entity count, 14th = <code>Z</code>, 15th = Checksum!"
            },
        ],
    },

    # PAGE 11: E-WAY BILL & E-INVOICE
    {
        "page": 11,
        "kicker": "Page 11 · Digital GST Compliance",
        "title": "E-Way Bill & E-Invoicing in Tally Prime",
        "subtitle": "Generate IRN, signed QR codes, and E-Way Bills directly from Tally Prime in 1 click without portal re-entry.",
        "cartoon": "qr",
        "blocks": [
            {
                "type": "table",
                "title": "E-Way Bill vs E-Invoice (Side-by-Side Comparison)",
                "headers": ["Rule", "E-Way Bill (Goods Movement)", "E-Invoice (B2B Tax Reporting)"],
                "rows": [
                    ["<b>Mandatory Limit</b>", "Consignment value <b>&gt; ₹50,000</b> (incl. GST)", "Aggregate Turnover <b>&gt; ₹5 Crore</b>"],
                    ["<b>Applies To</b>", "Movement of physical goods (B2B/B2C)", "B2B Invoices, Credit/Debit Notes, Exports"],
                    ["<b>Output Generated</b>", "12-digit <b>EWB Number</b> + Part A &amp; Part B", "64-char <b>IRN</b> + Signed QR Code on bill"],
                    ["<b>Validity Rule</b>", "1 day per <b>200 km</b> (regular cargo)", "Must be reported on IRP portal promptly"],
                    ["<b>Tally Shortcut</b>", "<code>Alt+Z</code> (Exchange) → Send for E-Way Bill", "<code>Alt+Z</code> (Exchange) → Send for e-Invoicing"],
                ],
            },
            {
                "type": "flow",
                "title": "1-Click E-Invoice Flow Inside Tally Prime",
                "steps": [
                    ("1. Save F8 Bill", "Verify HSN & Party GSTIN", "Zero missing fields"),
                    ("2. Alt+Z Send", "API Login to IRP", "Direct from Tally"),
                    ("3. IRN + QR", "Auto-saved in Voucher", "Tamper-proof"),
                    ("4. Print Invoice", "QR + EWB printed", "Audit ready!"),
                ],
            },
            {
                "type": "table",
                "title": "Part A vs Part B of an E-Way Bill",
                "headers": ["Part", "Details Filled", "Who Can Fill It?"],
                "rows": [
                    ["<b>Part A</b>", "GSTIN of Supplier &amp; Recipient, Invoice No, Value, HSN", "Supplier / Buyer (auto from Tally!)"],
                    ["<b>Part B</b>", "Vehicle Number / Transporter ID / Mode (Road/Rail/Air)", "Supplier or Transporter before dispatch"],
                ],
            },
            {
                "type": "callout",
                "title": "24-Hour Cancellation Window",
                "text": "Made a typo in an E-Invoice or E-Way Bill? You can cancel it on the IRP/EWB portal within <b>24 hours</b> of generation. After 24 hours, only a Credit Note can reverse it!"
            },
            {
                "type": "image",
                "title": "Sample Rule 46 GST Tax Invoice (Supplier, Buyer, HSN, CGST + SGST)",
                "key": "gst_invoice",
                "height": "175px",
            },
            {
                "type": "dyk",
                "text": "An E-Invoice without a valid <b>IRN (Invoice Reference Number)</b> is legally invalid if your turnover crosses ₹5 Cr — and the buyer <b>cannot claim Input Tax Credit (ITC)</b> on it!"
            },
        ],
    },

    # PAGE 12: TDS & FORM 26Q MATRIX
    {
        "page": 12,
        "kicker": "Page 12 · Direct Tax (TDS)",
        "title": "TDS Deduction & Form 26Q Matrix",
        "subtitle": "Deduct TDS accurately on contractor, professional, rent, and commission bills directly in Tally.",
        "cartoon": "calc",
        "blocks": [
            {
                "type": "table",
                "title": "Top TDS Sections Every Accountant Must Memorize",
                "headers": ["Section", "Nature of Payment", "TDS Rate (Ind / Co)", "Threshold Limit"],
                "rows": [
                    ["<b>194C</b>", "Contractors / Transport / Printing", "<b>1%</b> (Ind/HUF) · <b>2%</b> (Co)", "₹30,000 single / ₹1,00,000 yr"],
                    ["<b>194J</b>", "Professional Fees (CA, IT, Legal)", "<b>10%</b> (Tech: <b>2%</b>)", "₹30,000 / ₹50,000*"],
                    ["<b>194H</b>", "Commission or Brokerage", "<b>2%</b> (reduced from 5%)", "₹15,000 / ₹20,000*"],
                    ["<b>194I</b>", "Rent (Land/Building vs Machinery)", "<b>10%</b> (Bldg) · <b>2%</b> (Mach)", "₹2,40,000 yr / ₹50,000 pm*"],
                    ["<b>194Q</b>", "Purchase of Goods (&gt; ₹50L)", "<b>0.1%</b> on excess", "₹50,00,000 per seller"],
                ],
            },
            {
                "type": "table",
                "title": "Practical TDS Journal Example (₹1,00,000 CA Audit Fee @ 10% u/s 194J)",
                "headers": ["Dr / Cr", "Ledger Account", "Amount (₹)", "Accounting Effect"],
                "rows": [
                    ["<b>Dr</b>", "Audit &amp; Professional Fees (Indirect Exp)", "1,00,000", "Full expense booked"],
                    ["<b>Cr</b>", "TDS on Professional Fees (Duties &amp; Taxes)", "10,000", "Payable to Govt by 7th"],
                    ["<b>Cr</b>", "Sharma &amp; Associates (Sundry Creditor)", "90,000", "Net payable to CA"],
                ],
            },
            {
                "type": "table",
                "title": "Quarterly TDS Return Due Dates (Form 26Q — Non-Salary)",
                "headers": ["Quarter", "Period", "Return Due Date", "Form Issued"],
                "rows": [
                    ["<b>Q1 / Q2</b>", "Apr–Jun / Jul–Sep", "<b>31st July</b> / <b>31st Oct</b>", "Form 16A (within 15 days)"],
                    ["<b>Q3 / Q4</b>", "Oct–Dec / Jan–Mar", "<b>31st Jan</b> / <b>31st May</b>", "Form 16A (within 15 days)"],
                ],
            },
            {
                "type": "dyk",
                "text": "If a vendor fails to provide a valid <b>PAN Number</b>, Section 206AA forces you to deduct TDS at a flat penalty rate of <b>20%</b>!"
            },
        ],
    },

    # PAGE 13: ITC SET-OFF ORDER & REVERSE CHARGE (RCM)
    {
        "page": 13,
        "kicker": "Page 13 · GST Optimization",
        "title": "ITC Set-Off Rules & Reverse Charge (RCM)",
        "subtitle": "Pay minimum cash GST legally by using the exact Government-mandated Input Tax Credit set-off order.",
        "cartoon": "arrows",
        "blocks": [
            {
                "type": "table",
                "title": "Mandatory GST Input Tax Credit (ITC) Set-Off Order",
                "headers": ["Available ITC", "Step 1: Pay First", "Step 2: Pay Next", "Strict Restriction (Never Cross!)"],
                "rows": [
                    ["<b>IGST Credit</b>", "IGST Output", "CGST or SGST (any order)", "Must exhaust IGST credit first!"],
                    ["<b>CGST Credit</b>", "CGST Output", "IGST Output", "<span style='color:#dc2626;font-weight:bold;'>Cannot pay SGST!</span>"],
                    ["<b>SGST Credit</b>", "SGST Output", "IGST Output", "<span style='color:#dc2626;font-weight:bold;'>Cannot pay CGST!</span>"],
                ],
            },
            {
                "type": "table",
                "title": "Worked ITC Set-Off Example (Output: IGST ₹10k, CGST ₹15k, SGST ₹15k)",
                "headers": ["Tax Head", "Output Tax", "ITC Available (IGST ₹20k, CGST ₹8k, SGST ₹8k)", "Net Cash Payable"],
                "rows": [
                    ["<b>IGST</b>", "₹10,000", "₹10,000 from IGST ITC (₹10k left)", "<b>₹0</b>"],
                    ["<b>CGST</b>", "₹15,000", "₹5,000 IGST + ₹8,000 CGST ITC", "<b>₹2,000</b>"],
                    ["<b>SGST</b>", "₹15,000", "₹5,000 IGST + ₹8,000 SGST ITC", "<b>₹2,000</b>"],
                ],
            },
            {
                "type": "table",
                "title": "Reverse Charge Mechanism (RCM) — When Buyer Pays GST",
                "headers": ["Common RCM Service", "Who Pays GST?", "Tally Entry Tip"],
                "rows": [
                    ["<b>GTA (Goods Transport Agency)</b>", "Buyer pays 5% GST", "Set <i>Is Reverse Charge Applicable = YES</i>"],
                    ["<b>Advocate / Legal Services</b>", "Business client pays 18%", "Book liability via <code>F7</code> Journal"],
                    ["<b>Import of Services</b>", "Indian importer pays 18% IGST", "Pay via Cash Ledger, then claim ITC"],
                ],
            },
            {
                "type": "callout",
                "title": "Blocked ITC (Section 17(5)) — Never Claim Credit On:",
                "text": "Personal food &amp; catering, club memberships, employee health insurance (unless mandatory), and motor vehicles (&le;13 seats) used for non-resale!"
            },
            {
                "type": "dyk",
                "text": "Even if you have ₹1,00,000 ITC lying in your Electronic Credit Ledger, <b>RCM tax must always be paid in Cash</b> via challan first — only after paying can you claim it as ITC!"
            },
        ],
    },

    # PAGE 14: CHEQUE & BANK RECONCILIATION (BRS)
    {
        "page": 14,
        "kicker": "Page 14 · Banking & Cash",
        "title": "Cheque & Bank Reconciliation (BRS) Mastery",
        "subtitle": "Match your Tally Bank Book with your real Bank Statement in minutes using Auto-BRS.",
        "cartoon": "bank",
        "blocks": [
            {
                "type": "flow",
                "title": "How BRS Works (Gateway → Banking → Bank Reconciliation)",
                "steps": [
                    ("1. Enter Books", "F5 / F6 in Tally", "Records Cheque Date"),
                    ("2. Get Statement", "Download Excel/CSV", "From NetBanking"),
                    ("3. Match Dates", "Enter Bank Date", "Clears pending chq"),
                    ("4. Tally = Bank", "Zero Difference!", "Audit ready"),
                ],
            },
            {
                "type": "table",
                "title": "Why Tally Bank Balance Differs from Bank Passbook",
                "headers": ["Reason", "In Tally Books", "In Real Bank", "BRS Action"],
                "rows": [
                    ["Cheque Issued, Not Presented", "Deducted on Day 1", "Not deducted yet", "Leave <b>Bank Date blank</b>"],
                    ["Cheque Deposited, Not Cleared", "Added on Day 1", "Takes 1–2 days", "Enter clearance date later"],
                    ["Bank Charges / SMS Fee", "Missing in Tally", "Already deducted", "Pass <code>F5</code> Bank Charges"],
                    ["Direct NEFT / UPI Receipt", "Missing in Tally", "Already credited", "Pass <code>F6</code> Receipt entry"],
                    ["Cheque Bounced / Dishonoured", "Shown as Paid/Recd", "Reversed by Bank", "Pass reverse entry + Bank Fee"],
                ],
            },
            {
                "type": "table",
                "title": "Cheque Printing & Post-Dated (PDC) Shortcuts",
                "headers": ["Banking Feature", "Tally Path / Shortcut", "Benefit"],
                "rows": [
                    ["<b>Auto-BRS Import</b>", "Banking → BRS → <code>Alt+O</code>", "Auto-matches 90% UTR &amp; Cheque numbers!"],
                    ["<b>Cheque Printing</b>", "Banking → Cheque Printing", "Prints payee name, date &amp; amount cleanly"],
                    ["<b>Post-Dated (Ctrl+T)</b>", "Press <code>Ctrl+T</code> in F5/F6", "Tracks future PDCs without changing balance"],
                ],
            },
            {
                "type": "image",
                "title": "Sample A/c Payee Bank Cheque (IFSC, Date, Payee, Amount & MICR Code)",
                "key": "cheque",
                "height": "175px",
            },
            {
                "type": "dyk",
                "text": "In India, a cheque is valid for exactly <b>3 months</b> from the date written on it. Unreconciled stale cheques older than 3 months must be reversed via a Journal/Receipt entry!"
            },
        ],
    },

    # PAGE 15: DEBIT NOTE, CREDIT NOTE & GST ADJUSTMENTS
    {
        "page": 15,
        "kicker": "Page 15 · Returns & Corrections",
        "title": "Debit Note, Credit Note & GST Adjustments",
        "subtitle": "Never delete an old GST invoice after filing GSTR-1! Use Credit/Debit Notes the legal way.",
        "cartoon": "return",
        "blocks": [
            {
                "type": "table",
                "title": "Credit Note vs Debit Note (Zero Confusion Table)",
                "headers": ["Feature", "Credit Note (Alt+F6)", "Debit Note (Alt+F5)"],
                "rows": [
                    ["<b>Who Issues It?</b>", "<b>Seller</b> issues to Buyer", "<b>Buyer</b> issues to Seller"],
                    ["<b>When Used?</b>", "Sales Return, Post-sale Discount, Overcharged", "Purchase Return, Short Supply, Rate Diff"],
                    ["<b>GST Effect</b>", "<b>Reduces</b> Seller's Output GST Liability", "<b>Reduces</b> Buyer's Input Tax Credit (ITC)"],
                    ["<b>Original Invoice</b>", "Must link Original Invoice No &amp; Date", "Must link Original Vendor Bill No &amp; Date"],
                ],
            },
            {
                "type": "table",
                "title": "4 Essential Month-End & Year-End Journal Entries (F7)",
                "headers": ["Adjustment Type", "Debit (Dr)", "Credit (Cr)"],
                "rows": [
                    ["<b>GST Output Set-off</b> (Month End)", "Output CGST / SGST / IGST", "Input IGST / CGST / SGST"],
                    ["<b>Bad Debts Written Off</b>", "Bad Debts A/c (Indirect Exp)", "Customer Name (Sundry Debtor)"],
                    ["<b>Depreciation</b> (Year End)", "Depreciation A/c (Indirect Exp)", "Fixed Asset (Laptop / Car)"],
                    ["<b>Outstanding Expense</b> (March 31)", "Salary / Electricity Expense", "Salary / Electricity Payable"],
                ],
            },
            {
                "type": "callout",
                "title": "Time Limit for Issuing GST Credit Notes",
                "text": "Under GST law, Credit Notes for a Financial Year can only be issued &amp; declared in GSTR-1 up to <b>30th November</b> of the next Financial Year!"
            },
            {
                "type": "dyk",
                "text": "Never pass a <b>Sales Return</b> inside a Payment or Journal voucher — using <code>Alt + F6</code> (Credit Note) automatically updates both your <b>Stock-in-Hand</b> and <b>GSTR-1 Table 9B</b>!"
            },
        ],
    },

    # PAGE 16: PAYROLL, PF, ESI & ATTENDANCE
    {
        "page": 16,
        "kicker": "Page 16 · HR & Payroll",
        "title": "Payroll, Attendance, PF & ESI in Tally Prime",
        "subtitle": "Generate automated monthly payslips, PF/ESI statutory deductions, and bank salary advice sheets.",
        "cartoon": "people",
        "blocks": [
            {
                "type": "flow",
                "title": "4-Step Monthly Payroll Cycle",
                "steps": [
                    ("1. Employees", "Name, Dept, PAN, UAN", "Create Masters"),
                    ("2. Pay Heads", "Basic, HRA, PF, PT", "Formula Setup"),
                    ("3. Attendance", "Present / Leave / OT", "Ctrl+F5 Entry"),
                    ("4. Auto Payroll", "Ctrl+F4 Auto-Fill", "Payslip Ready!"),
                ],
            },
            {
                "type": "table",
                "title": "Standard Indian Statutory Payroll Deductions",
                "headers": ["Component", "Employee Share", "Employer Share", "Applicability Limit"],
                "rows": [
                    ["<b>EPF (Provident Fund)</b>", "<b>12%</b> of Basic + DA", "<b>12%</b> (3.67% EPF + 8.33% EPS)", "20+ employees (Basic &le; ₹15k)"],
                    ["<b>ESIC (Health Ins.)</b>", "<b>0.75%</b> of Gross", "<b>3.25%</b> of Gross", "10+ employees (Gross &le; ₹21k)"],
                    ["<b>Professional Tax (PT)</b>", "Slab-based (₹0–₹200/mo)", "Nil", "State-specific (GJ/MH/KA)"],
                    ["<b>TDS on Salary (192)</b>", "As per Income Tax Slab", "Nil", "Above taxable exemption limit"],
                ],
            },
            {
                "type": "table",
                "title": "Worked Monthly Payslip Example (Basic ₹20,000 + HRA ₹8,000)",
                "headers": ["Earnings", "Amount (₹)", "Deductions", "Amount (₹)"],
                "rows": [
                    ["Basic Salary + DA", "20,000", "Employee EPF (12% on ₹15k cap)", "1,800"],
                    ["House Rent Allowance (HRA)", "8,000", "Professional Tax (PT)", "200"],
                    ["<b>Gross Salary</b>", "<b>28,000</b>", "<b>Net Take-Home Pay</b>", "<b>26,000</b>"],
                ],
            },
            {
                "type": "dyk",
                "text": "From Tally Prime's <b>Payroll Reports → Pay Slip → Multi-Pay Slip</b>, you can email password-protected PDF salary slips to 100 employees in one batch!"
            },
        ],
    },

    # PAGE 17: SECURITY CONTROL, TALLYVAULT & AUTO BACKUP
    {
        "page": 17,
        "kicker": "Page 17 · Data Protection",
        "title": "Security Control, TallyVault & Auto Backup",
        "subtitle": "Protect company financial data from accidental deletion, staff snooping, and hard-disk crashes.",
        "cartoon": "shield",
        "blocks": [
            {
                "type": "table",
                "title": "Tally Security Levels & TallyVault Comparison",
                "headers": ["Feature", "Security Control (Users)", "TallyVault Password (Alt+K)"],
                "rows": [
                    ["<b>What It Does</b>", "Role-based access (Owner vs Data Entry)", "<b>AES-256 Encrypts</b> the entire company folder!"],
                    ["<b>Company Name</b>", "Visible on Select Company list", "Hidden as <code>*****</code> until password entered"],
                    ["<b>If Forgotten?</b>", "Recoverable via Owner Admin ID", "<span style='color:#dc2626;font-weight:bold;'>100% Unrecoverable!</span>"],
                    ["<b>Best Use</b>", "Restricting staff from altering old bills", "Protecting confidential CA / Director books"],
                ],
            },
            {
                "type": "table",
                "title": "User Role Permissions Matrix (Example)",
                "headers": ["User Role", "Allowed Actions", "Blocked Actions (Safe Control)"],
                "rows": [
                    ["<b>Data Entry Operator</b>", "Create Sales/Purchase/Receipt today", "Cannot view P&amp;L, Balance Sheet, or Delete old bills"],
                    ["<b>Accounts Manager</b>", "View Reports, BRS, GSTR Exports", "Cannot alter locked prior-year audited entries"],
                    ["<b>Owner / CA Admin</b>", "Full control + Edit Log + Security", "Zero restrictions"],
                ],
            },
            {
                "type": "table",
                "title": "Backup, Restore & TallyPrime Edit Log (MCA Rule)",
                "headers": ["Task", "Shortcut / Menu", "Pro Best Practice"],
                "rows": [
                    ["<b>Manual Backup</b>", "<code>Alt+Y</code> (Data) → Backup", "Backup daily to Google Drive / External SSD"],
                    ["<b>Restore Data</b>", "<code>Alt+Y</code> (Data) → Restore", "Test restoring a backup once a month!"],
                    ["<b>Edit Log (Audit Trail)</b>", "Enable in F11 / Company", "Mandatory for Pvt Ltd companies (logs every edit!)"],
                ],
            },
            {
                "type": "dyk",
                "text": "Under <b>MCA Companies (Accounts) Rules</b>, every Private Limited company in India must use software with an <b>uneditable Audit Trail (Edit Log)</b> — TallyPrime Edit Log records who changed what and when!"
            },
        ],
    },

    # PAGE 18: READING BALANCE SHEET & P&L LIKE A CA
    {
        "page": 18,
        "kicker": "Page 18 · Financial Statements",
        "title": "Reading Balance Sheet & P&L Like a CA",
        "subtitle": "Press B for Balance Sheet, P for Profit & Loss — understand what every number tells the business owner.",
        "cartoon": "chart",
        "blocks": [
            {
                "type": "table",
                "title": "Balance Sheet (Press B) — Financial Snapshot on a Specific Date",
                "headers": ["Liabilities (Left Side — Sources of Funds)", "Assets (Right Side — Uses of Funds)"],
                "rows": [
                    ["<b>Capital Account:</b> Owner's invested money + Net Profit", "<b>Fixed Assets:</b> Land, Building, Machinery, Laptops"],
                    ["<b>Loans (Liability):</b> Bank Term Loans, Car Loan, OD", "<b>Investments:</b> Mutual Funds, FDs, Shares"],
                    ["<b>Current Liabilities:</b> Sundry Creditors, GST/TDS Payable", "<b>Current Assets:</b> Closing Stock, Debtors, Cash &amp; Bank"],
                ],
            },
            {
                "type": "table",
                "title": "Profit & Loss A/c (Press P) + Key Financial Ratios (Ratio Analysis)",
                "headers": ["Metric / Ratio", "Formula", "Healthy Benchmark"],
                "rows": [
                    ["<b>Gross Profit</b>", "Net Sales &minus; Direct Cost (Purchases + Direct Exp)", "Higher = better core margin"],
                    ["<b>Net Profit</b>", "Gross Profit + Indirect Income &minus; Indirect Exp", "True bottom-line earnings"],
                    ["<b>Current Ratio</b>", "Current Assets &divide; Current Liabilities", "<b>2 : 1</b> (Safe liquidity)"],
                    ["<b>Debt-Equity Ratio</b>", "Total Loans &divide; Capital Account", "<b>&lt; 1 : 1</b> (Low risk)"],
                    ["<b>Receivable Turnover</b>", "Credit Sales &divide; Avg. Sundry Debtors", "Lower days = fast cash collection!"],
                ],
            },
            {
                "type": "callout",
                "title": "Side-by-Side Comparison Trick (Alt+C)",
                "text": "Press <code>Alt + F1</code> (Detailed) on Balance Sheet or P&amp;L, then press <code>Alt + C</code> (New Column) to compare <b>Last Year vs Current Year</b> or <b>Q1 vs Q2</b> side-by-side!"
            },
            {
                "type": "image",
                "title": "Excel & Tally MIS Reconciliation Desk (Export Reports via Alt+E → Excel)",
                "key": "excel_bill",
                "height": "165px",
            },
            {
                "type": "dyk",
                "text": "Pressing <code>Alt + G</code> → <b>Ratio Analysis</b> gives you an instant CA-style dashboard showing Working Capital, Quick Ratio, Net Profit %, and Inventory Turnover!"
            },
        ],
    },

    # PAGE 19: GSTR-1, GSTR-3B & GSTR-2B RECONCILIATION
    {
        "page": 19,
        "kicker": "Page 19 · Monthly GST Returns",
        "title": "GSTR-1, GSTR-3B & GSTR-2B Reconciliation",
        "subtitle": "Zero GST notices! Match your Tally books with the GST Portal before clicking Submit every month.",
        "cartoon": "checklist",
        "blocks": [
            {
                "type": "table",
                "title": "Monthly GST Return Calendar (Regular Taxpayers)",
                "headers": ["Return", "What It Reports", "Due Date", "Tally Shortcut"],
                "rows": [
                    ["<b>GSTR-1</b>", "All Outward Sales (B2B, B2C, HSN, Docs)", "<b>11th</b> of next month", "<code>Alt+G</code> → GSTR-1"],
                    ["<b>GSTR-2B</b>", "Auto-drafted ITC from Vendors' GSTR-1", "<b>14th</b> of next month", "<code>Alt+G</code> → GSTR-2B Recon"],
                    ["<b>GSTR-3B</b>", "Summary Tax Payment (Output &minus; ITC)", "<b>20th</b> of next month", "<code>Alt+G</code> → GSTR-3B"],
                    ["<b>GSTR-9</b>", "Annual GST Reconciliation Return", "<b>31st Dec</b> next FY", "Annual GST Summary"],
                ],
            },
            {
                "type": "callout",
                "title": "Rule 36(4) Warning: No 2B = No ITC!",
                "text": "You can only claim Input Tax Credit (ITC) for purchase bills that appear in your <b>GSTR-2B</b>. If a supplier hasn't filed their GSTR-1, hold their GST payment until it reflects!"
            },
            {
                "type": "table",
                "title": "Fixing Tally GSTR-1 'Uncertain Transactions' (Zero Exceptions!)",
                "headers": ["Tally Error Message", "Exact 10-Second Fix"],
                "rows": [
                    ["<i>Mismatch due to tax amount modified</i>", "Open voucher → re-select GST ledger so auto-tax calculates"],
                    ["<i>HSN/SAC not specified</i>", "Set 6-digit / 8-digit HSN inside Stock Item or Sales Ledger"],
                    ["<i>Invalid / Missing Party GSTIN</i>", "Fix 15-char GSTIN in Party Ledger (or change Reg Type to Unregistered)"],
                ],
            },
            {
                "type": "dyk",
                "text": "In Tally Prime, you can export <b>GSTR-1 JSON</b> directly (`Alt+E` → E-Return) and upload it straight to <code>gst.gov.in</code> — no manual Excel utility needed!"
            },
        ],
    },

    # PAGE 20: YEAR-END CLOSING & AUDIT CHECKLIST
    {
        "page": 20,
        "kicker": "Page 20 · March 31 Closing",
        "title": "Year-End Closing & CA Audit Checklist",
        "subtitle": "Follow these 10 steps every March 31st before handing over Tally data to your Chartered Accountant.",
        "cartoon": "audit",
        "blocks": [
            {
                "type": "table",
                "title": "10-Point Year-End Closing Checklist (March 31)",
                "headers": ["#", "Audit Task", "How to Verify in Tally Prime"],
                "rows": [
                    ["1", "<b>Reconcile All Bank &amp; Cash Accounts</b>", "Ensure Cash never goes negative; BRS diff = 0"],
                    ["2", "<b>Match GSTR-1 &amp; 3B with Books</b>", "Annual Sales in P&amp;L must match 12 months GSTR-1"],
                    ["3", "<b>Match 26AS / AIS with TDS &amp; Sales</b>", "Verify all TDS receivables &amp; payables"],
                    ["4", "<b>Physical Stock Verification</b>", "Adjust shortage/excess via Physical Stock (<code>Ctrl+F7</code>)"],
                    ["5", "<b>Charge Fixed Asset Depreciation</b>", "Pass Income Tax / Companies Act depreciation <code>F7</code>"],
                    ["6", "<b>Book Year-End Provisions</b>", "March Salary, Audit Fee, Electricity payable in March"],
                    ["7", "<b>Verify Debtors &amp; Creditors Ageing</b>", "Confirm balances &gt; 180 days (GST ITC reversal check!)"],
                    ["8", "<b>Clear Suspense Account</b>", "Suspense A/c balance on Balance Sheet must be 0"],
                    ["9", "<b>Split Company Data (Alt+Y)</b>", "Split FY 2026–27 cleanly on 1st April"],
                    ["10", "<b>Take Final Locked Backup</b>", "Archive final audited ZIP to Cloud + SSD"],
                ],
            },
            {
                "type": "callout",
                "title": "How to Split Company Data Safely on 1st April",
                "text": "First run <b>Verify Company Data</b> (`Alt+Y` → Split → Verify Data) to fix zero errors, take a backup, and then Split from <b>1-Apr-2027</b>!"
            },
            {
                "type": "dyk",
                "text": "Under <b>GST Section 16(2)</b>, if you fail to pay a supplier within <b>180 days</b> of the invoice date, you must reverse the ITC claimed along with 18% interest!"
            },
        ],
    },

    # PAGE 21: TOP 12 REAL ACCOUNTANT MISTAKES & FIXES
    {
        "page": 21,
        "kicker": "Page 21 · Troubleshooting",
        "title": "Top 12 Real Accountant Mistakes & Fixes",
        "subtitle": "Avoid the exact real-world blunders that cause GST notices, wrong profits, and audit objections.",
        "cartoon": "wrench",
        "blocks": [
            {
                "type": "table",
                "title": "Real-World Tally Mistakes & Instant Solutions",
                "headers": ["#", "Common Blunder", "Impact on Books", "Instant Fix"],
                "rows": [
                    ["1", "Cash balance showing <b>Negative (Cr)</b>", "Illegal in Income Tax Act!", "Check missing <code>F6</code> Capital/Loan dates"],
                    ["2", "GST not calculating on Invoice", "Wrong tax liability", "Check State match, HSN &amp; Party Reg Type"],
                    ["3", "Recording Asset purchase in <code>F9</code> Expense", "Understates Profit &amp; Assets", "Group Asset under <b>Fixed Assets</b>"],
                    ["4", "Ignoring <b>Uncertain Transactions</b>", "Missing bills in GSTR-1", "Clear every red exception before JSON export"],
                    ["5", "Paying Vendor <b>On Account</b> always", "Bill-wise ageing breaks", "Always pick <code>Agst Ref</code> to close bills"],
                    ["6", "Selling stock before Purchase entry", "Negative Stock &amp; wrong GP", "Check voucher dates &amp; Purchase entries"],
                    ["7", "Skipping TDS on Contractor (&gt; ₹30k)", "30% expense disallowance!", "Enable TDS &amp; deduct 194C/194J"],
                    ["8", "Mixing Personal &amp; Business spends", "Audit query", "Post personal spends to <b>Drawings A/c</b>"],
                    ["9", "Never taking off-PC Backups", "Ransomware = total loss", "Daily Cloud backup via <code>Alt+Y</code>"],
                    ["10", "Deleting GST Invoice after filing", "Breaks serial numbering", "Use <code>Alt+X</code> Cancel or Credit Note!"],
                    ["11", "Claiming ITC without GSTR-2B match", "GST Demand + 18% Interest", "Reconcile GSTR-2B before filing 3B"],
                    ["12", "Using Cash for &gt; ₹10,000 expense", "Disallowed u/s 40A(3)!", "Always pay &gt; ₹10k via Bank/UPI/NEFT"],
                ],
            },
            {
                "type": "dyk",
                "text": "Pressing <code>Alt + X</code> cancels a voucher while preserving its invoice number for GST audit compliance, whereas <code>Alt + D</code> permanently erases the number!"
            },
        ],
    },

    # PAGE 22: TOP 10 INTERVIEW Q&A + AUTHOR + 4 QRS + WHATSAPP DESK
    {
        "page": 22,
        "kicker": "Page 22 · Interview Prep & Desk",
        "title": "Top 10 Tally Interview Q&A & Author Desk",
        "subtitle": "Crack any Accountant, GST Executive, or MIS interview with crisp, practical answers.",
        "cartoon": "trophy",
        "is_last": True,
        "blocks": [
            {
                "type": "qa_grid",
                "left": [
                    ("1. Contra (F4) vs Journal (F7)?", "F4 handles Cash↔Bank transfers; F7 handles non-cash adjustments like TDS &amp; Depreciation."),
                    ("2. Sundry Debtors vs Creditors?", "Debtors = Customers who owe us money (Asset); Creditors = Suppliers we must pay (Liability)."),
                    ("3. CGST+SGST vs IGST?", "Same-state sales use CGST+SGST; out-of-state sales use IGST."),
                    ("4. What is GSTR-2B?", "Auto-generated monthly ITC statement from suppliers' filed GSTR-1 returns."),
                    ("5. When is E-Way Bill mandatory?", "Movement of goods worth more than ₹50,000 (incl. GST)."),
                ],
                "right": [
                    ("6. What is BRS?", "Matching Tally Bank Book with Bank Passbook to spot uncleared cheques &amp; bank charges."),
                    ("7. Alt+D vs Alt+X?", "Alt+D deletes permanently; Alt+X cancels while preserving GST invoice serial number."),
                    ("8. What is RCM?", "Reverse Charge Mechanism — buyer pays GST directly to Govt (e.g., GTA transport)."),
                    ("9. TDS 194C vs 194J?", "194C = Contractors (1%/2%); 194J = Professional/Technical Fees (10%/2%)."),
                    ("10. How to jump anywhere fast?", "Press Alt+G (Go To) without losing your current voucher!"),
                ],
            },
        ],
    },
]

FREE_PAGE_5_CTA = {
    "title": "🎉 You Just Mastered Pages 1–5 (Free Preview)!",
    "subtitle": "17 More Power-Packed Pages Are Waiting Inside the Full 22-Page Edition (Only ₹22 — ₹1/Page!)",
    "bullets": [
        "Pages 6–11: Company Setup, Ledgers, Inventory, P2P/O2C, Modern GST & E-Invoice",
        "Pages 12–17: TDS (194C/194J), ITC Set-Off & RCM, BRS, Credit/Debit Notes, Payroll & Vault",
        "Pages 18–22: Balance Sheet & P&L, GSTR-2B Recon, March 31 Audit, Top Mistakes & Interview Q&A",
    ],
    "cta": "Unlock All 22 Pages for ₹22 → rtechlab.vercel.app/notes",
}
