#!/usr/bin/env python3
"""
Shared 22-Page Dual-Style PDF Engine for RTechLab (English, Hindi, Gujarati).
Targets 95-98% vertical A4 fill with zero overflow, pure-white SVG-ruled paper,
full-bleed covers, Page 5 social CTA, and Page 22 Author & QR Desk.
"""

from pathlib import Path
import fitz
from playwright.sync_api import sync_playwright
import build_tally_22p_dual as dual

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "downloads"
WORK_DIR = ROOT / "scripts"


def build_cover_html(cover_uri: str, alt: str) -> str:
    return f"""
    <section class="sheet cover" style="padding:0;margin:0;width:210mm;height:297mm;overflow:hidden;">
      <img src="{cover_uri}" alt="{alt}" style="width:100%;height:100%;object-fit:cover;object-position:center;display:block;"/>
    </section>
    """


def clean_paid_text(txt: str) -> str:
    for pat in (" (Free Finale)", " (Free)", " (फ्री सैंपल अंत)", " (फ्री सैंपल)", " (ફ્રી સેમ્પલ અંત)", " (ફ્રી સેમ્પલ)"):
        txt = txt.replace(pat, "")
    return txt


def render_full_page_5_promo(cta_src: dict, subject_title: str, trainer_role: str, lang: str) -> str:
    url = cta_src.get("url", "https://rtechlab.vercel.app/notes")
    badge = cta_src.get("badge", "5-PAGE FREE PREVIEW COMPLETE")
    headline = cta_src.get("headline", cta_src.get("title", "Unlock All 22 Pages for Just ₹22!"))
    sub = cta_src.get("sub", cta_src.get("subtitle", ""))
    btn_text = cta_src.get("btn_text", cta_src.get("btn", "Unlock Full 22 Pages — ₹22 →"))
    bullets_list = cta_src.get("bullets", [])
    bullets_html = "".join(f'<div style="font-size:12px;color:#E2E8F0;margin-top:4px;">✔ {b}</div>' for b in bullets_list)

    if lang == "hi":
        scan_lbl = "सीधे स्कैन करें या लिंक पर क्लिक करें"
        whats_in = "पूरे 22 पेजेस में क्या मिलेगा?"
        edition_info = "2-कलर मिनिमलिस्ट + शुद्ध सफेद हैंडरिटन नोटबुक · ₹1 प्रति पेज"
    elif lang == "gu":
        scan_lbl = "સીધું સ્કેન કરો અથવા લિંક પર ક્લિક કરો"
        whats_in = "બધા 22 પેજમાં શું મળશે?"
        edition_info = "2-કલર મિનિમલિસ્ટ + શુદ્ધ સફેદ હેન્ડરિટન નોટબુક · ₹1 પ્રતિ પેજ"
    else:
        scan_lbl = "Scan QR Codes or Click Any Link Below"
        whats_in = "What You Unlock in Pages 6–22"
        edition_info = "2-Color Minimalist + Pure White Handwritten Notebook · ₹1 Per Page"

    return f'''
    <div class="upgrade-cta" style="display:block;padding:18px 20px;border-radius:14px;">
      <div style="display:inline-block;background:#2563EB;color:#fff;font-size:10.5px;font-weight:800;padding:3px 10px;border-radius:999px;letter-spacing:0.06em;margin-bottom:8px;">{badge}</div>
      <div style="font-size:21px;font-weight:800;color:#FACC15;line-height:1.2;margin-bottom:6px;">{headline}</div>
      <div style="font-size:12.5px;color:#CBD5E1;margin-bottom:10px;">{edition_info}</div>
      <div style="background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.14);border-radius:10px;padding:10px 12px;margin-bottom:12px;">
        <div style="font-size:11.5px;font-weight:700;color:#93C5FD;margin-bottom:4px;">{whats_in}</div>
        <div style="font-size:12.5px;color:#F1F5F9;line-height:1.48;">{sub}</div>
        {bullets_html}
      </div>
      <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;">
        <a href="{url}" style="background:#FACC15;color:#0F172A;padding:10px 20px;border-radius:999px;font-size:13.5px;font-weight:800;text-decoration:none;display:inline-block;">{btn_text}</a>
        <span style="font-size:11px;color:#94A3B8;">🌐 rtechlab.vercel.app/notes</span>
      </div>
    </div>

    <div class="author-card" style="padding:12px 14px;">
      <img src="{dual.RAHUL_URI}" style="width:82px;height:82px;object-fit:cover;border-radius:10px;border:2px solid #2563EB;">
      <div style="flex:1;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <div><b style="font-size:15px;">Rahul Patel</b> <span style="background:#2563EB;color:#fff;font-size:10px;padding:2px 8px;border-radius:4px;font-weight:700;">Founder &amp; Systems Architect, RTechLab</span></div>
          <img src="{dual.LOGO_URI}" style="height:24px;">
        </div>
        <p style="font-size:11px;margin-top:4px;color:#475569;">{trainer_role} · CEH · CSCU · CompTIA Network+ &amp; CCNA · Director, IANT Computer Education, Palanpur · <b>10+ Years Experience · 3,000+ Students Trained</b></p>
        <p style="font-size:11.2px;margin-top:5px;font-style:italic;border-left:2.5px solid #2563EB;padding-left:8px;">"Technology Made Practical — Built in India so every student gets ₹2,200-grade clarity for ₹22 (₹1 per page)."</p>
      </div>
    </div>

    <div>
      <div class="sec-h">{scan_lbl}</div>
      <div class="qr-grid" style="padding:10px;">
        <div><a href="https://rtechlab.vercel.app/notes" style="text-decoration:none;color:inherit;"><img src="{dual.QR_TOOLS_URI}" style="width:86px;"><br><b style="font-size:10.5px;">rtechlab.vercel.app/notes</b></a></div>
        <div><a href="https://youtube.com/@RTechLabOfficial" style="text-decoration:none;color:inherit;"><img src="{dual.QR_YT_URI}" style="width:86px;"><br><b style="font-size:10.5px;">▶ @RTechLabOfficial</b></a></div>
        <div><a href="https://instagram.com/rtechlabofficial" style="text-decoration:none;color:inherit;"><img src="{dual.QR_IG_URI}" style="width:86px;"><br><b style="font-size:10.5px;">📸 @rtechlabofficial</b></a></div>
        <div><a href="https://wa.me/917646892094" style="text-decoration:none;color:inherit;"><img src="{dual.QR_WA_URI}" style="width:86px;"><br><b style="font-size:10.5px;">💬 +91 76468 92094</b></a></div>
      </div>
    </div>
    '''


