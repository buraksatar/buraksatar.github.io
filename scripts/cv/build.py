"""Rebuild files/cv.pdf from scripts/cv/cv.html.

Needs: pip install playwright && playwright install chromium
Run from anywhere: python3 scripts/cv/build.py
Set FOOTER_DATE below to the month of the update.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

FOOTER_DATE = "December 2026"
here = Path(__file__).resolve().parent
out = here.parent.parent / "files" / "cv.pdf"
footer = (
    '<div style="width:100%;font-family:Arial,sans-serif;font-size:6.5pt;color:#8a8f99;'
    'padding:0 14mm;display:flex;justify-content:space-between">'
    f'<span>Burak Satar · CV · {FOOTER_DATE}</span>'
    '<span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
)
with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page()
    page.goto((here / "cv.html").as_uri())
    page.evaluate("document.fonts.ready")
    out.parent.mkdir(exist_ok=True)
    page.pdf(path=str(out), format="A4", print_background=True, prefer_css_page_size=True,
             display_header_footer=True, header_template="<span></span>", footer_template=footer)
    b.close()
print("wrote", out)
