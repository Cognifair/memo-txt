import sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, r"C:\Users\Onoya\.agents\skills\memo-txt\scripts")
from login_handoff import browser_context
from web_media import DEFAULT_PROFILE
out = r"C:\Users\Onoya\MinerU\.ocr\deck-final\profile_check.png"
with sync_playwright() as p:
    with browser_context(p, DEFAULT_PROFILE) as ctx:
        pg = ctx.pages[0] if ctx.pages else ctx.new_page()
        pg.goto("https://www.markji.com/decks", wait_until="domcontentloaded", timeout=40000)
        pg.wait_for_timeout(5000)
        print("url:", pg.url[:80])
        print("页面开头:", pg.locator("body").inner_text(timeout=8000)[:160].replace("\n", " "))
        pg.screenshot(path=out)
        print("shot ok")
