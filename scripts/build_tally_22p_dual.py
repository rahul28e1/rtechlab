#!/usr/bin/env python3
"""
Build ALL 4 Tally Prime PDFs from the exact same Single-Source-of-Truth (`tally_22p_data.py`):
  1. Tally-Prime-22Page-Minimalist-English.pdf            (22 Pages · 2-Color Slate + Blue)
  2. Tally-Prime-5Page-Free-Preview-Minimalist-English.pdf (5 Pages · Free Sample + Upgrade CTA)
  3. Tally-Prime-22Page-Handwritten-English.pdf           (22 Pages · White Ruled Notebook + Cartoons)
  4. Tally-Prime-5Page-Free-Preview-Handwritten-English.pdf (5 Pages · Free Sample + Upgrade CTA)
"""

from pathlib import Path
from playwright.sync_api import sync_playwright
from tally_22p_data import PAGES_DATA, FREE_PAGE_5_CTA

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "downloads"
WORK_DIR = ROOT / "scripts"

COVER_URI = (ROOT / "public" / "images" / "covers" / "tally-22-cover.jpg").as_uri()
RAHUL_URI = (ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "07_SOURCE_FILES" / "02_BRAND_ASSETS" / "rahul-patel.jpg").as_uri()
LOGO_URI = (ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "07_SOURCE_FILES" / "02_BRAND_ASSETS" / "rtechlab-header-logo.png").as_uri()
QR_TOOLS_URI = (ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "07_SOURCE_FILES" / "02_BRAND_ASSETS" / "qr_rahul_portfolio.png").as_uri()
QR_YT_URI = (ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "07_SOURCE_FILES" / "02_BRAND_ASSETS" / "qr_youtube_rtechlab.png").as_uri()
QR_IG_URI = (ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "07_SOURCE_FILES" / "02_BRAND_ASSETS" / "qr_instagram_rtechlab.png").as_uri()
QR_WA_URI = (ROOT / "DIGITAL" / "GIT_GITHUB_22RS" / "07_SOURCE_FILES" / "02_BRAND_ASSETS" / "qr_whatsapp_community.png").as_uri()
IMG_GST_INVOICE_URI = (ROOT / "DIGITAL" / "TALLY_PRIME" / "02_BRAND_ASSETS" / "gst_invoice_structure.png").as_uri()
IMG_CHEQUE_URI = (ROOT / "DIGITAL" / "TALLY_PRIME" / "02_BRAND_ASSETS" / "bank_cheque_reconciliation.png").as_uri()
IMG_EXCEL_URI = (ROOT / "DIGITAL" / "OFFICE_365" / "07_SOURCE_FILES" / "02_BRAND_ASSETS" / "office_excel_desk.png").as_uri()

IMAGES_MAP = {
    "gst_invoice": IMG_GST_INVOICE_URI,
    "cheque": IMG_CHEQUE_URI,
    "excel_bill": IMG_EXCEL_URI,
}


