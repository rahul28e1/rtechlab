#!/usr/bin/env python3
"""
Clean Hindi & Gujarati localization helper for the 6 tech 22-page modules
(Linux, Ethical Hacking, CCNA, AI Prompt Engineering, Python, Git & GitHub).
Keeps <code>...</code> CLI commands, flags, and syntax exact while translating
headers, titles, subtitles, callouts, Did You Know boxes, and prose.
"""

import copy
import re

EXACT_HI = {
    # Common Table Headers & Labels
    "Page": "पेज",
    "Topic Covered": "विषय",
    "Job Role": "जॉब रोल",
    "Avg. Starting CTC (India)": "औसत शुरुआती सैलरी (भारत)",
    "Daily Linux Skills Used": "रोज़ाना इस्तेमाल होने वाले Linux स्किल्स",
    "Daily Cyber Skills Used": "रोज़ाना इस्तेमाल होने वाले Cyber स्किल्स",
    "Daily Networking Skills Used": "रोज़ाना इस्तेमाल होने वाले नेटवर्किंग स्किल्स",
    "Daily AI Skills Used": "रोज़ाना इस्तेमाल होने वाले AI स्किल्स",
    "Daily Python Skills Used": "रोज़ाना इस्तेमाल होने वाले Python स्किल्स",
    "Daily Git Workflow Used": "रोज़ाना इस्तेमाल होने वाला Git वर्कफ़्लो",
    "Role": "रोल",
    "Why Interviewers Ask It": "इंटरव्यू में क्यों पूछते हैं",
    "Career Roles Unlocked After Mastering These 22 Pages": "इन 22 पेजेस के बाद मिलने वाली प्रमुख जॉब रोल्स",
    "Command": "कमांड",
    "Action": "काम",
    "Purpose": "उद्देश्य",
    "Example": "उदाहरण",
    "What It Does": "यह क्या करता है",
    "When to Use": "कब उपयोग करें",
    "Shortcut": "शॉर्टकट",
    "Meaning": "मतलब",
    "Task": "काम",
    "Feature": "फीचर",
    "Result": "परिणाम",
    "Problem": "समस्या",
    "Problem / Error": "समस्या / एरर",
    "Instant Fix": "तुरंत समाधान",
    "Instant Rescue": "तुरंत बचाव",
    "Mistake": "गलती",
    "Pro Standard": "प्रो तरीका",
    "Instant Upgrade": "तुरंत सुधार",
    "Best Used For": "सबसे अच्छा उपयोग",
    "Notes": "नोट्स",
    "Step": "स्टेप",
    "Tool": "टूल",
    "Type": "प्रकार",
    "Output": "आउटपुट",
    "Effect": "असर",
    "Path": "पाथ",
    "Real File Example": "असली फाइल उदाहरण",
    "Layer": "लेयर",
    "Name": "नाम",
    "Port": "पोर्ट",
    "Protocol": "प्रोटोकॉल",
    "Syntax": "सिंटैक्स",
    "Code": "कोड",
    "Module": "मॉड्यूल",
    "Library": "लाइब्रेरी",
    "Concept": "कॉन्सेप्ट",
    "Category": "श्रेणी",
    "Parameter": "पैरामीटर",
    "Why It Matters": "यह क्यों ज़रूरी है",
    "Why Use It": "क्यों उपयोग करें",
    # Page 2 Titles
    "Full 22-Page Index & DevOps Roadmap": "पूरा 22-पेज इंडेक्स व DevOps रोडमैप",
    "Full 22-Page Index & Cyber Security Roadmap": "पूरा 22-पेज इंडेक्स व Cyber Security रोडमैप",
    "Full 22-Page Index & CCNA 200-301 Roadmap": "पूरा 22-पेज इंडेक्स व CCNA 200-301 रोडमैप",
    "Full 22-Page Index & Generative AI Roadmap": "पूरा 22-पेज इंडेक्स व Generative AI रोडमैप",
    "Full 22-Page Index & Python Career Map": "पूरा 22-पेज इंडेक्स व Python करियर मैप",
    "Full 22-Page Index & Version Control Roadmap": "पूरा 22-पेज इंडेक्स व Version Control रोडमैप",
    # Page 22 Titles
    "Top 10 Linux Interview Q&A & Author Desk": "टॉप 10 Linux इंटरव्यू Q&A व लेखक डेस्क",
    "Top 10 Cyber Security Interview Q&A & Author Desk": "टॉप 10 Cyber Security इंटरव्यू Q&A व लेखक डेस्क",
    "Top 10 CCNA Interview Q&A & Author Desk": "टॉप 10 CCNA इंटरव्यू Q&A व लेखक डेस्क",
    "Top 10 GenAI Interview Q&A & Author Desk": "टॉप 10 GenAI इंटरव्यू Q&A व लेखक डेस्क",
    "Top 10 Python Interview Q&A & Author Desk": "टॉप 10 Python इंटरव्यू Q&A व लेखक डेस्क",
    "Top 10 Git & GitHub Interview Q&A & Author Desk": "टॉप 10 Git & GitHub इंटरव्यू Q&A व लेखक डेस्क",
    "Top 10 Linux & DevOps Interview Questions": "टॉप 10 Linux व DevOps इंटरव्यू सवाल",
    "Top 10 Cyber Security & VAPT Interview Questions": "टॉप 10 Cyber Security व VAPT इंटरव्यू सवाल",
    "Top 10 CCNA & Networking Interview Questions": "टॉप 10 CCNA व नेटवर्किंग इंटरव्यू सवाल",
    "Top 10 Generative AI & Prompt Engineering Q&A": "टॉप 10 Generative AI व Prompt Engineering सवाल",
    "Top 10 Python Interview Questions": "टॉप 10 Python इंटरव्यू सवाल",
    "Top 10 Git & GitHub Interview Questions": "टॉप 10 Git & GitHub इंटरव्यू सवाल",
}

