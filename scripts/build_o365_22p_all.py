#!/usr/bin/env python3
"""
Build ALL 12 Microsoft Office 365 PDFs (English, Hindi, Gujarati × Minimalist & Handwritten × 22P Full & 5P Free Preview)
plus 12 preview PNGs (Pages 2 & 10) for the website Dual-Style + 3-Language Preview Modal.
"""

from pathlib import Path
import fitz
from playwright.sync_api import sync_playwright

import build_tally_22p_dual as dual
from o365_22p_data_en import PAGES_DATA_EN, FREE_PAGE_5_CTA_EN
from o365_22p_data_hi_gu import (
    PAGES_DATA_HI,
    FREE_PAGE_5_CTA_HI,
    PAGES_DATA_GU,
    FREE_PAGE_5_CTA_GU,
)

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "downloads"
WORK_DIR = ROOT / "scripts"
O365_ASSETS = ROOT / "DIGITAL" / "OFFICE_365" / "07_SOURCE_FILES" / "02_BRAND_ASSETS"

COVER_PATH = ROOT / "public" / "images" / "covers" / "office-22-cover.jpg"
if not COVER_PATH.exists():
    COVER_PATH = O365_ASSETS / "office_365_cover_hero.jpg"
COVER_URI = COVER_PATH.as_uri()

O365_IMAGES_MAP = {
    "outlook_cloud": (O365_ASSETS / "outlook_cloud_workflow_visual.png").as_uri(),
    "word_layout": (O365_ASSETS / "word_document_layout_visual.png").as_uri(),
    "excel_arrays": (O365_ASSETS / "excel_dynamic_array_grid.png").as_uri(),
    "ppt_master": (O365_ASSETS / "powerpoint_slide_master_morph.png").as_uri(),
}


def build_o365_cover(theme: str, lang: str, is_preview: bool) -> str:
    if lang == "hi":
        badge_edition = "माइक्रोसॉफ्ट ऑफिस 365 · 22-पेज कम्प्लीट डेस्क एडिशन (₹22)"
        preview_pill = " • 5-पेज फ्री प्रिव्यू" if is_preview else ""
        title_main = "MICROSOFT OFFICE 365"
        title_sub = "मास्टरी गाइड"
        tagline = "Word, Excel, XLOOKUP, Dynamic Arrays, PivotTables, Power Query, PowerPoint Morph, Outlook, Teams &amp; Copilot — हर पेज पर प्रैक्टिकल फॉर्मूले व शॉर्टकट्स।"
        meta_edition = "हिन्दी हैंडरिटन नोटबुक" if theme == "handwritten" else "हिन्दी 2-कलर मिनिमलिस्ट"
        pages_lbl = "5 फ्री पेजेस (22 में से)" if is_preview else "22 पेजेस (₹1/पेज)"
        meta_items = [
            ("एडिशन", meta_edition),
            ("पेजेस", pages_lbl),
            ("कवरेज", "Word • Excel • PPT • Teams"),
            ("लेवल", "शुरुआती से MIS प्रो"),
        ]
    elif lang == "gu":
        badge_edition = "માઈક્રોસોફ્ટ ઓફિસ 365 · 22-પેજ કમ્પ્લીટ ડેસ્ક એડિશન (₹22)"
        preview_pill = " • 5-પેજ ફ્રી પ્રિવ્યુ" if is_preview else ""
        title_main = "MICROSOFT OFFICE 365"
        title_sub = "માસ્ટરી ગાઈડ"
        tagline = "Word, Excel, XLOOKUP, Dynamic Arrays, PivotTables, Power Query, PowerPoint Morph, Outlook, Teams &amp; Copilot — દરેક પેજ પર પ્રેક્ટિકલ ફોર્મ્યુલા અને શોર્ટકટ્સ."
        meta_edition = "ગુજરાતી હેન્ડરિટન નોટબુક" if theme == "handwritten" else "ગુજરાતી 2-કલર મિનિમલિસ્ટ"
        pages_lbl = "5 ફ્રી પેજ (22 માંથી)" if is_preview else "22 પેજ (₹1/પેજ)"
        meta_items = [
            ("એડિશન", meta_edition),
            ("પેજ", pages_lbl),
            ("કવરેજ", "Word • Excel • PPT • Teams"),
            ("લેવલ", "શરૂઆતી થી MIS પ્રો"),
        ]
    else:
        badge_edition = "MICROSOFT OFFICE 365 · 22-PAGE COMPLETE DESK EDITION (₹22)"
        preview_pill = " • 5-PAGE FREE PREVIEW" if is_preview else ""
        title_main = "MICROSOFT OFFICE 365"
        title_sub = "Desk Mastery Guide"
        tagline = "Word, Excel, XLOOKUP, Dynamic Arrays, PivotTables, Power Query, PowerPoint Morph, Outlook, Teams &amp; Copilot — high-density formulas, shortcuts &amp; real office workflows."
        meta_edition = "Handwritten Notebook" if theme == "handwritten" else "2-Color Minimalist"
        pages_lbl = "5 Free Preview (of 22)" if is_preview else "22 Pages (₹1/Page)"
        meta_items = [
            ("Edition", meta_edition),
            ("Pages", pages_lbl),
            ("Coverage", "Word • Excel • PPT • Teams"),
            ("Level", "Beginner to MIS Pro"),
        ]

    meta_html = "".join(
        f'<div class="c-meta-item"><div class="lbl">{k}</div><div class="val">{v}</div></div>'
        for k, v in meta_items
    )
    return f"""
    <section class="sheet cover" style="padding:0;margin:0;width:210mm;height:297mm;overflow:hidden;">
      <img src="{COVER_URI}" alt="Microsoft Office 365 Cover" style="width:100%;height:100%;object-fit:cover;object-position:center;display:block;"/>
    </section>
    """


