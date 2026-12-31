#!/usr/bin/env python3
"""Makes the pictures that social media show for a link to the page: docs/covers/<language>.png, 1200x630.

Needs Playwright with Chromium (pip install playwright; playwright install chromium-headless-shell).
Run it again when a title or the list of mods changes.
"""
from playwright.sync_api import sync_playwright

from build import ALL, DOCS, FLOORS, LANGS, T, e

CSS = """
body { padding: 0; width: 1200px; height: 630px; overflow: hidden; display: grid; grid-template-columns: 132px 1fr; }
.panel { position: static; width: auto; }
.plate { gap: 14px; padding: 24px 18px; }
.panel ol { gap: 10px; }
.panel a { width: 54px; height: 54px; font-size: 20px; }
.display { width: 64px; height: 46px; font-size: 28px; }
.cover { display: grid; grid-template-rows: 1fr auto; }
.text { align-self: center; padding: 0 56px; }
h1 { margin: 0; padding: 0; max-width: none; font-size: 88px; }
:lang(zh-Hans) h1 { font-size: 84px; }
.author { margin-top: 20px; font-size: 32px; }
.icons { display: flex; justify-content: space-between; padding: 30px 56px;
  background: repeating-linear-gradient(var(--felt) 0 7px, #122c25 7px 9px); border-top: 10px solid #8d9695; }
.icons img { width: 64px; height: 64px; image-rendering: pixelated; }
.paint { display: flex; height: 20px; }
.paint i { flex: 1; background: var(--paint); }
"""


def cover(lang):
    title = e(T["title"][lang]).replace("Project Zomboid", "Project&nbsp;Zomboid")
    buttons = '<li><a aria-current="true">L</a></li>' + "".join(f"<li><a>{f['level']}</a></li>" for f in FLOORS)
    icons = "".join(f'<img src="logos/small/{mod}.png" alt="">' for mod in ALL if "workshop" in ALL[mod])
    paint = "".join(f'<i id="{f["level"]}"></i>' for f in FLOORS)
    return f"""<!DOCTYPE html><html lang="{LANGS[lang][2]}"><head><meta charset="utf-8">
<link rel="stylesheet" href="style.css"><style>{CSS}</style></head><body>
<nav class="panel"><div class="plate"><p class="display"><span>L</span></p><ol>{buttons}</ol></div></nav>
<div class="cover"><div class="text"><h1>{title}</h1><p class="author">{e(T["author"][lang])}</p></div>
<div><div class="icons">{icons}</div><div class="paint">{paint}</div></div></div></body></html>"""


with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    tab = browser.new_page(viewport={"width": 1200, "height": 630})
    draft = DOCS / "cover.tmp.html"
    try:
        for lang in LANGS:
            draft.write_text(cover(lang), encoding="utf-8")
            tab.goto(draft.as_uri())
            tab.evaluate("document.fonts.ready")
            tab.wait_for_timeout(200)
            tab.screenshot(path=DOCS / "covers" / f"{lang}.png")
    finally:
        draft.unlink(missing_ok=True)
