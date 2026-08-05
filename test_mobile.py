from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 375, "height": 812})
    page.goto("http://localhost:8000")
    page.wait_for_timeout(1000)
    page.screenshot(path="screenshot-mobile-375.png", full_page=True)

    page.select_option('#languageSelect', 'as')
    page.wait_for_timeout(1000)
    page.screenshot(path="screenshot-mobile-375-as.png", full_page=True)

    page.select_option('#languageSelect', 'ar')
    page.wait_for_timeout(1000)
    page.screenshot(path="screenshot-mobile-375-ar.png", full_page=True)
    browser.close()