def render_o365_block(blk: dict, cta_src: dict, lang: str) -> str:
    btype = blk["type"]
    if btype == "flow":
        steps_html = []
        for idx, st in enumerate(blk["steps"]):
            if len(st) == 3:
                k, t, s = st
            else:
                k, t, s = f"Step {idx + 1}", st[0], st[1]
            hi = " hi" if idx % 2 == 1 else ""
            steps_html.append(f'<div class="f-step{hi}"><div class="s-k">{k}</div><div class="s-t">{t}</div><div class="s-s">{s}</div></div>')
            if idx < len(blk["steps"]) - 1:
                steps_html.append('<div class="f-arr">→</div>')
        return f'<div><div class="sec-h">{blk["title"]}</div><div class="flow-box">{"".join(steps_html)}</div></div>'
    if btype == "image_card":
        src = O365_IMAGES_MAP[blk["image"]]
        h = blk.get("height", "168px")
        cap = f'<div style="font-size:10px;color:#475569;padding:4px 8px;background:#F8FAFC;border-top:0.5px solid #E2E8F0;">{blk["caption"]}</div>' if blk.get("caption") else ""
        return f'''<div><div class="sec-h">{blk["title"]}</div>
        <div style="border:1.2px solid #CBD5E1;border-radius:8px;overflow:hidden;background:#fff;text-align:center;">
          <img src="{src}" style="width:100%;max-height:{h};object-fit:contain;display:block;margin:4px auto;">
          {cap}
        </div></div>'''
    if btype == "qa_grid":
        items = blk["items"]
        mid = (len(items) + 1) // 2
        l_items = "".join(f'<p style="margin-bottom:5px;"><b>{q}</b> {a}</p>' for q, a in items[:mid])
        r_items = "".join(f'<p style="margin-bottom:5px;"><b>{q}</b> {a}</p>' for q, a in items[mid:])
        return f'''<div><div class="sec-h">{blk["title"]}</div>
        <div class="grid-2" style="font-size:13.2px;line-height:1.42;gap:14px;"><div>{l_items}</div><div>{r_items}</div></div></div>'''
    if btype == "free_cta":
        url = cta_src["url"]
        return f'''
        <div class="upgrade-cta" style="display:block;margin-top:4px;">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;border-bottom:1px solid rgba(255,255,255,0.16);padding-bottom:8px;margin-bottom:8px;">
            <div style="display:flex;align-items:center;gap:9px;">
              <img src="{dual.RAHUL_URI}" style="width:40px;height:40px;border-radius:50%;object-fit:cover;border:1.5px solid #60A5FA;">
              <div>
                <div style="font-size:12px;font-weight:800;">Rahul Patel <span style="font-weight:500;color:#93C5FD;">· Founder, RTechLab</span></div>
                <div style="font-size:9.8px;color:#CBD5E1;">10+ Yrs Exp · 3,000+ Students · M365 &amp; MIS Trainer</div>
              </div>
            </div>
            <img src="{dual.LOGO_URI}" style="height:20px;background:#fff;padding:2px 6px;border-radius:5px;">
          </div>
          <div style="font-size:10px;font-weight:700;color:#93C5FD;letter-spacing:0.06em;">{cta_src["badge"]}</div>
          <div style="font-size:15px;font-weight:800;margin:3px 0 4px;">{cta_src["headline"]}</div>
          <div style="font-size:11px;color:#E2E8F0;line-height:1.38;margin-bottom:9px;">{cta_src["sub"]}</div>
          <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
            <a href="{url}" style="background:#FACC15;color:#0F172A;padding:7px 14px;border-radius:999px;font-size:11.5px;font-weight:800;text-decoration:none;display:inline-block;">{cta_src["btn_text"]}</a>
            <div style="display:flex;gap:6px;flex-wrap:wrap;font-size:9.8px;">
              <a href="https://rtechlab.vercel.app/notes" style="color:#E2E8F0;text-decoration:none;border:1px solid rgba(255,255,255,0.25);padding:3px 7px;border-radius:999px;">🌐 rtechlab.vercel.app/notes</a>
              <a href="https://youtube.com/@RTechLabOfficial" style="color:#E2E8F0;text-decoration:none;border:1px solid rgba(255,255,255,0.25);padding:3px 7px;border-radius:999px;">▶ @RTechLabOfficial</a>
              <a href="https://instagram.com/rtechlabofficial" style="color:#E2E8F0;text-decoration:none;border:1px solid rgba(255,255,255,0.25);padding:3px 7px;border-radius:999px;">📸 @rtechlabofficial</a>
              <a href="https://wa.me/917646892094" style="color:#E2E8F0;text-decoration:none;border:1px solid rgba(255,255,255,0.25);padding:3px 7px;border-radius:999px;">💬 7646892094</a>
            </div>
          </div>
        </div>'''
    if btype == "author_desk":
        help_sub = (
            "Excel फॉर्मूला, Power Query, PivotTable या Mail Merge में मदद चाहिए? सीधे मैसेज करें!"
            if lang == "hi"
            else ("Excel ફોર્મ્યુલા, Power Query, PivotTable કે Mail Merge માં મદદ જોઈએ છે? સીધો મેસેજ કરો!" if lang == "gu"
                  else "Stuck on XLOOKUP, Power Query, PivotTables, or Mail Merge? Message our desk directly!")
        )
        return f'''
        <div class="author-card">
          <img src="{dual.RAHUL_URI}" style="width:86px;height:86px;object-fit:cover;border-radius:8px;border:1.5px solid #2563EB;">
          <div style="flex:1;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <div><b style="font-size:14px;">Rahul Patel</b> <span style="background:#2563EB;color:#fff;font-size:9.5px;padding:1px 7px;border-radius:4px;font-weight:700;">Founder &amp; Systems Architect, RTechLab</span></div>
              <img src="{dual.LOGO_URI}" style="height:22px;">
            </div>
            <p style="font-size:10.5px;margin-top:3px;color:#475569;">Microsoft Office Specialist &amp; MIS Trainer · CEH · CSCU · CompTIA Network+ &amp; CCNA · Director, IANT Computer Education, Palanpur · <b>10+ Years Experience · 3,000+ Students Trained</b></p>
            <p style="font-size:10.8px;margin-top:4px;font-style:italic;border-left:2.5px solid #2563EB;padding-left:7px;">"Technology Made Practical — Built in India so every student gets ₹2,200-grade clarity for ₹22 (₹1 per page)."</p>
          </div>
        </div>
        <div class="qr-grid">
          <div><img src="{dual.QR_TOOLS_URI}" style="width:82px;"><br><b style="font-size:10.5px;">rtechlab.vercel.app/tools</b></div>
          <div><img src="{dual.QR_YT_URI}" style="width:82px;"><br><b style="font-size:10.5px;">@RTechLabOfficial</b></div>
          <div><img src="{dual.QR_IG_URI}" style="width:82px;"><br><b style="font-size:10.5px;">@rtechlabofficial</b></div>
          <div><img src="{dual.QR_WA_URI}" style="width:82px;"><br><b style="font-size:10.5px;">WhatsApp: 7646892094</b></div>
        </div>
        <div class="callout" style="display:flex;justify-content:space-between;align-items:center;">
          <div><b>RTechLab Student Help Desk &amp; Career Guidance</b><br><span style="font-size:11.5px;">{help_sub}</span></div>
          <div style="background:#2563EB;color:#fff;padding:6px 12px;border-radius:6px;font-weight:700;font-size:12px;white-space:nowrap;">WhatsApp: +91 76468 92094</div>
        </div>'''
    return dual.render_block(blk)


