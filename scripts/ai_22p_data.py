#!/usr/bin/env python3
"""
22-Page Dual-Style Data for AI Prompt Engineering & Generative AI (English, Hindi, Gujarati).
"""


def _cta(lang: str) -> dict:
    if lang == "hi":
        return {
            "type": "free_cta",
            "badge": "5-पेज फ्री प्रिव्यू पूरा हुआ",
            "headline": "पेज 1–5 पसंद आए? सिर्फ ₹22 में सभी 22 पेजेस अनलॉक करें!",
            "sub": "पेज 6–22 तुरंत पाएं: Chain-of-Thought, Few-Shot, System Prompts, RAG, Custom GPTs, Coding/Excel AI प्रॉम्प्ट्स, Image/Video AI व टॉप 10 AI इंटरव्यू Q&A।",
            "btn_text": "पूरे 22 पेजेस अनलॉक करें — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=ai&plan=cheatsheet&lang=hi",
        }
    if lang == "gu":
        return {
            "type": "free_cta",
            "badge": "5-પેજ ફ્રી પ્રિવ્યુ પૂર્ણ",
            "headline": "પેજ 1–5 ગમ્યા? માત્ર ₹22 માં બધા 22 પેજ અનલોક કરો!",
            "sub": "પેજ 6–22 તરત મેળવો: Chain-of-Thought, Few-Shot, System Prompts, RAG, Custom GPTs, Coding/Excel AI પ્રોમ્પ્ટ્સ, Image/Video AI અને ટોપ 10 AI ઇન્ટરવ્યુ Q&A.",
            "btn_text": "બધા 22 પેજ અનલોક કરો — ₹22 →",
            "url": "https://rtechlab.vercel.app/notes?book=ai&plan=cheatsheet&lang=gu",
        }
    return {
        "type": "free_cta",
        "badge": "5-PAGE FREE PREVIEW COMPLETE",
        "headline": "Enjoyed Pages 1–5? Unlock All 22 Pages for Just ₹22!",
        "sub": "Get Pages 6–22 instantly: Chain-of-Thought, Few-Shot, System Prompts, RAG, AI Agents, Coding & Excel Prompts, Image/Video AI & Top 10 AI Interview Q&A.",
        "btn_text": "Unlock Full 22 Pages — ₹22 →",
        "url": "https://rtechlab.vercel.app/notes?book=ai&plan=cheatsheet",
    }