EXACT_GU = {
    "Page": "પેજ",
    "Topic Covered": "વિષય",
    "Job Role": "જોબ રોલ",
    "Avg. Starting CTC (India)": "સરેરાશ શરૂઆતનો પગાર (ભારત)",
    "Daily Linux Skills Used": "રોજિંદા વપરાતા Linux સ્કિલ્સ",
    "Daily Cyber Skills Used": "રોજિંદા વપરાતા Cyber સ્કિલ્સ",
    "Daily Networking Skills Used": "રોજિંદા વપરાતા નેટવર્કિંગ સ્કિલ્સ",
    "Daily AI Skills Used": "રોજિંદા વપરાતા AI સ્કિલ્સ",
    "Daily Python Skills Used": "રોજિંદા વપરાતા Python સ્કિલ્સ",
    "Daily Git Workflow Used": "રોજિંદા વપરાતો Git વર્કફ્લો",
    "Role": "રોલ",
    "Why Interviewers Ask It": "ઇન્ટરવ્યુમાં કેમ પૂછે છે",
    "Career Roles Unlocked After Mastering These 22 Pages": "આ 22 પેજ શીખ્યા પછી મળતા મુખ્ય જોબ રોલ્સ",
    "Command": "કમાન્ડ",
    "Action": "કામ",
    "Purpose": "હેતુ",
    "Example": "ઉદાહરણ",
    "What It Does": "તે શું કરે છે",
    "When to Use": "ક્યારે વાપરવું",
    "Shortcut": "શોર્ટકટ",
    "Meaning": "અર્થ",
    "Task": "કામ",
    "Feature": "ફીચર",
    "Result": "પરિણામ",
    "Problem": "સમસ્યા",
    "Problem / Error": "સમસ્યા / એરર",
    "Instant Fix": "તુરંત ઉકેલ",
    "Instant Rescue": "તુરંત બચાવ",
    "Mistake": "ભૂલ",
    "Pro Standard": "પ્રો રીત",
    "Instant Upgrade": "તુરંત સુધારો",
    "Best Used For": "શ્રેષ્ઠ ઉપયોગ",
    "Notes": "નોટ્સ",
    "Step": "સ્ટેપ",
    "Tool": "ટૂલ",
    "Type": "પ્રકાર",
    "Output": "આઉટપુટ",
    "Effect": "અસર",
    "Path": "પાથ",
    "Real File Example": "અસલી ફાઈલ ઉદાહરણ",
    "Layer": "લેયર",
    "Name": "નામ",
    "Port": "પોર્ટ",
    "Protocol": "પ્રોટોકોલ",
    "Syntax": "સિન્ટેક્સ",
    "Code": "કોડ",
    "Module": "મોડ્યુલ",
    "Library": "લાયબ્રેરી",
    "Concept": "કોન્સેપ્ટ",
    "Category": "શ્રેણી",
    "Parameter": "પેરામીટર",
    "Why It Matters": "તે કેમ જરૂરી છે",
    "Why Use It": "કેમ વાપરવું",
    "Full 22-Page Index & DevOps Roadmap": "સંપૂર્ણ 22-પેજ ઇન્ડેક્સ અને DevOps રોડમેપ",
    "Full 22-Page Index & Cyber Security Roadmap": "સંપૂર્ણ 22-પેજ ઇન્ડેક્સ અને Cyber Security રોડમેપ",
    "Full 22-Page Index & CCNA 200-301 Roadmap": "સંપૂર્ણ 22-પેજ ઇન્ડેક્સ અને CCNA 200-301 રોડમેપ",
    "Full 22-Page Index & Generative AI Roadmap": "સંપૂર્ણ 22-પેज ઇન્ડેક્સ અને Generative AI રોડમેપ".replace("ज", "જ"),
    "Full 22-Page Index & Python Career Map": "સંપૂર્ણ 22-પેજ ઇન્ડેક્સ અને Python કરિયર મેપ",
    "Full 22-Page Index & Version Control Roadmap": "સંપૂર્ણ 22-પેજ ઇન્ડેક્સ અને Version Control રોડમેપ",
    "Top 10 Linux Interview Q&A & Author Desk": "ટોપ 10 Linux ઇન્ટરવ્યુ Q&A અને લેખક ડેસ્ક",
    "Top 10 Cyber Security Interview Q&A & Author Desk": "ટોપ 10 Cyber Security ઇન્ટરવ્યુ Q&A અને લેખક ડેસ્ક",
    "Top 10 CCNA Interview Q&A & Author Desk": "ટોપ 10 CCNA ઇન્ટરવ્યુ Q&A અને લેખક ડેસ્ક",
    "Top 10 GenAI Interview Q&A & Author Desk": "ટોપ 10 GenAI ઇન્ટરવ્યુ Q&A અને લેખક ડેસ્ક",
    "Top 10 Python Interview Q&A & Author Desk": "ટોપ 10 Python ઇન્ટરવ્યુ Q&A અને લેખક ડેસ્ક",
    "Top 10 Git & GitHub Interview Q&A & Author Desk": "ટોપ 10 Git & GitHub ઇન્ટરવ્યુ Q&A અને લેખક ડેસ્ક",
    "Top 10 Linux & DevOps Interview Questions": "ટોપ 10 Linux અને DevOps ઇન્ટરવ્યુ સવાલો",
    "Top 10 Cyber Security & VAPT Interview Questions": "ટોપ 10 Cyber Security અને VAPT ઇન્ટરવ્યુ સવાલો",
    "Top 10 CCNA & Networking Interview Questions": "ટોપ 10 CCNA અને નેટવર્કિંગ ઇન્ટરવ્યુ સવાલો",
    "Top 10 Generative AI & Prompt Engineering Q&A": "ટોપ 10 Generative AI અને Prompt Engineering સવાલો",
    "Top 10 Python Interview Questions": "ટોપ 10 Python ઇન્ટરવ્યુ સવાલો",
    "Top 10 Git & GitHub Interview Questions": "ટોપ 10 Git & GitHub ઇન્ટરવ્યુ સવાલો",
}