def render_generic_block(blk: dict, cta_src: dict, lang: str, trainer_role: str, help_sub: str) -> str:
    btype = blk["type"]
    if btype == "flow":
        steps_html = []
        for idx, st in enumerate(blk["steps"]):
            if len(st) == 3:
                k, t, s = st
            else:
                k, t, s = f"Step {idx + 1}", st[0], st[1]
            hi = " hi" if idx % 2 == 1 else ""
            steps_html.append(
                f'<div class="f-step{hi}"><div class="s-k">{k}</div><div class="s-t">{t}</div><div class="s-s">{s}</div></div>'
            )
            if idx < len(blk["steps"]) - 1:
                steps_html.append('<div class="f-arr">→</div>')
        return f'<div><div class="sec-h">{blk["title"]}</div><div class="flow-box">{"".join(steps_html)}</div></div>'

    if btype == "qa_grid":
        items = blk["items"]
        mid = (len(items) + 1) // 2
        l_items = "".join(f'<p style="margin-bottom:6px;"><b>{q}</b> {a}</p>' for q, a in items[:mid])
        r_items = "".join(f'<p style="margin-bottom:6px;"><b>{q}</b> {a}</p>' for q, a in items[mid:])
        return f'''<div><div class="sec-h">{blk["title"]}</div>
        <div class="grid-2" style="font-size:13.2px;line-height:1.42;gap:14px;"><div>{l_items}</div><div>{r_items}</div></div></div>'''

    if btype == "code_block":
        lines_html = "<br>".join(blk["lines"])
        return f'''<div><div class="sec-h">{blk["title"]}</div>
        <pre style="background:#0F172A;color:#E2E8F0;padding:10px 12px;border-radius:8px;font-family:'JetBrains Mono',monospace;font-size:10.5px;line-height:1.48;white-space:pre-wrap;border:1px solid #334155;">{lines_html}</pre></div>'''

    if btype == "free_cta":
        url = cta_src["url"]
        return f'''
        <div class="upgrade-cta" style="display:block;margin-top:4px;">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;border-bottom:1px solid rgba(255,255,255,0.16);padding-bottom:8px;margin-bottom:8px;">
            <div style="display:flex;align-items:center;gap:9px;">
              <img src="{dual.RAHUL_URI}" style="width:40px;height:40px;border-radius:50%;object-fit:cover;border:1.5px solid #60A5FA;">
              <div>
                <div style="font-size:12px;font-weight:800;">Rahul Patel <span style="font-weight:500;color:#93C5FD;">· Founder, RTechLab</span></div>
                <div style="font-size:9.8px;color:#CBD5E1;">10+ Yrs Exp · 3,000+ Students · {trainer_role}</div>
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
        return f'''
        <div class="author-card">
          <img src="{dual.RAHUL_URI}" style="width:86px;height:86px;object-fit:cover;border-radius:8px;border:1.5px solid #2563EB;">
          <div style="flex:1;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <div><b style="font-size:14px;">Rahul Patel</b> <span style="background:#2563EB;color:#fff;font-size:9.5px;padding:1px 7px;border-radius:4px;font-weight:700;">Founder &amp; Systems Architect, RTechLab</span></div>
              <img src="{dual.LOGO_URI}" style="height:22px;">
            </div>
            <p style="font-size:10.5px;margin-top:3px;color:#475569;">{trainer_role} · CEH · CSCU · CompTIA Network+ &amp; CCNA · Director, IANT Computer Education, Palanpur · <b>10+ Years Experience · 3,000+ Students Trained</b></p>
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


