from playwright.sync_api import sync_playwright
import os,subprocess
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1920,'height':1080}); g.goto('file://'+os.path.abspath('film/thumb_white.html')); g.wait_for_timeout(600); g.evaluate('document.fonts.ready'); g.screenshot(path='build/tw.png')
subprocess.run('ffmpeg -v error -y -i build/tw.png -vf scale=1280:720:flags=lanczos -q:v 2 final/Thumbnail_White.jpg && convert final/Thumbnail_White.jpg -resize 320x180 build/tw_s.jpg && convert final/Thumbnail_White.jpg build/tw_s.jpg -append build/tw_v.jpg',shell=True)