PHRASES_HI = [
    ("22 Pages · ₹1 Per Page", "22 पेजेस · ₹1 प्रति पेज"),
    ("Part 1:", "भाग 1:"),
    ("Part 2:", "भाग 2:"),
    ("(Pages 1–11)", "(पेज 1–11)"),
    ("(Pages 12–22)", "(पेज 12–22)"),
    ("<b>Did You Know?</b>", "<b>क्या आप जानते हैं?</b>"),
    ("<b>Official Cover</b>", "<b>ऑफिशियल कवर</b>"),
    ("<b>Full 22-Page Index</b>", "<b>पूरा 22-पेज इंडेक्स</b>"),
    ("Mastery Path", "सीखने का रोडमैप"),
    ("4-Stage ", "4-चरणीय "),
    ("5-Step ", "5-चरणीय "),
    ("4-Step ", "4-चरणीय "),
    ("Top 12 ", "टॉप 12 "),
    ("Top 10 ", "टॉप 10 "),
    ("Top 6 ", "टॉप 6 "),
    ("Top 5 ", "टॉप 5 "),
    ("Mistakes & Instant Rescue Fixes", "गलतियाँ व तुरंत बचाव उपाय"),
    ("Mistakes & Instant Fixes", "गलतियाँ व तुरंत समाधान"),
    ("Mistakes to Avoid", "गलतियाँ जिनसे बचें"),
    ("Cheat Sheet", "चीट शीट"),
    ("Compared", "तुलना"),
    ("Explained", "सरल व्याख्या"),
    ("Best Practices", "बेस्ट प्रैक्टिस"),
    ("Checklist", "चेकलिस्ट"),
    ("Pro Tip:", "प्रो टिप:"),
    ("Never Forget", "कभी न भूलें"),
    ("Golden Rule", "गोल्डन नियम"),
    ("Interview Questions", "इंटरव्यू सवाल"),
    ("&amp; Author Desk", "व लेखक डेस्क"),
    ("& Author Desk", "व लेखक डेस्क"),
    (" (India)", " (भारत)"),
    (" (Free Finale)", ""),
    (" (Free)", ""),
    ("Page ", "पेज "),
]

