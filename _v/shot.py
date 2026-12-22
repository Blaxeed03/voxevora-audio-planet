from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1440,'height':810},device_scale_factor=1.3333)
    g.goto('file:///home/claude/voxevora-audio-planet/index.html');g.wait_for_timeout(1200)
    g.screenshot(path='home.jpg',quality=92)
    g.evaluate("document.querySelectorAll('*').forEach(e=>{e.style.opacity=getComputedStyle(e).opacity<0.05?1:e.style.opacity})")
    g.evaluate("window.scrollTo({top:document.body.scrollHeight,behavior:'instant'})");g.wait_for_timeout(1500)
    g.screenshot(path='contact.jpg',quality=92)
    b.close()