def build_o365_html(lang: str, theme: str, is_preview: bool) -> str:
    if lang == "hi":
        pages_src = PAGES_DATA_HI
        cta_src = FREE_PAGE_5_CTA_HI
        font_import = "@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700;800&display=swap');\n"
        body_font = "body { font-family: 'Noto Sans Devanagari', 'Inter', 'Segoe UI', sans-serif !important; }\n"
    elif lang == "gu":
        pages_src = PAGES_DATA_GU
        cta_src = FREE_PAGE_5_CTA_GU
        font_import = "@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Gujarati:wght@400;600;700;800&display=swap');\n"
        body_font = "body { font-family: 'Noto Sans Gujarati', 'Inter', 'Segoe UI', sans-serif !important; }\n"
    else:
        pages_src = PAGES_DATA_EN
        cta_src = FREE_PAGE_5_CTA_EN
        font_import = ""
        body_font = ""

    orig_images = dual.IMAGES_MAP
    orig_cta = dual.FREE_PAGE_5_CTA
    dual.IMAGES_MAP = O365_IMAGES_MAP
    dual.FREE_PAGE_5_CTA = cta_src

    pages = pages_src[:5] if is_preview else pages_src
    total_pages = len(pages)

    css = font_import + (dual.MINIMALIST_CSS if theme == "minimalist" else dual.HANDWRITTEN_CSS) + "\n" + body_font
    spiral = (
        '<div class="spiral">' + "".join('<div class="ring"></div>' for _ in range(28)) + "</div>"
        if theme == "handwritten"
        else ""
    )
    paper_svg = (
        '<svg class="paper-svg" xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">'
        '<defs><pattern id="rtech-ruled" width="100%" height="26" patternUnits="userSpaceOnUse">'
        '<rect width="100%" height="26" fill="#ffffff"/>'
        '<line x1="0" y1="25.5" x2="100%" y2="25.5" stroke="#e2e8f0" stroke-width="1"/>'
        '</pattern></defs>'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        '<rect width="100%" height="100%" fill="url(#rtech-ruled)"/>'
        '<line x1="38" y1="0" x2="38" y2="100%" stroke="#93c5fd" stroke-width="1.2"/>'
        "</svg>"
        if theme == "handwritten"
        else ""
    )

    html_pages = []
    for pdata in pages:
        pnum = pdata["page"]
        if pdata.get("type") == "cover":
            html_pages.append(build_o365_cover(theme, lang, is_preview))
            continue

        if is_preview and pnum == 5:
            from pdf_22p_engine import render_full_page_5_promo
            blocks_html = render_full_page_5_promo(cta_src, "Microsoft Office 365", "Microsoft Office Specialist &amp; MIS Trainer", lang)
            p_kicker = (
                "पेज 05 · अनलॉक व लेखक डेस्क" if lang == "hi"
                else ("પેજ 05 · અનલોક અને લેખક ડેસ્ક" if lang == "gu" else "Page 05 · Unlock Full 22 Pages & Author Desk")
            )
            p_title = (
                "Microsoft Office 365 — पूरे 22 पेजेस अनलॉक करें" if lang == "hi"
                else ("Microsoft Office 365 — બધા 22 પેજ અનલોક કરો" if lang == "gu" else "Microsoft Office 365 — Unlock Full 22 Pages")
            )
            p_sub = (
                "सिर्फ ₹22 (₹1 प्रति पेज) में पूरा 22-पेज PDF डाउनलोड करें" if lang == "hi"
                else ("માત્ર ₹22 (₹1 પ્રતિ પેજ) માં સંપૂર્ણ 22-પેજ PDF ડાઉનલોડ કરો" if lang == "gu" else "Get the complete ad-free 22-page study guide for ₹22 (₹1/page)")
            )
        else:
            from pdf_22p_engine import clean_paid_text
            raw_blocks = [b for b in pdata["blocks"] if b.get("type") not in ("free_cta", "upgrade_cta")]
            blocks_html = "".join(render_o365_block(b, cta_src, lang) for b in raw_blocks)
            p_kicker = clean_paid_text(pdata["kicker"])
            p_title = clean_paid_text(pdata["title"])
            p_sub = clean_paid_text(pdata["subtitle"])
            if not is_preview:
                blocks_html = clean_paid_text(blocks_html)

        if theme == "minimalist":
            if lang == "hi":
                top_brand = "RTechLab · Office 365 (22-पेज कम्प्लीट एडिशन)"
                page_lbl = f"पेज {pnum} / {total_pages}"
                min_foot = "Office 365 Mastery · ₹22 डेस्क एडिशन (₹1/Page)"
            elif lang == "gu":
                top_brand = "RTechLab · Office 365 (22-પેજ કમ્પ્લીટ એડિશન)"
                page_lbl = f"પેજ {pnum} / {total_pages}"
                min_foot = "Office 365 Mastery · ₹22 ડેસ્ક એડિશન (₹1/Page)"
            else:
                top_brand = "RTechLab · Office 365 2027 (22-Page Complete Edition)"
                page_lbl = f"Page {pnum} / {total_pages}"
                min_foot = "Microsoft Office 365 Mastery · ₹22 Desk Edition (₹1/Page)"

            header_html = f'''
            <div class="top-header">
              <span class="brand">{top_brand}</span>
              <span class="url">rtechlab.vercel.app/notes</span>
            </div>
            <div class="page-head">
              <div class="kicker">{p_kicker}</div>
              <div class="h1">{p_title}</div>
              <div class="subtitle">{p_sub}</div>
            </div>'''
            footer_html = f'''
            <div class="bot-footer">
              <span>{min_foot}</span>
              <span class="pg">{page_lbl}</span>
            </div>'''
        else:
            cartoon_svg = dual.CARTOONS.get(pdata.get("cartoon", "default"), dual.CARTOONS["default"])
            if lang == "hi":
                p_badge = f"पेज<br>{pnum} / {total_pages}"
                foot_txt = "⬇ सभी 22 पेजेस अनलॉक करें (₹22)" if is_preview else "RTechLab Office 365 22-पेज हैंडरिटन एडिशन"
            elif lang == "gu":
                p_badge = f"પેજ<br>{pnum} / {total_pages}"
                foot_txt = "⬇ બધા 22 પેજ અનલોક કરો (₹22)" if is_preview else "RTechLab Office 365 22-પેજ હેન્ડરિટન એડિશન"
            else:
                p_badge = f"Page<br>{pnum} / {total_pages}"
                foot_txt = "⬇ Unlock Full 22 Pages (₹22)" if is_preview else "RTechLab Office 365 22-Page Handwritten Edition"

            header_html = f'''
            <div class="top-bar">
              <div class="page-badge">{p_badge}</div>
              <div class="title-wrap">
                <div class="main-title">{p_title}</div><br>
                <div class="sub-pill">✦ {p_sub} ✦</div>
              </div>
              {cartoon_svg}
            </div>'''
            footer_html = f'''
            <div class="footer-banner">
              <span>{foot_txt}</span>
              <span class="footer-pill">rtechlab.vercel.app/notes</span>
            </div>'''

        density = (
            "compact"
            if pnum in (2, 4, 5, 10, 15, 21, 22)
            else ("normal" if pnum in (3, 6, 7, 8, 9, 11, 13, 16) else "ultra")
        )
        html_pages.append(
            f'<section class="sheet {density}">{paper_svg}{spiral}'
            f'<div class="watermark">RTechLab · rtechlab.vercel.app/notes</div>'
            f'{header_html}<div class="content">{blocks_html}</div>{footer_html}</section>'
        )

    dual.IMAGES_MAP = orig_images
    dual.FREE_PAGE_5_CTA = orig_cta
    return f'<!DOCTYPE html><html><head><meta charset="UTF-8"><style>{css}</style></head><body>{"".join(html_pages)}</body></html>'


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("en", "minimalist", False, "Office-365-22Page-Minimalist-English.pdf"),
        ("en", "minimalist", True, "Office-365-5Page-Free-Preview-Minimalist-English.pdf"),
        ("en", "handwritten", False, "Office-365-22Page-Handwritten-English.pdf"),
        ("en", "handwritten", True, "Office-365-5Page-Free-Preview-Handwritten-English.pdf"),
        ("hi", "minimalist", False, "Office-365-22Page-Minimalist-Hindi.pdf"),
        ("hi", "minimalist", True, "Office-365-5Page-Free-Preview-Minimalist-Hindi.pdf"),
        ("hi", "handwritten", False, "Office-365-22Page-Handwritten-Hindi.pdf"),
        ("hi", "handwritten", True, "Office-365-5Page-Free-Preview-Handwritten-Hindi.pdf"),
        ("gu", "minimalist", False, "Office-365-22Page-Minimalist-Gujarati.pdf"),
        ("gu", "minimalist", True, "Office-365-5Page-Free-Preview-Minimalist-Gujarati.pdf"),
        ("gu", "handwritten", False, "Office-365-22Page-Handwritten-Gujarati.pdf"),
        ("gu", "handwritten", True, "Office-365-5Page-Free-Preview-Handwritten-Gujarati.pdf"),
    ]

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        for lang, theme, is_prev, fname in jobs:
            html_file = WORK_DIR / f"_tmp_o365_{lang}_{theme}_{'prev' if is_prev else 'full'}.html"
            html_file.write_text(build_o365_html(lang, theme, is_prev), encoding="utf-8")
            out_pdf = OUT_DIR / fname
            page.goto(html_file.as_uri(), wait_until="networkidle")
            # Auto-balance every content page (2..22) to 90-96% vertical fill with zero overflow
            page.evaluate("""() => {
              for (const sheet of document.querySelectorAll('.sheet')) {
                if (sheet.classList.contains('cover')) continue;
                const content = sheet.querySelector('.content');
                if (!content || !content.lastElementChild) continue;
                const avail = content.clientHeight;
                for (let step = 0; step < 18; step++) {
                  const used = content.lastElementChild.getBoundingClientRect().bottom - content.getBoundingClientRect().top;
                  if (used >= avail * 0.90 || content.scrollHeight > avail + 1) break;
                  const cs = getComputedStyle(content);
                  const curGap = parseFloat(cs.gap) || 10;
                  const curLh = parseFloat(content.style.lineHeight) || 1.38;
                  const tds = [...content.querySelectorAll('table.tbl td, table.tbl th')];
                  const boxes = [...content.querySelectorAll('.callout, .dyk, .f-step, .flow-row, .card')];
                  const imgs = [...content.querySelectorAll('.content img')].filter(
                    img => !img.closest('.author-card') && !img.closest('.qr-grid') && !img.closest('.upgrade-cta')
                  );
                  const prevTds = tds.map(el => [el.style.paddingTop, el.style.paddingBottom]);
                  const prevBoxes = boxes.map(el => [el.style.paddingTop, el.style.paddingBottom]);
                  const prevImgs = imgs.map(el => el.style.maxHeight);

                  content.style.gap = Math.min(curGap + 2.5, 36) + 'px';
                  content.style.lineHeight = Math.min(curLh + 0.03, 1.62).toFixed(2);
                  for (const td of tds) {
                    const pt = parseFloat(getComputedStyle(td).paddingTop) || 6;
                    const np = Math.min(pt + 1.6, 24) + 'px';
                    td.style.paddingTop = np;
                    td.style.paddingBottom = np;
                  }
                  for (const box of boxes) {
                    const pt = parseFloat(getComputedStyle(box).paddingTop) || 8;
                    const np = Math.min(pt + 1.6, 24) + 'px';
                    box.style.paddingTop = np;
                    box.style.paddingBottom = np;
                  }
                  for (const img of imgs) {
                    const mh = parseFloat(img.style.maxHeight) || 160;
                    img.style.maxHeight = Math.min(mh + 10, 240) + 'px';
                  }
                  if (content.scrollHeight > avail + 1) {
                    content.style.gap = curGap + 'px';
                    content.style.lineHeight = curLh.toFixed(2);
                    tds.forEach((el, i) => { el.style.paddingTop = prevTds[i][0]; el.style.paddingBottom = prevTds[i][1]; });
                    boxes.forEach((el, i) => { el.style.paddingTop = prevBoxes[i][0]; el.style.paddingBottom = prevBoxes[i][1]; });
                    imgs.forEach((el, i) => { el.style.maxHeight = prevImgs[i]; });
                    break;
                  }
                }
              }
            }""")
            page.pdf(
                path=str(out_pdf),
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
            )
            pages_cnt = len(fitz.open(out_pdf))
            print(f"Built {fname}: {pages_cnt} pages ({out_pdf.stat().st_size // 1024} KB)")
        browser.close()

    # Export 2-page previews (Page 2 Index + Page 10 Dynamic Arrays) for EN, HI, GU
    lang_map = [("en", "English", ROOT / "public" / "previews" / "o365_22"),
                ("hi", "Hindi", ROOT / "public" / "previews" / "o365_22" / "hi"),
                ("gu", "Gujarati", ROOT / "public" / "previews" / "o365_22" / "gu")]
    for lang_code, lang_name, prev_dir in lang_map:
        prev_dir.mkdir(parents=True, exist_ok=True)
        for prefix, theme_name in [("min", "Minimalist"), ("hw", "Handwritten")]:
            pdf_doc = fitz.open(OUT_DIR / f"Office-365-22Page-{theme_name}-{lang_name}.pdf")
            for p_idx, tag in [(1, "p2"), (9, "p10")]:
                pdf_doc[p_idx].get_pixmap(dpi=130).save(prev_dir / f"{prefix}-{tag}.png")
        print(f"Exported 4 preview PNGs in {prev_dir}")


if __name__ == "__main__":
    main()