CARTOONS = {
    "books": '<svg viewBox="0 0 80 56" width="54" height="40"><rect x="10" y="10" width="54" height="12" rx="3" fill="#dbeafe" stroke="#0f172a" stroke-width="1.8"/><rect x="14" y="23" width="52" height="12" rx="3" fill="#fde047" stroke="#0f172a" stroke-width="1.8"/><rect x="8" y="36" width="58" height="12" rx="3" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.8"/></svg>',
    "scale": '<svg viewBox="0 0 80 56" width="54" height="40"><line x1="40" y1="8" x2="40" y2="48" stroke="#0f172a" stroke-width="2.5"/><line x1="16" y1="18" x2="64" y2="18" stroke="#2563eb" stroke-width="2.5"/><path d="M12,34 Q20,42 28,34 Z" fill="#fde047" stroke="#0f172a" stroke-width="1.6"/><path d="M52,34 Q60,42 68,34 Z" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/></svg>',
    "tree": '<svg viewBox="0 0 80 56" width="54" height="40"><rect x="28" y="6" width="24" height="12" rx="3" fill="#fde047" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="18" x2="20" y2="34" stroke="#0f172a" stroke-width="1.8"/><line x1="40" y1="18" x2="60" y2="34" stroke="#0f172a" stroke-width="1.8"/><rect x="8" y="34" width="24" height="14" rx="3" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6"/><rect x="48" y="34" width="24" height="14" rx="3" fill="#dcfce7" stroke="#0f172a" stroke-width="1.6"/></svg>',
    "keyboard": '<svg viewBox="0 0 80 56" width="54" height="40"><rect x="8" y="14" width="64" height="30" rx="5" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><rect x="14" y="20" width="12" height="8" rx="2" fill="#fde047" stroke="#0f172a" stroke-width="1.2"/><rect x="30" y="20" width="12" height="8" rx="2" fill="#dbeafe" stroke="#0f172a" stroke-width="1.2"/><rect x="46" y="20" width="20" height="8" rx="2" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.2"/><rect x="18" y="32" width="44" height="6" rx="2" fill="#0f172a"/></svg>',
    "default": '<svg viewBox="0 0 80 56" width="54" height="40"><circle cx="40" cy="28" r="20" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/><text x="40" y="33" text-anchor="middle" font-size="14" font-weight="bold" fill="#2563eb">₹22</text></svg>',
}