def _pages_en() -> list:
    return [
        {"page": 1, "type": "cover", "title": "AI Prompt Engineering & GenAI"},
        {
            "page": 2,
            "kicker": "Page 02 · Complete Syllabus",
            "title": "Full 22-Page Index & Generative AI Roadmap",
            "subtitle": "22 Pages · ₹1 Per Page · Practical Prompting for ChatGPT, Claude, Gemini & AI Agents",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "two_tables",
                    "left_title": "Part 1: LLM Core & Prompt Frameworks (Pages 1–11)",
                    "left_headers": ["Page", "Topic Covered"],
                    "left_rows": [
                        ["01", "<b>Official Cover</b> — AI Prompt Engineering Edition"],
                        ["02", "<b>Full 22-Page Index</b> & AI Career Roadmap"],
                        ["03", "<b>How LLMs Work:</b> Tokens, Context Window & Temp"],
                        ["04", "<b>Top AI Models Compared:</b> GPT, Claude, Gemini, Llama"],
                        ["05", "<b>The 6-Part Master Prompt Formula</b> (Free Finale)"],
                        ["06", "<b>Zero-Shot vs Few-Shot</b> Prompting Examples"],
                        ["07", "<b>Chain-of-Thought (CoT)</b> & Tree-of-Thoughts"],
                        ["08", "<b>System Prompts, Personas</b> & Output Formatting (JSON)"],
                        ["09", "<b>Role-Based Prompts</b> for Students & Job Seekers"],
                        ["10", "<b>Excel, Data & SQL Prompts</b> That Save Hours"],
                        ["11", "<b>Coding & Debugging Prompts</b> (Python, JS, React)"],
                    ],
                    "right_title": "Part 2: RAG, Agents, Media & Ethics (Pages 12–22)",
                    "right_headers": ["Page", "Topic Covered"],
                    "right_rows": [
                        ["12", "<b>Content, SEO & YouTube</b> Script Prompts"],
                        ["13", "<b>Image AI Mastery:</b> Midjourney, Flux & Ideogram"],
                        ["14", "<b>Video, Voice & Avatar AI</b> Workflows"],
                        ["15", "<b>RAG (Retrieval-Augmented Generation)</b> Explained"],
                        ["16", "<b>AI Agents & Tool Calling</b> (n8n, Make, MCP)"],
                        ["17", "<b>Hallucination Control</b> & Fact-Checking Rules"],
                        ["18", "<b>LLM Parameters:</b> Temperature, Top-P, Seed"],
                        ["19", "<b>OpenAI / Gemini API</b> & Structured Outputs"],
                        ["20", "<b>AI Privacy, Copyright</b> & Enterprise Data Rules"],
                        ["21", "<b>Top 12 Prompting Mistakes</b> & Instant Fixes"],
                        ["22", "<b>Top 10 AI Interview Q&A</b> + Author & QR Desk"],
                    ],
                },
                {
                    "type": "flow",
                    "title": "4-Stage Generative AI Mastery Path",
                    "steps": [
                        ("1. Prompt Craft", "RTF & 6-Part Formula"),
                        ("2. Reasoning", "Few-Shot & CoT"),
                        ("3. Work & Code", "Excel, SQL & Python"),
                        ("4. Agents & RAG", "APIs, Vector DB & MCP"),
                    ],
                },
                {
                    "type": "table",
                    "title": "Career Roles Unlocked After Mastering These 22 Pages",
                    "headers": ["Job Role", "Daily AI Skills Used", "Avg. Starting CTC (India)"],
                    "rows": [
                        ["<b>AI Prompt Engineer</b>", "System prompts, Evals, JSON schemas, RAG", "₹5.0 – ₹10.0 LPA"],
                        ["<b>AI Automation Specialist</b>", "n8n/Make, LLM APIs, Agents, Notion/Sheets", "₹4.5 – ₹9.0 LPA"],
                        ["<b>AI-Enabled Analyst / Dev</b>", "Copilot, Cursor, SQL/Python generation", "₹6.0 – ₹14.0 LPA"],
                    ],
                },
            ],
        },
        {
            "page": 3,
            "kicker": "Page 03 · LLM Internals",
            "title": "How LLMs Work: Tokens, Context Window & Attention",
            "subtitle": "Understand why AI predicts the next token — and why context limits matter.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Core LLM Building Blocks Explained Simply",
                    "headers": ["Term", "Plain-English Meaning", "Practical Rule"],
                    "rows": [
                        ["<b>Token</b>", "Chunk of ~0.75 English words (4 chars)", "1,000 tokens ≈ 750 words (Input + Output both billed)"],
                        ["<b>Context Window</b>", "Short-term working memory of one chat", "128K–2M tokens; long chats lose middle details!"],
                        ["<b>Transformer</b>", "Neural architecture using Self-Attention", "Weighs relationships between all words in prompt"],
                        ["<b>System Prompt</b>", "Hidden top-level rules guiding the AI", "Sets tone, format, constraints &amp; refusal rules"],
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Lost in the Middle Phenomenon",
                    "text": "LLMs remember instructions at the <b>very start</b> and <b>very end</b> of long prompts best. Always put critical output rules at the end of your prompt!",
                },
            ],
        },
        {
            "page": 4,
            "kicker": "Page 04 · Model Landscape",
            "title": "Top AI Models Compared: GPT, Claude, Gemini & Llama",
            "subtitle": "Pick the right AI model for coding, long PDFs, reasoning, or local privacy.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Which AI Model Should You Use?",
                    "headers": ["Model Family", "Best Strength", "Ideal Use Case"],
                    "rows": [
                        ["<b>OpenAI GPT / o-series</b>", "All-rounder + deep math/code reasoning", "Complex logic, Voice mode, Custom GPTs"],
                        ["<b>Anthropic Claude</b>", "Cleanest code, natural writing, huge nuance", "Full-stack coding, legal/long doc analysis"],
                        ["<b>Google Gemini</b>", "Massive 1M–2M context + Workspace native", "Analyzing 500-page PDFs, video, Gmail/Docs"],
                        ["<b>Llama / DeepSeek / Qwen</b>", "Open-weights (run locally via Ollama)", "100% offline privacy &amp; zero API cost"],
                    ],
                },
            ],
        },
        {
            "page": 5,
            "kicker": "Page 05 · Master Formula (Free Finale)",
            "title": "The 6-Part Master Prompt Formula (RCCTOF)",
            "subtitle": "Turn vague 1-line prompts into 10x better, ready-to-use outputs every single time.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "The 6 Ingredients of a Pro Prompt",
                    "headers": ["#", "Element", "Example"],
                    "rows": [
                        ["1", "<b>Role (Persona)</b>", "\"Act as a Senior Indian Chartered Accountant...\""],
                        ["2", "<b>Context</b>", "\"I run a ₹40L turnover retail electronics shop in Gujarat...\""],
                        ["3", "<b>Clear Task</b>", "\"Create a monthly GST compliance &amp; GSTR-2B checklist...\""],
                        ["4", "<b>Tone &amp; Audience</b>", "\"Simple, actionable English for a junior accountant\""],
                        ["5", "<b>Output Format</b>", "\"Markdown table with Due Date, Form, and Action\""],
                        ["6", "<b>Constraints</b>", "\"Max 10 rows. Do NOT invent dates; mark uncertain items.\""],
                    ],
                },
                {"type": "free_cta"},
            ],
        },
        {
            "page": 6,
            "kicker": "Page 06 · Prompt Techniques",
            "title": "Zero-Shot vs One-Shot vs Few-Shot Prompting",
            "subtitle": "Show 2–3 examples inside your prompt to lock in exact tone, style, and structure.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Prompting Shot Comparison",
                    "headers": ["Technique", "Examples Given", "When to Use"],
                    "rows": [
                        ["<b>Zero-Shot</b>", "0 examples", "Simple summaries, translations, quick brainstorms"],
                        ["<b>One-Shot</b>", "1 example", "Formatting an email or invoice summary"],
                        ["<b>Few-Shot</b>", "2–5 examples", "Strict classification, sentiment, brand copywriting, JSON"],
                    ],
                },
                {
                    "type": "code_block",
                    "title": "Few-Shot Classification Template",
                    "lines": [
                        "Classify customer ticket as [BILLING, BUG, FEATURE].",
                        "Ticket: 'UPI deducted twice' -> BILLING",
                        "Ticket: 'Login button freezes' -> BUG",
                        "Ticket: 'Add Gujarati PDF' -> FEATURE",
                        "Ticket: 'Invoice PDF shows 404' ->",
                    ],
                },
            ],
        },
        {
            "page": 7,
            "kicker": "Page 07 · Reasoning",
            "title": "Chain-of-Thought (CoT) & Step-by-Step Reasoning",
            "subtitle": "Stop AI from rushing to wrong math or logic answers by forcing visible reasoning.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Advanced Reasoning Patterns",
                    "headers": ["Pattern", "Magic Trigger", "Why It Works"],
                    "rows": [
                        ["<b>Chain-of-Thought</b>", "\"Think step-by-step before answering\"", "Breaks complex math/code into verifiable sub-steps"],
                        ["<b>Self-Critique</b>", "\"Review your draft for 3 flaws, then fix\"", "Catches edge cases and weak arguments automatically"],
                        ["<b>Tree-of-Thoughts</b>", "\"Propose 3 distinct strategies, score each\"", "Explores multiple paths before committing"],
                    ],
                },
            ],
        },
        {
            "page": 8,
            "kicker": "Page 08 · Structured Outputs",
            "title": "System Prompts, Personas & JSON Formatting",
            "subtitle": "Force AI to return clean JSON, CSV, or Markdown tables with zero chatty filler.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Strict JSON Extraction Prompt",
                    "lines": [
                        "SYSTEM: You are a strict data extractor. Return ONLY valid JSON.",
                        "No markdown fences, no commentary.",
                        "Schema: {\"name\": string, \"amount_inr\": number, \"gst_pct\": number}",
                        "INPUT: 'Bill from Patel Traders for Rs 11,800 incl 18% GST'",
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Use XML Tags (<context>, <rules>) for Clarity",
                    "text": "Wrapping inputs in <code>&lt;document&gt;...&lt;/document&gt;</code> and <code>&lt;instructions&gt;...&lt;/instructions&gt;</code> prevents prompt injection and confusion!",
                },
            ],
        },
        {
            "page": 9,
            "kicker": "Page 09 · Career & Study",
            "title": "High-Impact Prompts for Students & Job Seekers",
            "subtitle": "ATS resume tailoring, mock interviews, and 80/20 exam study guides.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "Ready-to-Use Career & Study Prompts",
                    "headers": ["Goal", "Copy-Paste Prompt"],
                    "rows": [
                        ["<b>ATS Resume Match</b>", "\"Compare my resume to this JD. List missing keywords &amp; rewrite 3 bullets with metrics.\""],
                        ["<b>Mock Interviewer</b>", "\"Act as a strict hiring manager for [Role]. Ask 1 question at a time and grade my answer.\""],
                        ["<b>Feynman Study</b>", "\"Explain [Topic] like I'm 14 using a real Indian business analogy, then quiz me with 5 MCQs.\""],
                    ],
                },
            ],
        },
        {
            "page": 10,
            "kicker": "Page 10 · Excel & Data AI",
            "title": "Excel, SQL & Data Analysis Prompts That Save Hours",
            "subtitle": "Generate exact XLOOKUP, Power Query M-code, and SQL joins without memorizing syntax.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Data & MIS Prompt Templates",
                    "headers": ["Task", "Prompt Pattern"],
                    "rows": [
                        ["<b>Excel Formula</b>", "\"Write an Excel 365 XLOOKUP + IFERROR formula where Sheet1!A2 matches Sheet2!B:B and returns Col D.\""],
                        ["<b>SQL Query</b>", "\"Table orders(id, cust_id, amt, dt). Write PostgreSQL query for top 5 customers in last 30 days.\""],
                        ["<b>Data Cleaning</b>", "\"Write a Python pandas script to trim spaces, parse DD-MM-YYYY dates, and drop duplicate invoice_no.\""],
                    ],
                },
            ],
        },
        {
            "page": 11,
            "kicker": "Page 11 · Coding AI",
            "title": "Coding, Refactoring & Debugging with AI",
            "subtitle": "Ship clean, tested Python/React code 4x faster while avoiding security bugs.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "table",
                    "title": "Developer Prompt Playbook",
                    "headers": ["Workflow", "Prompt Instruction"],
                    "rows": [
                        ["<b>Bug Triage</b>", "\"Here is the stack trace and function. Explain the root cause in 2 lines and provide minimal diff.\""],
                        ["<b>Unit Tests</b>", "\"Write pytest unit tests covering happy path, empty input, and invalid types.\""],
                        ["<b>Security Audit</b>", "\"Review this API route for SQLi, XSS, missing auth checks, and hardcoded secrets.\""],
                    ],
                },
            ],
        },
        {
            "page": 12,
            "kicker": "Page 12 · Content & Growth",
            "title": "Content Creation, SEO & YouTube Script Prompts",
            "subtitle": "Generate scroll-stopping hooks, Instagram Reels scripts, and SEO outlines.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Creator & Marketing Prompt Formulas",
                    "headers": ["Format", "Prompt Structure"],
                    "rows": [
                        ["<b>60s Reel Script</b>", "\"Write a 60s Hinglish Reel on [Topic]. Start with a 3-sec pattern-interrupt hook, 3 crisp steps, CTA.\""],
                        ["<b>SEO Blog Brief</b>", "\"Create an H1/H2/H3 outline targeting '[Keyword]' with FAQ schema questions &amp; zero fluff.\""],
                        ["<b>LinkedIn Post</b>", "\"Turn this technical lesson into a 150-word story post: Hook line, 3 short bullets, takeaway.\""],
                    ],
                },
            ],
        },
        {
            "page": 13,
            "kicker": "Page 13 · Image AI",
            "title": "Image Generation Mastery: Midjourney, Flux & Ideogram",
            "subtitle": "Control lighting, camera angle, aspect ratio, and crisp text inside AI images.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "table",
                    "title": "5-Part Visual Prompt Formula",
                    "headers": ["Part", "What to Specify", "Example"],
                    "rows": [
                        ["<b>1. Subject</b>", "Who/what + action", "\"Indian software engineer at clean dual-monitor desk\""],
                        ["<b>2. Style</b>", "Photo, 3D isometric, flat vector", "\"Editorial commercial photography, 85mm lens\""],
                        ["<b>3. Lighting</b>", "Studio softbox, golden hour, neon", "\"Soft warm key light + subtle blue rim light\""],
                        ["<b>4. Composition</b>", "Close-up, wide, top-down", "\"Centered, shallow depth of field, f/1.8\""],
                        ["<b>5. Flags</b>", "Aspect ratio &amp; exclusions", "\"--ar 16:9 --no blurry text, extra fingers\""],
                    ],
                },
            ],
        },
        {
            "page": 14,
            "kicker": "Page 14 · Audio & Video AI",
            "title": "AI Voice, Video & Presentation Workflows",
            "subtitle": "Produce multilingual educational videos, slides, and voiceovers in minutes.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "Top Multimodal AI Tools & Roles",
                    "headers": ["Category", "Tools", "Best Use"],
                    "rows": [
                        ["<b>Voice &amp; Dubbing</b>", "ElevenLabs, Sarvam AI, Edge TTS", "Natural English/Hindi/Gujarati voiceovers"],
                        ["<b>Video Gen</b>", "Veo, Runway, Kling, Sora", "B-roll clips, product demos &amp; motion"],
                        ["<b>Slides &amp; Design</b>", "Gamma, Canva Magic, Napkin AI", "Text-to-Deck &amp; instant infographics"],
                    ],
                },
            ],
        },
        {
            "page": 15,
            "kicker": "Page 15 · RAG Architecture",
            "title": "RAG (Retrieval-Augmented Generation) Explained",
            "subtitle": "Let AI answer from YOUR private PDFs, company SOPs, and databases with citations.",
            "cartoon": "tree",
            "blocks": [
                {
                    "type": "flow",
                    "title": "5-Step RAG Pipeline",
                    "steps": [
                        ("1. Chunk Docs", "Split PDFs (500 tokens)"),
                        ("2. Embeddings", "Convert to Vectors"),
                        ("3. Vector DB", "Pinecone / pgvector"),
                        ("4. Retrieve + LLM", "Top-K chunks → Answer"),
                    ],
                },
                {
                    "type": "callout",
                    "tone": "blue",
                    "title": "Why RAG Beats Fine-Tuning for Business Data",
                    "text": "Fine-tuning teaches style/format; <b>RAG</b> gives up-to-date facts, cites exact page numbers, and updates in 1 second when you upload a new PDF!",
                },
            ],
        },
        {
            "page": 16,
            "kicker": "Page 16 · AI Agents",
            "title": "AI Agents, Tool Calling & MCP Workflows",
            "subtitle": "Move from 'chatting' with AI to autonomous agents that read emails, query DBs & act.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Chatbot vs Workflow vs Autonomous Agent",
                    "headers": ["Level", "How It Works", "Example"],
                    "rows": [
                        ["<b>1. Chat LLM</b>", "Human prompts → AI replies text", "Drafting a single email"],
                        ["<b>2. AI Workflow</b>", "Fixed steps (n8n / Make) calling LLM", "New lead → Summarize → Send WhatsApp"],
                        ["<b>3. AI Agent</b>", "LLM plans, picks tools (MCP/APIs), loops until done", "Coding agent reading repo, editing &amp; running tests"],
                    ],
                },
            ],
        },
        {
            "page": 17,
            "kicker": "Page 17 · Reliability",
            "title": "Stopping Hallucinations & Fact-Checking AI",
            "subtitle": "Prevent made-up citations, fake laws, and silent calculation errors.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "5 Anti-Hallucination Guardrails",
                    "headers": ["Guardrail", "Exact Instruction to Add"],
                    "rows": [
                        ["<b>Allow 'I Don't Know'</b>", "\"If the answer is not in the provided text, reply: NOT FOUND.\""],
                        ["<b>Require Quotes</b>", "\"Cite the exact sentence/line number from the source for every claim.\""],
                        ["<b>Lower Temperature</b>", "Use <code>temperature = 0.0 – 0.2</code> for facts, legal &amp; math."],
                        ["<b>Python Tool for Math</b>", "Never trust raw LLM mental arithmetic — run Python/Excel code!"],
                    ],
                },
            ],
        },
        {
            "page": 18,
            "kicker": "Page 18 · LLM Parameters",
            "title": "Temperature, Top-P, Max Tokens & Stop Sequences",
            "subtitle": "Tune API parameters for deterministic code vs creative storytelling.",
            "cartoon": "keyboard",
            "blocks": [
                {
                    "type": "table",
                    "title": "API Parameter Tuning Guide",
                    "headers": ["Parameter", "Low Value", "High Value", "Recommended Setting"],
                    "rows": [
                        ["<b>Temperature</b>", "<code>0.0</code> (Deterministic)", "<code>1.0+</code> (Creative)", "<code>0.1</code> for SQL/JSON · <code>0.7</code> for blogs"],
                        ["<b>Top-P</b>", "<code>0.1</code> (Top 10% prob)", "<code>1.0</code> (All tokens)", "Leave <code>1.0</code> when tuning Temperature"],
                        ["<b>Max Tokens</b>", "Short cap", "Full response", "Set safely above expected length to avoid cutoff"],
                    ],
                },
            ],
        },
        {
            "page": 19,
            "kicker": "Page 19 · Developer APIs",
            "title": "OpenAI / Gemini API & Structured JSON Outputs",
            "subtitle": "Call LLMs cleanly from Python in 8 lines of code.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "code_block",
                    "title": "Minimal Python LLM API Pattern",
                    "lines": [
                        "from google import genai",
                        "client = genai.Client()  # Reads GEMINI_API_KEY from env",
                        "resp = client.models.generate_content(",
                        "    model='gemini-2.5-flash',",
                        "    contents='Summarize GST RCM in 3 bullet points'",
                        ")",
                        "print(resp.text)",
                    ],
                },
            ],
        },
        {
            "page": 20,
            "kicker": "Page 20 · Ethics & Privacy",
            "title": "AI Data Privacy, Copyright & Enterprise Safety",
            "subtitle": "Never leak client Aadhaar, passwords, or proprietary code into public chat.",
            "cartoon": "scale",
            "blocks": [
                {
                    "type": "table",
                    "title": "Enterprise AI Safety Checklist",
                    "headers": ["Rule", "Why It Matters"],
                    "rows": [
                        ["<b>Redact PII First</b>", "Mask customer names, PAN/Aadhaar, phone numbers &amp; API keys"],
                        ["<b>Turn Off Training</b>", "Disable 'Improve the model for everyone' in ChatGPT/Claude settings"],
                        ["<b>Human-in-the-Loop</b>", "Never auto-send AI legal/medical/financial advice without human review"],
                    ],
                },
            ],
        },
        {
            "page": 21,
            "kicker": "Page 21 · Mistakes & Fixes",
            "title": "Top 12 Prompt Engineering Mistakes & Instant Fixes",
            "subtitle": "Fix generic, robotic, or off-target AI responses immediately.",
            "cartoon": "default",
            "blocks": [
                {
                    "type": "table",
                    "title": "Common Mistakes & Upgrades",
                    "headers": ["#", "Mistake", "Instant Upgrade"],
                    "rows": [
                        ["01", "Vague 4-word prompt", "Use the 6-part RCCTOF formula (Role, Context, Task, Format)"],
                        ["02", "No output format specified", "Ask for a Markdown table, JSON, or numbered checklist"],
                        ["03", "Doing 5 complex tasks in 1 prompt", "Break into a 3-step prompt chain (Outline → Draft → Polish)"],
                        ["04", "Accepting the first generic draft", "Reply: 'Make it 40% shorter, sharper, and add concrete numbers'"],
                        ["05", "Trusting AI math/dates blindly", "Verify calculations with Python/Excel and check live sources"],
                        ["06", "Overloading one chat with unrelated topics", "Start a fresh chat for each new task so context stays clean"],
                        ["07", "Using negative-only rules ('Don't...')", "State positive rules clearly ('Write in active voice, max 12 words/line')"],
                        ["08", "Ignoring Few-Shot examples", "Paste 2 real examples of your writing style first"],
                    ],
                },
            ],
        },
        {
            "page": 22,
            "kicker": "Page 22 · Interview & Author Desk",
            "title": "Top 10 GenAI Interview Q&A & Author Desk",
            "subtitle": "Crack AI Engineer, Prompt Engineer & Product interviews with clarity.",
            "cartoon": "books",
            "blocks": [
                {
                    "type": "qa_grid",
                    "title": "Top 10 Generative AI & Prompt Engineering Q&A",
                    "items": [
                        ("1. What is a Token?", "Sub-word unit (~4 chars or 0.75 words) that LLMs read, process, and bill on."),
                        ("2. Zero-Shot vs Few-Shot?", "Zero-Shot gives 0 examples; Few-Shot gives 2–5 examples to lock format/logic."),
                        ("3. What is Chain-of-Thought?", "Prompting the model to reason step-by-step before giving the final answer."),
                        ("4. What is Temperature?", "Controls randomness: 0.0 = deterministic/factual; 0.8+ = creative/varied."),
                        ("5. RAG vs Fine-Tuning?", "RAG injects live external knowledge at query time; Fine-tuning adjusts model weights/style."),
                        ("6. What is a Vector Embedding?", "Numeric array representing semantic meaning of text for similarity search."),
                        ("7. How to reduce Hallucinations?", "Use RAG with citations, lower temperature, and allow 'Not Found' responses."),
                        ("8. What is Prompt Injection?", "Untrusted user input overriding system instructions; mitigated with delimiters & validation."),
                        ("9. What is Function/Tool Calling?", "LLM outputs structured JSON arguments so your code executes APIs/DB queries safely."),
                        ("10. What is Context Window?", "Maximum tokens (input + output) an LLM can attend to in a single request."),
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
    "en": "Stuck on Prompt Engineering, RAG, n8n AI Agents, or APIs? Message our desk directly!",
    "hi": "Prompt Engineering, RAG, n8n AI Agents या APIs में मदद चाहिए? सीधे मैसेज करें!",
    "gu": "Prompt Engineering, RAG, n8n AI Agents કે APIs માં મદદ જોઈએ છે? સીધો મેસેજ કરો!",
}
