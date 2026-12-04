# Renders the social sharing image (needs Playwright). Run once after build.py.
import pathlib
from playwright.sync_api import sync_playwright
root = pathlib.Path(__file__).parent
font = (root/"static/assets/fonts/dmsans.woff").resolve().as_uri()
mark = (root.parent/"site/assets/icons/favicon.svg").resolve().as_uri()
page_html = f'''<style>@font-face{{font-family:D;src:url({font})}}body{{margin:0;width:1200px;height:630px;background:#102B35;color:#fff;font-family:D;position:relative;overflow:hidden}}
i{{position:absolute;right:-90px;top:40px;width:560px;height:560px;background:linear-gradient(135deg,#21C7B7,#13A889 45%,#124B4A);clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);opacity:.85}}
div{{position:absolute;left:80px;top:80px;display:flex;gap:16px;align-items:center;font-size:34px;font-weight:700}}img{{width:52px}}
h1{{position:absolute;left:80px;bottom:60px;width:700px;font-size:66px;line-height:1.06;letter-spacing:-2px;margin:0}}</style>
<i></i><div><img src="{mark}">Studio INDPNS</div><h1>Engineering Digital Solutions That Move Businesses Forward.</h1>'''
tmp = root/"og.html"; tmp.write_text(page_html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1200,"height":630})
    pg.goto(tmp.resolve().as_uri()); pg.wait_for_timeout(400)
    (root/"static/assets/images").mkdir(exist_ok=True)
    pg.screenshot(path=str(root/"static/assets/images/og.png")); b.close()
tmp.unlink()
