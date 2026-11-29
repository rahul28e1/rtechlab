#!/usr/bin/env python3
"""
Build ALL 8 Hindi & Gujarati Tally Prime PDFs (22-Page Full + 5-Page Free Preview)
in BOTH themes (2-Color Minimalist & Pure-White Handwritten Notebook),
plus export 2-Page Preview PNGs into public/previews/tally22/hi and /gu.
"""

from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz

import build_tally_22p_dual as dual
from tally_22p_hi_gu_data import (
    PAGES_DATA_HI,
    FREE_PAGE_5_CTA_HI,
    PAGES_DATA_GU,
    FREE_PAGE_5_CTA_GU,
)

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "downloads"
PREV_DIR = ROOT / "public" / "previews" / "tally22"
WORK_DIR = ROOT / "scripts"


def build_lang_html(lang: str, theme: str, is_preview: bool) -> str:
    pages_src = PAGES_DATA_HI if lang == "hi" else PAGES_DATA_GU
    cta_src = FREE_PAGE_5_CTA_HI if lang == "hi" else FREE_PAGE_5_CTA_GU

    # Temporarily swap FREE_PAGE_5_CTA in dual module for render_upgrade_cta()
    orig_cta = dual.FREE_PAGE_5_CTA
    dual.FREE_PAGE_5_CTA = cta_src

    pages_subset = pages_src[:5] if is_preview else pages_src
    total_pages = 5 if is_preview else 22

    font_import = (
        "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=JetBrains+Mono:wght@500;700&family=Noto+Sans+Devanagari:wght@400;600;700;800&family=Noto+Sans+Gujarati:wght@400;600;700;800&display=swap');"
    )
    if theme == "minimalist":
        css = font_import + dual.MINIMALIST_CSS.replace(
            "'Inter', 'Segoe UI', sans-serif",
            "'Noto Sans Devanagari', 'Noto Sans Gujarati', 'Nirmala UI', 'Inter', sans-serif",
        )
    else:
        css = font_import + dual.HANDWRITTEN_CSS.replace(
            "'Patrick Hand', 'Comic Sans MS', cursive, sans-serif",
            "'Noto Sans Devanagari', 'Noto Sans Gujarati', 'Nirmala UI', 'Patrick Hand', sans-serif",
        )

    spiral = '<div class="spiral">' + ('<div class="ring"></div>' * 24) + '</div>' if theme == "handwritten" else ""
    paper_svg = ""
    if theme == "handwritten":
        h_lines = "".join(
            f'<line x1="0" y1="{y}" x2="794" y2="{y}" stroke="#e2e8f0" stroke-width="1"/>'
            for y in range(24, 1122, 23)
        )
        paper_svg = (
            '<svg class="paper-svg" viewBox="0 0 794 1123" preserveAspectRatio="none">'
            '<rect width="794" height="1123" fill="#ffffff"/>'
            f'{h_lines}'
            '<line x1="41" y1="0" x2="41" y2="1123" stroke="#93c5fd" stroke-width="1.5"/>'
            '</svg>'
        )

    html_pages = []
    for pdata in pages_subset:
        pnum = pdata["page"]
        if pdata.get("type") == "cover":
            html_pages.append(
                f'<section class="sheet cover"><img src="{dual.COVER_URI}" style="width:210mm;height:297mm;object-fit:cover;display:block;"></section>'
            )
            continue

        if is_preview and pnum == 5:
            from pdf_22p_engine import render_full_page_5_promo
            blocks_html = render_full_page_5_promo(
                {**cta_src, "btn_text": cta_src["cta"], "url": f"https://rtechlab.vercel.app/notes?book=tally&plan=cheatsheet&lang={lang}"},
                "Tally Prime 2027",
                "Tally Certified Trainer (TCT)",
                lang,
            )
            p_kicker = "पेज 05 · अनलॉक व लेखक डेस्क" if lang == "hi" else "પેજ 05 · અનલોક અને લેખક ડેસ્ક"
            p_title = "Tally Prime 2027 — पूरे 22 पेजेस अनलॉक करें" if lang == "hi" else "Tally Prime 2027 — બધા 22 પેજ અનલોક કરો"
            p_sub = "सिर्फ ₹22 (₹1 प्रति पेज) में पूरा 22-पेज PDF डाउनलोड करें" if lang == "hi" else "માત્ર ₹22 (₹1 પ્રતિ પેજ) માં સંપૂર્ણ 22-પેજ PDF ડાઉનલોડ કરો"
        else:
            blocks_html = "\n".join(dual.render_block(b) for b in pdata["blocks"])
            if pdata.get("is_last"):
                blocks_html += "\n" + dual.render_author_desk()
            p_kicker = pdata["kicker"].replace(" (फ्री सैंपल अंत)", "").replace(" (ફ્રી સેમ્પલ અંત)", "")
            p_title = pdata["title"].replace(" (फ्री सैंपल अंत)", "").replace(" (ફ્રી સેમ્પલ અંત)", "")
            p_sub = pdata["subtitle"]
            if not is_preview:
                blocks_html = blocks_html.replace(" (फ्री सैंपल)", "").replace(" (ફ્રી સેમ્પલ)", "")

        if theme == "minimalist":
            ed_lbl = "(फ्री 5-पेज प्रिव्यू)" if lang == "hi" else "(ફ્રી 5-પેજ પ્રિવ્યુ)"
            full_lbl = "(22-पेज कम्प्लीट एडिशन)" if lang == "hi" else "(22-પેજ કમ્પ્લીટ એડિશન)"
            page_lbl = f"पेज {pnum} / {total_pages}" if lang == "hi" else f"પેજ {pnum} / {total_pages}"
            header_html = f'''
            <div class="top-header">
              <span><span class="brand">RTechLab</span> · Tally Prime 2027 {ed_lbl if is_preview else full_lbl}</span>
              <span class="url">rtechlab.vercel.app/notes</span>
            </div>
            <div class="page-head">
              <div class="kicker">{p_kicker}</div>
              <div class="h1">{p_title}</div>
              <div class="subtitle">{p_sub}</div>
            </div>'''
            min_foot = "Tally Prime Mastery · ₹22 डेस्क एडिशन (₹1/Page)" if lang == "hi" else "Tally Prime Mastery · ₹22 ડેસ્ક એડિશન (₹1/Page)"
            footer_html = f'''
            <div class="bot-footer">
              <span>{min_foot}</span>
              <span class="pg">{page_lbl}</span>
            </div>'''
        else:
            cartoon_svg = dual.CARTOONS.get(pdata.get("cartoon", "default"), dual.CARTOONS["default"])
            p_badge = f"पेज<br>{pnum} / {total_pages}" if lang == "hi" else f"પેજ<br>{pnum} / {total_pages}"
            foot_txt = (
                ("⬇ सभी 22 पेजेस अनलॉक करें (₹22)" if is_preview else "RTechLab Tally Prime 22-पेज हैंडरिटन एडिशन")
                if lang == "hi"
                else ("⬇ બધા 22 પેજ અનલોક કરો (₹22)" if is_preview else "RTechLab Tally Prime 22-પેજ હેન્ડરિટન એડિશન")
            )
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
            if pnum in (2, 4, 5, 11, 14, 18)
            else ("normal" if pnum in (3, 6, 7, 8, 13, 17, 21) else "ultra")
        )
        html_pages.append(
            f'<section class="sheet {density}">{paper_svg}{spiral}'
            f'<div class="watermark">RTechLab · rtechlab.vercel.app/notes</div>'
            f'{header_html}<div class="content">{blocks_html}</div>{footer_html}</section>'
        )

    dual.FREE_PAGE_5_CTA = orig_cta
    return f'<!DOCTYPE html><html><head><meta charset="UTF-8"><style>{css}</style></head><body>{"".join(html_pages)}</body></html>'


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("hi", "minimalist", False, "Tally-Prime-22Page-Minimalist-Hindi.pdf"),
        ("hi", "minimalist", True, "Tally-Prime-5Page-Free-Preview-Minimalist-Hindi.pdf"),
        ("hi", "handwritten", False, "Tally-Prime-22Page-Handwritten-Hindi.pdf"),
        ("hi", "handwritten", True, "Tally-Prime-5Page-Free-Preview-Handwritten-Hindi.pdf"),
        ("gu", "minimalist", False, "Tally-Prime-22Page-Minimalist-Gujarati.pdf"),
        ("gu", "minimalist", True, "Tally-Prime-5Page-Free-Preview-Minimalist-Gujarati.pdf"),
        ("gu", "handwritten", False, "Tally-Prime-22Page-Handwritten-Gujarati.pdf"),
        ("gu", "handwritten", True, "Tally-Prime-5Page-Free-Preview-Handwritten-Gujarati.pdf"),
    ]

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        for lang, theme, is_prev, fname in jobs:
            html_file = WORK_DIR / f"_tmp_tally_{lang}_{theme}_{'prev' if is_prev else 'full'}.html"
            html_file.write_text(build_lang_html(lang, theme, is_prev), encoding="utf-8")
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

    # Export 2-page previews for Hindi & Gujarati
    for lang in ("hi", "gu"):
        lang_dir = PREV_DIR / lang
        lang_dir.mkdir(parents=True, exist_ok=True)
        lname = "Hindi" if lang == "hi" else "Gujarati"
        dm = fitz.open(OUT_DIR / f"Tally-Prime-22Page-Minimalist-{lname}.pdf")
        dh = fitz.open(OUT_DIR / f"Tally-Prime-22Page-Handwritten-{lname}.pdf")
        dm[1].get_pixmap(dpi=120).save(str(lang_dir / "min-p2.png"))
        dm[10].get_pixmap(dpi=120).save(str(lang_dir / "min-p11.png"))
        dh[1].get_pixmap(dpi=120).save(str(lang_dir / "hw-p2.png"))
        dh[10].get_pixmap(dpi=120).save(str(lang_dir / "hw-p11.png"))
        print(f"Exported 4 preview PNGs in {lang_dir}")


if __name__ == "__main__":
    main()
