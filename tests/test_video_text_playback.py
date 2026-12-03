from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,json,io
from PIL import Image, ImageChops
BASE=Path(__file__).resolve().parents[1]; OUT=BASE/'docs/evidence-v05-3'
html=(BASE/'PREVIEW.html').read_text().replace('data-src=', 'data-test-src=')
for file in (BASE/'public/media').glob('*.jpg'):
 html=html.replace('public/media/'+file.name,'data:image/jpeg;base64,'+base64.b64encode(file.read_bytes()).decode())
font=BASE/'public/fonts/Switzer-Variable.woff2';html=html.replace('public/fonts/Switzer-Variable.woff2','data:font/woff2;base64,'+base64.b64encode(font.read_bytes()).decode())
# Embed only the selected clip in the isolated test document.
video='data:video/mp4;base64,'+base64.b64encode((BASE/'public/media/pool.mp4').read_bytes()).decode()
html=html.replace('class="video-type-media"><video data-test-src="public/media/pool.mp4"','class="video-type-media"><video data-src="'+video+'"')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']);pg=b.new_page(viewport={'width':1440,'height':900});pg.set_default_timeout(10000);pg.set_content(html,wait_until='load');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(500)
 y=pg.locator('.video-type').evaluate('e=>e.getBoundingClientRect().top+scrollY+(e.offsetHeight-e.firstElementChild.offsetHeight)*.95');pg.evaluate('(y)=>scrollTo(0,y)',y)
 v=pg.locator('.video-type-media video');pg.wait_for_function("document.querySelector('.video-type-media video').currentTime > .3",timeout=10000)
 t1=v.evaluate('e=>e.currentTime');a=pg.locator('.video-type-art').screenshot(path=OUT/'video-frame-a.png');pg.wait_for_timeout(900);t2=v.evaluate('e=>e.currentTime');c=pg.locator('.video-type-art').screenshot(path=OUT/'video-frame-b.png')
 diff=ImageChops.difference(Image.open(io.BytesIO(a)).convert('RGB'),Image.open(io.BytesIO(c)).convert('RGB'));assert diff.getbbox() and t2>t1
 pg.emulate_media(reduced_motion='reduce');pg.wait_for_timeout(250);assert v.evaluate('e=>e.paused')
 result={'playback':'passed','currentTime_a':t1,'currentTime_b':t2,'different_rendered_pixels':True,'reduced_motion_pauses':True};(OUT/'qa-video-playback.json').write_text(json.dumps(result,indent=2));print(result);b.close()