def build_subject_html(
    pages_src: list,
    cta_src: dict,
    cover_uri: str,
    subject_title: str,
    trainer_role: str,
    help_sub: str,
    lang: str,
    theme: str,
    is_preview: bool,
) -> str:
    if lang == "hi":
        font_import = "@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;600;700;800&display=swap');\n"
        body_font = "body { font-family: 'Noto Sans Devanagari', 'Inter', 'Segoe UI', sans-serif !important; }\n"
    elif lang == "gu":
        font_import = "@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Gujarati:wght@400;600;700;800&display=swap');\n"
        body_font = "body { font-family: 'Noto Sans Gujarati', 'Inter', 'Segoe UI', sans-serif !important; }\n"
    else:
        font_import = ""
        body_font = ""

    orig_cta = dual.FREE_PAGE_5_CTA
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
            html_pages.append(build_cover_html(cover_uri, subject_title))
            continue

        if is_preview and pnum == 5:
            blocks_html = render_full_page_5_promo(cta_src, subject_title, trainer_role, lang)
            p_kicker = (
                "पेज 05 · अनलॉक व लेखक डेस्क" if lang == "hi"
                else ("પેજ 05 · અનલોક અને લેખક ડેસ્ક" if lang == "gu" else "Page 05 · Unlock Full 22 Pages & Author Desk")
            )
            p_title = (
                f"{subject_title} — पूरे 22 पेजेस अनलॉक करें" if lang == "hi"
                else (f"{subject_title} — બધા 22 પેજ અનલોક કરો" if lang == "gu" else f"{subject_title} — Unlock Full 22 Pages")
            )
            p_sub = (
                "सिर्फ ₹22 (₹1 प्रति पेज) में पूरा 22-पेज PDF डाउनलोड करें" if lang == "hi"
                else ("માત્ર ₹22 (₹1 પ્રતિ પેજ) માં સંપૂર્ણ 22-પેજ PDF ડાઉનલોડ કરો" if lang == "gu" else "Get the complete ad-free 22-page study guide for ₹22 (₹1/page)")
            )
        else:
            raw_blocks = [b for b in pdata["blocks"] if b.get("type") not in ("free_cta", "upgrade_cta")]
            blocks_html = "".join(render_generic_block(b, cta_src, lang, trainer_role, help_sub) for b in raw_blocks)
            p_kicker = clean_paid_text(pdata["kicker"])
            p_title = clean_paid_text(pdata["title"])
            p_sub = clean_paid_text(pdata["subtitle"])
            if not is_preview:
                blocks_html = clean_paid_text(blocks_html)

        if theme == "minimalist":
            if lang == "hi":
                top_brand = f"RTechLab · {subject_title} (22-पेज कम्प्लीट एडिशन)"
                page_lbl = f"पेज {pnum} / {total_pages}"
                min_foot = f"{subject_title} · ₹22 डेस्क एडिशन (₹1/Page)"
            elif lang == "gu":
                top_brand = f"RTechLab · {subject_title} (22-પેજ કમ્પ્લીટ એડિशन)"
                top_brand = f"RTechLab · {subject_title} (22-પેજ કમ્પ્લીટ એડિશન)"
                page_lbl = f"પેજ {pnum} / {total_pages}"
                min_foot = f"{subject_title} · ₹22 ડેસ્ક એડિશન (₹1/Page)"
            else:
                top_brand = f"RTechLab · {subject_title} (22-Page Complete Edition)"
                page_lbl = f"Page {pnum} / {total_pages}"
                min_foot = f"{subject_title} · ₹22 Desk Edition (₹1/Page)"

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
                foot_txt = "⬇ सभी 22 पेजेस अनलॉक करें (₹22)" if is_preview else f"RTechLab {subject_title} 22-पेज हैंडरिटन एडिशन"
            elif lang == "gu":
                p_badge = f"પેજ<br>{pnum} / {total_pages}"
                foot_txt = "⬇ બધા 22 પેજ અનલોક કરો (₹22)" if is_preview else f"RTechLab {subject_title} 22-પેજ હેન્ડરિટન એડિશન"
            else:
                p_badge = f"Page<br>{pnum} / {total_pages}"
                foot_txt = "⬇ Unlock Full 22 Pages (₹22)" if is_preview else f"RTechLab {subject_title} 22-Page Handwritten Edition"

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
            if pnum in (2, 4, 5, 21, 22)
            else ("normal" if pnum in (3, 6, 7, 8, 9, 10, 11, 13, 16) else "ultra")
        )
        html_pages.append(
            f'<section class="sheet {density}">{paper_svg}{spiral}'
            f'<div class="watermark">RTechLab · rtechlab.vercel.app/notes</div>'
            f'{header_html}<div class="content">{blocks_html}</div>{footer_html}</section>'
        )

    dual.FREE_PAGE_5_CTA = orig_cta
    return f'<!DOCTYPE html><html><head><meta charset="UTF-8"><style>{css}</style></head><body>{"".join(html_pages)}</body></html>'


