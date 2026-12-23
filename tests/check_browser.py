"""Optional browser assertions with Python Playwright and local Chromium."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = ["index.html", "products.html", "gallery.html", "about.html", "contact.html"]
with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=os.environ.get("CHROMIUM_EXECUTABLE", "/usr/bin/chromium"),
        headless=True,
        args=["--no-sandbox"],
    )
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    for width in (360, 768, 1440):
        page.set_viewport_size({"width": width, "height": 900})
        for filename in PAGES:
            page.goto((ROOT / filename).as_uri())
            page.wait_for_load_state("load")
            page.locator("img").evaluate_all("(images) => images.forEach(img => img.loading = 'eager')")
            page.wait_for_function("Array.from(document.images).every(img => img.complete && img.naturalWidth > 0)")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, filename)
            assert page.locator("nav a").count() == 5
    page.goto((ROOT / "index.html").as_uri())
    page.keyboard.press("Tab")
    assert page.locator(".skip-link").evaluate("el => el === document.activeElement")
    page.locator("nav a[href='products.html']").click()
    assert page.locator("#product-grid > li:visible").count() == 8
    page.locator("#product-search").fill("zipper")
    assert page.locator("#product-grid > li:visible").count() == 3
    page.locator("#product-search").fill("none-of-these")
    assert page.locator("#product-grid > li:visible").count() == 0
    page.locator("#product-search").fill("")
    page.locator("#product-sort").select_option("low")
    assert page.locator("#product-grid > li:visible").evaluate_all("els=>els.map(el=>+el.dataset.price)") == sorted([7899,1299,999,1699,799,499,1499,599])
    page.locator("#product-sort").select_option("high")
    assert page.locator("#product-grid > li:visible").evaluate_all("els=>els.map(el=>+el.dataset.price)") == sorted([7899,1299,999,1699,799,499,1499,599],reverse=True)
    assert not errors, errors
    nojs = browser.new_page(java_script_enabled=False)
    nojs.goto((ROOT / "products.html").as_uri())
    assert nojs.locator("#product-grid > li:visible").count() == 8
    assert not nojs.locator("#catalog-controls").is_visible()
    if len(sys.argv) > 1:
        dest = Path(sys.argv[1])
        dest.mkdir(exist_ok=True, parents=True)
        page.set_viewport_size({"width":1440,"height":1000})
        page.goto((ROOT / "index.html").as_uri())
        page.screenshot(path=str(dest / "home-desktop.png"), full_page=True)
        page.set_viewport_size({"width":390,"height":844})
        page.goto((ROOT / "products.html").as_uri())
        page.screenshot(path=str(dest / "products-mobile.png"), full_page=True)
    browser.close()
print("Browser checks passed: 15 page/viewports, image loading, navigation, keyboard, filtering/sorting and no-JS fallback.")
