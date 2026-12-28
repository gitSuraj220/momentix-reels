from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920}); g.goto('file://'+os.path.abspath('film/cover.html')); g.evaluate('document.fonts.ready'); g.wait_for_timeout(400); g.screenshot(path='final/Cover.jpg',type='jpeg',quality=93)