AUTO_BALANCE_JS = """() => {
  const fills = [];
  for (const sheet of document.querySelectorAll('.sheet')) {
    if (sheet.classList.contains('cover')) continue;
    const content = sheet.querySelector('.content');
    if (!content || !content.lastElementChild) continue;
    const avail = content.clientHeight;
    for (let step = 0; step < 26; step++) {
      const used = content.lastElementChild.getBoundingClientRect().bottom - content.getBoundingClientRect().top;
      if (used >= avail * 0.955 || content.scrollHeight > avail + 1) break;
      const cs = getComputedStyle(content);
      const curGap = parseFloat(cs.gap) || 10;
      const curLh = parseFloat(content.style.lineHeight) || 1.38;
      const tds = [...content.querySelectorAll('table.tbl td, table.tbl th')];
      const boxes = [...content.querySelectorAll('.callout, .dyk, .f-step, .flow-row, .card, pre')];
      const ps = [...content.querySelectorAll('.grid-2 p')];
      const prevTds = tds.map(el => [el.style.paddingTop, el.style.paddingBottom]);
      const prevBoxes = boxes.map(el => [el.style.paddingTop, el.style.paddingBottom]);
      const prevPs = ps.map(el => el.style.marginBottom);

      content.style.gap = Math.min(curGap + 2.5, 42) + 'px';
      content.style.lineHeight = Math.min(curLh + 0.03, 1.66).toFixed(2);
      for (const td of tds) {
        const pt = parseFloat(getComputedStyle(td).paddingTop) || 6;
        const np = Math.min(pt + 1.6, 26) + 'px';
        td.style.paddingTop = np;
        td.style.paddingBottom = np;
      }
      for (const box of boxes) {
        const pt = parseFloat(getComputedStyle(box).paddingTop) || 8;
        const np = Math.min(pt + 1.6, 26) + 'px';
        box.style.paddingTop = np;
        box.style.paddingBottom = np;
      }
      for (const p of ps) {
        const mb = parseFloat(getComputedStyle(p).marginBottom) || 5;
        p.style.marginBottom = Math.min(mb + 1.2, 14) + 'px';
      }
      if (content.scrollHeight > avail + 1) {
        content.style.gap = curGap + 'px';
        content.style.lineHeight = curLh.toFixed(2);
        tds.forEach((el, i) => { el.style.paddingTop = prevTds[i][0]; el.style.paddingBottom = prevTds[i][1]; });
        boxes.forEach((el, i) => { el.style.paddingTop = prevBoxes[i][0]; el.style.paddingBottom = prevBoxes[i][1]; });
        ps.forEach((el, i) => { el.style.marginBottom = prevPs[i]; });
        break;
      }
    }
    const finalUsed = content.lastElementChild.getBoundingClientRect().bottom - content.getBoundingClientRect().top;
    if (finalUsed < avail * 0.95 && content.scrollHeight <= avail + 1) {
      const tdsAll = [...content.querySelectorAll('table.tbl td, table.tbl th')];
      const boxesAll = [...content.querySelectorAll('.callout, .dyk, .f-step, pre')];
      let curUsed = finalUsed;
      for (let extra = 0; extra < 65 && curUsed < avail * 0.955; extra++) {
        const prevTdP = tdsAll.map(el => [el.style.paddingTop, el.style.paddingBottom, el.style.fontSize, el.style.lineHeight]);
        const prevBoxP = boxesAll.map(el => [el.style.paddingTop, el.style.paddingBottom, el.style.fontSize, el.style.lineHeight]);
        for (const td of tdsAll) {
          const pt = parseFloat(getComputedStyle(td).paddingTop) || 10;
          td.style.paddingTop = (pt + 3.5) + 'px';
          td.style.paddingBottom = (pt + 3.5) + 'px';
          const fs = parseFloat(getComputedStyle(td).fontSize) || 12;
          if (fs < 16.5) td.style.fontSize = (fs + 0.35) + 'px';
          const lh = parseFloat(td.style.lineHeight) || 1.38;
          if (lh < 1.85) td.style.lineHeight = (lh + 0.04).toFixed(2);
        }
        for (const box of boxesAll) {
          const pt = parseFloat(getComputedStyle(box).paddingTop) || 10;
          box.style.paddingTop = (pt + 4.0) + 'px';
          box.style.paddingBottom = (pt + 4.0) + 'px';
          const fs = parseFloat(getComputedStyle(box).fontSize) || 11.5;
          if (fs < 15.8) box.style.fontSize = (fs + 0.35) + 'px';
          const lh = parseFloat(box.style.lineHeight) || 1.42;
          if (lh < 2.1) box.style.lineHeight = (lh + 0.05).toFixed(2);
        }
        if (content.scrollHeight > avail + 1) {
          tdsAll.forEach((el, i) => {
            el.style.paddingTop = prevTdP[i][0]; el.style.paddingBottom = prevTdP[i][1];
            el.style.fontSize = prevTdP[i][2]; el.style.lineHeight = prevTdP[i][3];
          });
          boxesAll.forEach((el, i) => {
            el.style.paddingTop = prevBoxP[i][0]; el.style.paddingBottom = prevBoxP[i][1];
            el.style.fontSize = prevBoxP[i][2]; el.style.lineHeight = prevBoxP[i][3];
          });
          break;
        }
        curUsed = content.lastElementChild.getBoundingClientRect().bottom - content.getBoundingClientRect().top;
      }
      if (curUsed < avail * 0.94 && content.children.length > 1 && content.scrollHeight <= avail + 1) {
        content.style.justifyContent = 'space-between';
      }
    }
    const afterUsed = content.lastElementChild.getBoundingClientRect().bottom - content.getBoundingClientRect().top;
    fills.push(Math.round((afterUsed / avail) * 100));
  }
  return { min: Math.min(...fills), max: Math.max(...fills) };
}"""


