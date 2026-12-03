from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,json
BASE=Path(__file__).resolve().parents[1];OUT=BASE/'docs/evidence-v05-7';html=(BASE/'PREVIEW.html').read_text().replace('data-src=', 'data-test-src=')
for f in (BASE/'public/media').glob('*.jpg'):html=html.replace('public/media/'+f.name,'data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode())
f=BASE/'public/fonts/Switzer-Variable.woff2';html=html.replace('public/fonts/'+f.name,'data:font/woff2;base64,'+base64.b64encode(f.read_bytes()).decode());results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 for file,sel,scene in [('arrival.mp4','.hero video',None),('pool.mp4','.video-type-media video','.video-type'),('house.mp4','.photo-entry video','.gallery-scroll'),('evening.mp4','.final-frame video','.final-scene')]:
  data='data:video/mp4;base64,'+base64.b64encode((BASE/'public/media'/file).read_bytes()).decode();pagehtml=html.replace('data-test-src="public/media/'+file+'"','data-src="'+data+'"');pg=b.new_page(viewport={'width':1440,'height':900});pg.set_default_timeout(10000);pg.set_content(pagehtml,wait_until='load');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(400)
  if scene:
   y=pg.locator(scene).evaluate('e=>e.getBoundingClientRect().top+scrollY+(e.offsetHeight-e.firstElementChild.offsetHeight)*.94');pg.evaluate('(y)=>scrollTo(0,y)',y)
  v=pg.locator(sel);pg.wait_for_function('s=>{const v=document.querySelector(s);return !v.paused && v.currentTime>.2}',arg=sel,timeout=10000);t=v.evaluate('e=>e.currentTime');pg.wait_for_timeout(400);t2=v.evaluate('e=>e.currentTime');assert t2>t,(file,t,t2);pg.screenshot(path=OUT/f'play-{file[:-4]}.png');pg.emulate_media(reduced_motion='reduce');pg.wait_for_timeout(200);assert v.evaluate('e=>e.paused');results.append({'file':file,'selector':sel,'start':t,'end':t2,'paused_reduced_motion':True});pg.close();(OUT/'qa-playback.json').write_text(json.dumps(results,indent=2));print(file,'OK',flush=True)
 b.close()