PHRASES_GU = [
    ("22 Pages · ₹1 Per Page", "22 પેજ · ₹1 પ્રતિ પેજ"),
    ("Part 1:", "ભાગ 1:"),
    ("Part 2:", "ભાગ 2:"),
    ("(Pages 1–11)", "(પેજ 1–11)"),
    ("(Pages 12–22)", "(પેજ 12–22)"),
    ("<b>Did You Know?</b>", "<b>શું તમે જાણો છો?</b>"),
    ("<b>Official Cover</b>", "<b>ઓફિશિયલ કવર</b>"),
    ("<b>Full 22-Page Index</b>", "<b>સંપૂર્ણ 22-પેજ ઇન્ડેક્સ</b>"),
    ("Mastery Path", "શીખવાનો રોડમેપ"),
    ("4-Stage ", "4-તબક્કાનો "),
    ("5-Step ", "5-સ્ટેપ "),
    ("4-Step ", "4-સ્ટેપ "),
    ("Top 12 ", "ટોપ 12 "),
    ("Top 10 ", "ટોપ 10 "),
    ("Top 6 ", "ટોપ 6 "),
    ("Top 5 ", "ટોપ 5 "),
    ("Mistakes & Instant Rescue Fixes", "ભૂલો અને તુરંત બચાવ ઉપાય"),
    ("Mistakes & Instant Fixes", "ભૂલો અને તુરંત ઉકેલ"),
    ("Mistakes to Avoid", "ભૂલો જેનાથી બચવું"),
    ("Cheat Sheet", "ચીટ शीट".replace("शीट", "શીટ")),
    ("Compared", "સરખામણી"),
    ("Explained", "સરળ સમજૂતી"),
    ("Best Practices", "બેસ્ટ પ્રેક્ટિસ"),
    ("Checklist", "ચેકલિસ્ટ"),
    ("Pro Tip:", "પ્રો ટિપ:"),
    ("Never Forget", "ક્યારેય ન ભૂલશો"),
    ("Golden Rule", "ગોલ્ડન નિયમ"),
    ("Interview Questions", "ઇન્ટરવ્યુ સવાલો"),
    ("&amp; Author Desk", "અને લેખક ડેસ્ક"),
    ("& Author Desk", "અને લેખક ડેસ્ક"),
    (" (India)", " (ભારત)"),
    (" (Free Finale)", ""),
    (" (Free)", ""),
    ("Page ", "પેજ "),
]


def _tx(s: str, lang: str) -> str:
    if not isinstance(s, str) or not s:
        return s
    exact = EXACT_HI if lang == "hi" else EXACT_GU
    if s in exact:
        return exact[s]
    # Protect <code>...</code> spans from partial replacement
    parts = re.split(r"(<code>.*?</code>)", s)
    phrases = PHRASES_HI if lang == "hi" else PHRASES_GU
    for i in range(0, len(parts), 2):
        seg = parts[i]
        for src, dst in phrases:
            seg = seg.replace(src, dst)
        parts[i] = seg
    return "".join(parts)


def localize_tech_pages(pages_en: list, lang: str) -> list:
    if lang == "en":
        return pages_en
    out = copy.deepcopy(pages_en)
    for p in out:
        if p.get("type") == "cover":
            continue
        for k in ("kicker", "title", "subtitle"):
            if k in p:
                p[k] = _tx(p[k], lang)
        for b in p.get("blocks", []):
            for k in ("title", "left_title", "right_title", "text"):
                if k in b:
                    b[k] = _tx(b[k], lang)
            for hk in ("headers", "left_headers", "right_headers"):
                if hk in b:
                    b[hk] = [_tx(h, lang) for h in b[hk]]
            for rk in ("rows", "left_rows", "right_rows"):
                if rk in b:
                    b[rk] = [[_tx(c, lang) for c in row] for row in b[rk]]
            if "steps" in b:
                b["steps"] = [(_tx(a, lang), _tx(d, lang)) for a, d in b["steps"]]
            if "items" in b:
                b["items"] = [(_tx(q, lang), _tx(a, lang)) for q, a in b["items"]]
    return out