def build_subject_pdfs(
    slug: str,
    pdf_prefix: str,
    preview_folder: str,
    sample2_idx: int,
    sample2_tag: str,
    cover_filename: str,
    subject_title: str,
    trainer_role: str,
    pages_by_lang: dict,
    ctas_by_lang: dict,
    help_by_lang: dict,
) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cover_uri = (ROOT / "public" / "images" / "covers" / cover_filename).as_uri()
    jobs = [
        ("en", "minimalist", False, f"{pdf_prefix}-22Page-Minimalist-English.pdf"),
        ("en", "minimalist", True, f"{pdf_prefix}-5Page-Free-Preview-Minimalist-English.pdf"),
        ("en", "handwritten", False, f"{pdf_prefix}-22Page-Handwritten-English.pdf"),
        ("en", "handwritten", True, f"{pdf_prefix}-5Page-Free-Preview-Handwritten-English.pdf"),
        ("hi", "minimalist", False, f"{pdf_prefix}-22Page-Minimalist-Hindi.pdf"),
        ("hi", "minimalist", True, f"{pdf_prefix}-5Page-Free-Preview-Minimalist-Hindi.pdf"),
        ("hi", "handwritten", False, f"{pdf_prefix}-22Page-Handwritten-Hindi.pdf"),
        ("hi", "handwritten", True, f"{pdf_prefix}-5Page-Free-Preview-Handwritten-Hindi.pdf"),
        ("gu", "minimalist", False, f"{pdf_prefix}-22Page-Minimalist-Gujarati.pdf"),
        ("gu", "minimalist", True, f"{pdf_prefix}-5Page-Free-Preview-Minimalist-Gujarati.pdf"),
        ("gu", "handwritten", False, f"{pdf_prefix}-22Page-Handwritten-Gujarati.pdf"),
        ("gu", "handwritten", True, f"{pdf_prefix}-5Page-Free-Preview-Handwritten-Gujarati.pdf"),
    ]

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        for lang, theme, is_prev, fname in jobs:
            html_file = WORK_DIR / f"_tmp_{slug}_{lang}_{theme}_{'prev' if is_prev else 'full'}.html"
            html_file.write_text(
                build_subject_html(
                    pages_by_lang[lang],
                    ctas_by_lang[lang],
                    cover_uri,
                    subject_title,
                    trainer_role,
                    help_by_lang[lang],
                    lang,
                    theme,
                    is_prev,
                ),
                encoding="utf-8",
            )
            out_pdf = OUT_DIR / fname
            page.goto(html_file.as_uri(), wait_until="networkidle")
            stats = page.evaluate(AUTO_BALANCE_JS)
            page.pdf(
                path=str(out_pdf),
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
            )
            pages_cnt = len(fitz.open(out_pdf))
            print(f"Built {fname}: {pages_cnt}p ({out_pdf.stat().st_size // 1024} KB) fill={stats['min']}-{stats['max']}%")
        browser.close()

    lang_map = [
        ("en", "English", ROOT / "public" / "previews" / preview_folder),
        ("hi", "Hindi", ROOT / "public" / "previews" / preview_folder / "hi"),
        ("gu", "Gujarati", ROOT / "public" / "previews" / preview_folder / "gu"),
    ]
    for _, lang_name, prev_dir in lang_map:
        prev_dir.mkdir(parents=True, exist_ok=True)
        for prefix, theme_name in [("min", "Minimalist"), ("hw", "Handwritten")]:
            pdf_doc = fitz.open(OUT_DIR / f"{pdf_prefix}-22Page-{theme_name}-{lang_name}.pdf")
            pdf_doc[1].get_pixmap(dpi=130).save(prev_dir / f"{prefix}-p2.png")
            pdf_doc[sample2_idx].get_pixmap(dpi=130).save(prev_dir / f"{prefix}-{sample2_tag}.png")
        print(f"Exported 4 preview PNGs in {prev_dir}")