MINIMALIST_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');
@page { size: A4 portrait; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Inter', 'Segoe UI', sans-serif; color: #0F172A; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.sheet {
  position: relative; width: 210mm; height: 297mm; overflow: hidden; page-break-after: always;
  background: #ffffff; padding: 14mm 15mm 12mm 15mm;
  display: flex; flex-direction: column; justify-content: space-between;
}
.sheet.cover { padding: 0; }
.sheet:last-child { page-break-after: auto; }
.watermark {
  position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%) rotate(-32deg);
  font-size: 56px; font-weight: 800; color: rgba(15, 23, 42, 0.038); letter-spacing: 4px;
  white-space: nowrap; pointer-events: none; z-index: 1;
}
.top-header {
  display: flex; justify-content: space-between; align-items: center;
  border-bottom: 0.75pt solid #CBD5E1; padding-bottom: 5px; margin-bottom: 8px;
  font-size: 9.5px; color: #475569; position: relative; z-index: 2;
}
.top-header .brand { font-weight: 700; color: #0F172A; }
.top-header .url { font-weight: 600; color: #2563EB; }
.page-head { position: relative; z-index: 2; margin-bottom: 10px; border-bottom: 1.5pt solid #0F172A; padding-bottom: 8px; }
.kicker { font-size: 9.5px; font-weight: 700; color: #2563EB; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 3px; }
.h1 { font-size: 22px; font-weight: 800; color: #0F172A; letter-spacing: -0.02em; line-height: 1.15; }
.subtitle { font-size: 11.5px; color: #475569; margin-top: 3px; line-height: 1.35; }
.content { flex: 1; display: flex; flex-direction: column; justify-content: flex-start; gap: 11px; position: relative; z-index: 2; }
.sec-h {
  font-size: 13px; font-weight: 700; color: #0F172A;
  border-left: 3.5px solid #2563EB; padding-left: 8px; margin-bottom: 5px;
}
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; align-items: stretch; }
table.tbl { width: 100%; border-collapse: collapse; font-size: 11px; }
table.tbl th {
  background: #F8FAFC; color: #0F172A; font-weight: 700; text-align: left;
  padding: 6px 8px; border-top: 1px solid #0F172A; border-bottom: 1.2px solid #0F172A;
}
table.tbl td { padding: 5.5px 8px; border-bottom: 0.6px solid #CBD5E1; vertical-align: top; line-height: 1.32; }
table.tbl tr:nth-child(even) td { background: #F8FAFC; }
code {
  font-family: 'JetBrains Mono', monospace; font-size: 9.8px;
  background: #EFF6FF; color: #2563EB; border: 0.5px solid #BFDBFE;
  padding: 0 4px; border-radius: 3px; font-weight: 600;
}
.flow-box { display: flex; align-items: center; gap: 6px; }
.f-step {
  flex: 1; border: 1px solid #0F172A; border-radius: 6px; padding: 8px 6px; text-align: center; background: #fff;
}
.f-step.hi { border: 1.5px solid #2563EB; background: #EFF6FF; }
.f-step .s-k { font-size: 9px; font-weight: 700; color: #2563EB; text-transform: uppercase; }
.f-step .s-t { font-size: 11.5px; font-weight: 700; color: #0F172A; margin: 2px 0; }
.f-step .s-s { font-size: 9.5px; color: #475569; }
.f-arr { font-size: 16px; font-weight: 700; color: #2563EB; }
.callout {
  background: #F8FAFC; border: 0.7px solid #CBD5E1; border-left: 3.5px solid #2563EB;
  border-radius: 4px; padding: 8px 11px; font-size: 11.2px; line-height: 1.4;
}
.dyk {
  background: #EFF6FF; border-left: 3.5px solid #2563EB;
  border-radius: 4px; padding: 8px 11px; font-size: 11px; line-height: 1.38; color: #0F172A;
}
.dyk .lbl { font-weight: 800; color: #2563EB; margin-right: 4px; }
.upgrade-cta {
  background: #0F172A; color: #fff; border-radius: 8px; padding: 11px 14px;
  border-left: 4px solid #2563EB; display: flex; justify-content: space-between; align-items: center; gap: 12px;
}
.upgrade-cta .btn {
  background: #2563EB; color: #fff; font-weight: 700; font-size: 11.5px;
  padding: 7px 12px; border-radius: 6px; white-space: nowrap;
}
.author-card {
  background: #F8FAFC; border: 0.8px solid #CBD5E1; border-left: 3.5px solid #2563EB;
  border-radius: 6px; padding: 10px 12px; display: flex; gap: 12px; align-items: center;
}
.qr-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; border: 0.8px solid #CBD5E1; border-radius: 6px; padding: 9px; text-align: center; }
.bot-footer {
  border-top: 0.75pt solid #CBD5E1; padding-top: 5px; margin-top: 8px;
  display: flex; justify-content: space-between; font-size: 9.5px; color: #475569; position: relative; z-index: 2;
}
.bot-footer .pg { font-weight: 700; color: #0F172A; }


.sheet.ultra .content { gap: 20px; }
.sheet.ultra table.tbl { font-size: 13.4px; }
.sheet.ultra table.tbl th { font-size: 13.4px; padding: 9px 10px; }
.sheet.ultra table.tbl td { padding: 12px 10px; line-height: 1.48; }
.sheet.ultra .callout, .sheet.ultra .dyk { padding: 14px 16px; font-size: 13.2px; line-height: 1.48; }
.sheet.ultra .f-step { padding: 14px 8px; }
.sheet.spacious .content { gap: 16px; }
.sheet.spacious table.tbl { font-size: 12.8px; }
.sheet.spacious table.tbl td { padding: 9.5px 9px; line-height: 1.42; }
.sheet.spacious .callout, .sheet.spacious .dyk { padding: 12px 14px; font-size: 12.6px; }
.sheet.spacious .f-step { padding: 12px 8px; }
.sheet.normal .content { gap: 12px; }
.sheet.normal table.tbl { font-size: 11.8px; }
.sheet.normal table.tbl td { padding: 7.5px 8px; }
.sheet.normal .callout, .sheet.normal .dyk { padding: 10px 12px; font-size: 11.8px; }
"""


HANDWRITTEN_CSS = """
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Patrick+Hand&display=swap');
@page { size: A4 portrait; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Patrick Hand', 'Comic Sans MS', cursive, sans-serif; color: #0f172a; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.sheet {
  position: relative; width: 210mm; height: 297mm; overflow: hidden; page-break-after: always;
  background: #ffffff;
  padding: 13px 16px 11px 52px;
  display: flex; flex-direction: column; justify-content: space-between;
}
.paper-svg {
  position: absolute; inset: 0; width: 210mm; height: 297mm; pointer-events: none; z-index: 0;
}
.sheet.cover { padding: 0; background-image: none; }
.sheet:last-child { page-break-after: auto; }
.spiral { position: absolute; left: 5px; top: 15px; bottom: 15px; width: 24px; display: flex; flex-direction: column; justify-content: space-between; pointer-events: none; z-index: 5; }
.ring { width: 22px; height: 10px; border-radius: 99px; border: 1.8px solid #475569; background: linear-gradient(90deg, #94a3b8 0%, #f1f5f9 45%, #475569 100%); }
.watermark {
  position: absolute; top: 50%; left: 52%; transform: translate(-50%, -50%) rotate(-30deg);
  font-size: 54px; font-weight: 700; color: rgba(15, 23, 42, 0.04); letter-spacing: 3px;
  white-space: nowrap; pointer-events: none; z-index: 1;
}
.top-bar { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 6px; position: relative; z-index: 2; }
.page-badge {
  background: #fffbeb; border: 2px solid #f59e0b; border-radius: 8px; padding: 2px 9px;
  font-size: 12.5px; font-weight: 700; color: #92400e; text-align: center; transform: rotate(-2deg);
}
.title-wrap { text-align: center; flex: 1; }
.main-title {
  display: inline-block; background: #fde047; color: #0f172a; font-size: 24px; font-weight: 700;
  padding: 2px 15px; border-radius: 10px; border: 2px solid #0f172a; box-shadow: 3px 3px 0 #0f172a; line-height: 1.1;
}
.sub-pill {
  display: inline-block; margin-top: 3px; background: #e0f2fe; border: 1.5px solid #0284c7;
  border-radius: 99px; padding: 1px 12px; font-size: 12.8px; font-weight: 700; color: #0c4a6e;
}
.content { flex: 1; display: flex; flex-direction: column; justify-content: flex-start; gap: 12px; position: relative; z-index: 2; padding-top: 4px; }
.sec-h {
  display: inline-block; font-size: 16px; font-weight: 700; color: #1e3a8a; background: #eff6ff;
  border: 1.5px solid #2563eb; padding: 2px 11px; border-radius: 7px; margin-bottom: 5px;
}
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; align-items: stretch; }
table.tbl { width: 100%; border-collapse: collapse; font-size: 14.6px; background: #fff; border: 1.6px solid #334155; }
table.tbl th { background: #0f172a; color: #fff; padding: 6.5px 9px; text-align: left; font-size: 14.6px; }
table.tbl td { padding: 6.5px 9px; border-bottom: 1px solid #cbd5e1; vertical-align: top; line-height: 1.35; }
table.tbl tr:nth-child(even) td { background: #f8fafc; }
code {
  font-family: 'JetBrains Mono', monospace; font-size: 11.4px;
  background: #e2e8f0; color: #0f172a; padding: 0 4px; border-radius: 4px; font-weight: 700;
}
.flow-box { display: flex; align-items: center; gap: 6px; background: #f8fbff; border: 1.6px solid #2563eb; border-radius: 10px; padding: 10px; }
.f-step { flex: 1; background: #fff; border: 1.6px solid #1e293b; border-radius: 8px; padding: 9px 5px; text-align: center; }
.f-step.hi { background: #eff6ff; border-color: #2563eb; }
.f-step .s-k { font-size: 12px; font-weight: 700; color: #2563eb; }
.f-step .s-t { font-size: 14.8px; font-weight: 700; color: #0f172a; }
.f-step .s-s { font-size: 12.5px; color: #475569; }
.f-arr { font-size: 21px; font-weight: 700; color: #2563eb; }
.callout {
  background: #f0fdf4; border: 1.6px solid #16a34a; border-radius: 9px; padding: 10px 13px; font-size: 14.4px; line-height: 1.38;
}
.dyk {
  background: #fefce8; border: 1.6px solid #eab308; border-radius: 9px; padding: 10px 13px; font-size: 14.2px; line-height: 1.38;
}
.dyk .lbl { font-weight: 700; color: #854d0e; margin-right: 4px; }
.upgrade-cta {
  background: #0f172a; color: #fff; border-radius: 10px; padding: 10px 14px;
  border: 2px solid #f59e0b; display: flex; justify-content: space-between; align-items: center; gap: 10px;
}
.upgrade-cta .btn {
  background: #fde047; color: #0f172a; font-weight: 700; font-size: 13.5px;
  padding: 6px 12px; border-radius: 99px; white-space: nowrap;
}
.author-card {
  background: #f8fafc; border: 1.8px solid #2563eb; border-radius: 10px; padding: 11px 13px;
  display: flex; gap: 12px; align-items: center;
}
.qr-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; background: #fff; border: 1.8px solid #334155; border-radius: 10px; padding: 8px; text-align: center; }
.footer-banner {
  background: #0f172a; color: #fff; border-radius: 99px; padding: 4px 14px;
  display: flex; align-items: center; justify-content: center; gap: 10px; font-size: 13px; font-weight: 700;
  margin-top: 6px; position: relative; z-index: 2;
}
.footer-pill { background: #fde047; color: #0f172a; padding: 1px 10px; border-radius: 99px; font-size: 12.5px; }


.sheet.ultra .content { gap: 20px; }
.sheet.ultra table.tbl { font-size: 17.2px; }
.sheet.ultra table.tbl th { font-size: 17.2px; padding: 9px 10px; }
.sheet.ultra table.tbl td { padding: 12.5px 10px; line-height: 1.48; }
.sheet.ultra .callout, .sheet.ultra .dyk { padding: 14px 16px; font-size: 16.6px; line-height: 1.48; }
.sheet.ultra .f-step { padding: 14px 7px; }
.sheet.ultra .f-step .s-t { font-size: 17px; }
.sheet.ultra .sec-h { font-size: 18px; }
.sheet.spacious .content { gap: 17px; }
.sheet.spacious table.tbl { font-size: 16.5px; }
.sheet.spacious table.tbl th { font-size: 16px; padding: 8px 10px; }
.sheet.spacious table.tbl td { padding: 9.5px 10px; line-height: 1.42; }
.sheet.spacious .callout, .sheet.spacious .dyk { padding: 12px 14px; font-size: 15.6px; line-height: 1.42; }
.sheet.spacious .f-step { padding: 12px 7px; }
.sheet.spacious .f-step .s-t { font-size: 16px; }
.sheet.spacious .sec-h { font-size: 17px; }
.sheet.normal .content { gap: 13px; }
.sheet.normal table.tbl { font-size: 15.2px; }
.sheet.normal table.tbl td { padding: 7.5px 9px; }
.sheet.normal .callout, .sheet.normal .dyk { padding: 10px 13px; font-size: 14.8px; }
"""


def render_block(blk: dict) -> str:
    btype = blk["type"]
    if btype == "table":
        ths = "".join(f"<th>{h}</th>" for h in blk["headers"])
        trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in blk["rows"])
        return f'<div><div class="sec-h">{blk["title"]}</div><table class="tbl"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>'
    if btype == "two_tables":
        l_ths = "".join(f"<th>{h}</th>" for h in blk["left_headers"])
        l_trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in blk["left_rows"])
        r_ths = "".join(f"<th>{h}</th>" for h in blk["right_headers"])
        r_trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in blk["right_rows"])
        return f'''<div class="grid-2">
          <div><div class="sec-h">{blk["left_title"]}</div><table class="tbl"><thead><tr>{l_ths}</tr></thead><tbody>{l_trs}</tbody></table></div>
          <div><div class="sec-h">{blk["right_title"]}</div><table class="tbl"><thead><tr>{r_ths}</tr></thead><tbody>{r_trs}</tbody></table></div>
        </div>'''
    if btype == "flow":
        steps_html = []
        for idx, (k, t, s) in enumerate(blk["steps"]):
            hi = " hi" if idx % 2 == 1 else ""
            steps_html.append(f'<div class="f-step{hi}"><div class="s-k">{k}</div><div class="s-t">{t}</div><div class="s-s">{s}</div></div>')
            if idx < len(blk["steps"]) - 1:
                steps_html.append('<div class="f-arr">→</div>')
        return f'<div><div class="sec-h">{blk["title"]}</div><div class="flow-box">{"".join(steps_html)}</div></div>'
    if btype == "callout":
        return f'<div class="callout"><b>{blk["title"]}:</b> {blk["text"]}</div>'
    if btype == "dyk":
        return f'<div class="dyk"><span class="lbl">💡 Did You Know?</span> {blk["text"]}</div>'
    if btype == "image":
        src = IMAGES_MAP[blk["key"]]
        h = blk.get("height", "165px")
        return f'''<div><div class="sec-h">{blk["title"]}</div>
        <div style="border:1.2px solid #CBD5E1;border-radius:8px;overflow:hidden;background:#fff;padding:4px;text-align:center;">
          <img src="{src}" style="width:100%;max-height:{h};object-fit:contain;display:block;margin:0 auto;">
        </div></div>'''
    if btype == "qa_grid":
        l_items = "".join(f'<p style="margin-bottom:5px;"><b>{q}</b> {a}</p>' for q, a in blk["left"])
        r_items = "".join(f'<p style="margin-bottom:5px;"><b>{q}</b> {a}</p>' for q, a in blk["right"])
        return f'''<div><div class="sec-h">Top 10 Tally Prime Interview Questions</div>
        <div class="grid-2" style="font-size:13.8px;line-height:1.45;gap:14px;"><div>{l_items}</div><div>{r_items}</div></div></div>'''
    return ""


def render_author_desk() -> str:
    return f'''
    <div class="author-card">
      <img src="{RAHUL_URI}" style="width:86px;height:86px;object-fit:cover;border-radius:8px;border:1.5px solid #2563EB;">
      <div style="flex:1;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <div><b style="font-size:14px;">Rahul Patel</b> <span style="background:#2563EB;color:#fff;font-size:9.5px;padding:1px 7px;border-radius:4px;font-weight:700;">Founder &amp; Systems Architect, RTechLab</span></div>
          <img src="{LOGO_URI}" style="height:22px;">
        </div>
        <p style="font-size:10.5px;margin-top:3px;color:#475569;">Tally Certified Trainer (TCT) · CEH · CSCU · CompTIA Network+ &amp; CCNA · Director, IANT Computer Education, Palanpur · <b>10+ Years Experience · 3,000+ Students Trained</b></p>
        <p style="font-size:10.8px;margin-top:4px;font-style:italic;border-left:2.5px solid #2563EB;padding-left:7px;">"Technology Made Practical — Built in India so every student gets ₹2,200-grade clarity for ₹22 (₹1 per page)."</p>
      </div>
    </div>
    <div class="qr-grid">
      <div><img src="{QR_TOOLS_URI}" style="width:82px;"><br><b style="font-size:10.5px;">rtechlab.vercel.app/tools</b></div>
      <div><img src="{QR_YT_URI}" style="width:82px;"><br><b style="font-size:10.5px;">@RTechLabOfficial</b></div>
      <div><img src="{QR_IG_URI}" style="width:82px;"><br><b style="font-size:10.5px;">@rtechlabofficial</b></div>
      <div><img src="{QR_WA_URI}" style="width:82px;"><br><b style="font-size:10.5px;">WhatsApp: 7646892094</b></div>
    </div>
    <div class="callout" style="display:flex;justify-content:space-between;align-items:center;">
      <div><b>RTechLab Student Help Desk &amp; Career Guidance</b><br><span style="font-size:11.5px;">Stuck on GST, TDS, BRS, or Tally setup? Message our desk directly!</span></div>
      <div style="background:#2563EB;color:#fff;padding:6px 12px;border-radius:6px;font-weight:700;font-size:12px;white-space:nowrap;">WhatsApp: +91 76468 92094</div>
    </div>
    '''


def render_upgrade_cta() -> str:
    bullets = "".join(f"<div style='font-size:10.5px;'>✔ {b}</div>" for b in FREE_PAGE_5_CTA["bullets"])
    return f'''
    <div class="upgrade-cta" style="flex-direction:column;align-items:stretch;gap:8px;padding:10px 13px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;">
        <div>
          <div style="font-size:13.5px;font-weight:800;color:#fde047;">{FREE_PAGE_5_CTA["title"]}</div>
          <div style="font-size:10.8px;margin:2px 0 3px 0;color:#e2e8f0;">{FREE_PAGE_5_CTA["subtitle"]}</div>
          {bullets}
        </div>
        <a href="https://rtechlab.vercel.app/notes" style="text-decoration:none;"><div class="btn">Unlock All 22 Pages (₹22) →</div></a>
      </div>
      <div style="border-top:1px solid #334155;padding-top:8px;display:flex;align-items:center;justify-content:space-between;gap:10px;">
        <div style="display:flex;align-items:center;gap:9px;flex:1;">
          <img src="{RAHUL_URI}" style="width:46px;height:46px;object-fit:cover;border-radius:8px;border:1.5px solid #fde047;flex-shrink:0;">
          <div style="font-size:10.5px;line-height:1.35;color:#e2e8f0;">
            <b style="color:#fff;font-size:11.8px;">Rahul Patel</b> · Founder &amp; Systems Architect, <b>RTechLab</b>
            <div style="display:flex;flex-wrap:wrap;gap:5px;margin-top:4px;">
              <a href="https://rtechlab.vercel.app/notes" style="background:#2563EB;color:#fff;padding:2px 7px;border-radius:4px;font-size:9.8px;font-weight:700;text-decoration:none;">🌐 rtechlab.vercel.app/notes</a>
              <a href="https://www.youtube.com/@RTechLabOfficial" style="background:#dc2626;color:#fff;padding:2px 7px;border-radius:4px;font-size:9.8px;font-weight:700;text-decoration:none;">▶ YouTube: @RTechLabOfficial</a>
              <a href="https://www.instagram.com/rtechlabofficial/" style="background:#db2777;color:#fff;padding:2px 7px;border-radius:4px;font-size:9.8px;font-weight:700;text-decoration:none;">📸 IG: @rtechlabofficial</a>
              <a href="https://wa.me/917646892094" style="background:#16a34a;color:#fff;padding:2px 7px;border-radius:4px;font-size:9.8px;font-weight:700;text-decoration:none;">💬 WA: +91 76468 92094</a>
            </div>
          </div>
        </div>
        <img src="{LOGO_URI}" style="height:26px;background:#fff;padding:2px 7px;border-radius:5px;flex-shrink:0;">
      </div>
    </div>
    '''


def build_html(theme: str, is_preview: bool) -> str:
    pages_subset = PAGES_DATA[:5] if is_preview else PAGES_DATA
    total_pages = 5 if is_preview else 22
    css = MINIMALIST_CSS if theme == "minimalist" else HANDWRITTEN_CSS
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
            html_pages.append(f'<section class="sheet cover"><img src="{COVER_URI}" style="width:210mm;height:297mm;object-fit:cover;display:block;"></section>')
            continue

        if is_preview and pnum == 5:
            from pdf_22p_engine import render_full_page_5_promo
            blocks_html = render_full_page_5_promo(
                {**FREE_PAGE_5_CTA, "url": "https://rtechlab.vercel.app/notes?book=tally&plan=cheatsheet"},
                "Tally Prime 2027",
                "Tally Certified Trainer (TCT)",
                "en",
            )
            p_kicker = "Page 05 · Unlock Full 22 Pages & Author Desk"
            p_title = "Tally Prime 2027 — Unlock Full 22 Pages"
            p_sub = "Get the complete ad-free 22-page study guide for ₹22 (₹1/page)"
        else:
            blocks_html = "\n".join(render_block(b) for b in pdata["blocks"])
            if pdata.get("is_last"):
                blocks_html += "\n" + render_author_desk()
            p_kicker = pdata["kicker"].replace(" (Free Finale)", "")
            p_title = pdata["title"].replace(" (Free Finale)", "")
            p_sub = pdata["subtitle"]
            if not is_preview:
                blocks_html = blocks_html.replace(" (Free Finale)", "")

        if theme == "minimalist":
            header_html = f'''
            <div class="top-header">
              <span><span class="brand">RTechLab</span> · Tally Prime 2027 Desk Edition {"(Free 5-Page Preview)" if is_preview else "(22-Page Complete Edition)"}</span>
              <span class="url">rtechlab.vercel.app/notes</span>
            </div>
            <div class="page-head">
              <div class="kicker">{p_kicker}</div>
              <div class="h1">{p_title}</div>
              <div class="subtitle">{p_sub}</div>
            </div>'''
            footer_html = f'''
            <div class="bot-footer">
              <span>Tally Prime Mastery · ₹22 Desk Edition (₹1/Page)</span>
              <span class="pg">Page {pnum} of {total_pages}</span>
            </div>'''
        else:
            cartoon_svg = CARTOONS.get(pdata.get("cartoon", "default"), CARTOONS["default"])
            header_html = f'''
            <div class="top-bar">
              <div class="page-badge">Page<br>{pnum} of {total_pages}</div>
              <div class="title-wrap">
                <div class="main-title">{p_title}</div><br>
                <div class="sub-pill">✦ {p_sub} ✦</div>
              </div>
              {cartoon_svg}
            </div>'''
            footer_html = f'''
            <div class="footer-banner">
              <span>⬇ {"Unlock All 22 Pages for ₹22 (₹1/Page)" if is_preview else "RTechLab Tally Prime 22-Page Handwritten Edition"}</span>
              <span class="footer-pill">rtechlab.vercel.app/notes</span>
            </div>'''

        density = "compact" if pnum in (2, 4, 5, 11, 14, 18) else ("normal" if pnum in (3, 6, 7, 8, 13, 17, 21) else "ultra")
        html_pages.append(f'''
        <section class="sheet {density}">
          {paper_svg}
          {spiral}
          <div class="watermark">RTechLab · rtechlab.vercel.app/notes</div>
          {header_html}
          <div class="content">{blocks_html}</div>
          {footer_html}
        </section>''')

    return f'<!DOCTYPE html><html><head><meta charset="UTF-8"><style>{css}</style></head><body>{"".join(html_pages)}</body></html>'


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("minimalist", False, "Tally-Prime-22Page-Minimalist-English.pdf"),
        ("minimalist", True, "Tally-Prime-5Page-Free-Preview-Minimalist-English.pdf"),
        ("handwritten", False, "Tally-Prime-22Page-Handwritten-English.pdf"),
        ("handwritten", True, "Tally-Prime-5Page-Free-Preview-Handwritten-English.pdf"),
    ]

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        for theme, is_prev, fname in jobs:
            html_file = WORK_DIR / f"_tmp_tally_{theme}_{'prev' if is_prev else 'full'}.html"
            html_file.write_text(build_html(theme, is_prev), encoding="utf-8")
            out_pdf = OUT_DIR / fname
            page.goto(html_file.as_uri(), wait_until="networkidle")
            page.pdf(path=str(out_pdf), format="A4", print_background=True, margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"})
            print(f"Built {fname} ({out_pdf.stat().st_size // 1024} KB)")
        browser.close()


if __name__ == "__main__":
    main()
