from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
import json,base64,io
base=Path(__file__).resolve().parents[1];out=base/'docs/evidence-v05-9'
html=(base/'PREVIEW.html').read_text().replace('<head>','<head><base href="https://casa.test/">')
# Real video embedded only for the specific letter mask test; all other assets served from local files by Playwright.
html=html.replace('data-src="public/media/','data-test-src="public/media/')
def uri(f,mime):return 'data:'+mime+';base64,'+base64.b64encode(f.read_bytes()).decode()
html=html.replace('class="video-type-art"><video aria-hidden="true" data-test-src="public/media/pool.mp4"','class="video-type-art"><video aria-hidden="true" data-src="'+uri(base/'public/media/pool.mp4','video/mp4')+'"')
assert 'data-src="data:video/mp4' in html
results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 for w,h in [(1440,900),(390,844),(768,1024),(1024,768),(1280,800)]:
  p=b.new_page(viewport={'width':w,'height':h});p.set_default_timeout(5000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  def serve(r):
   f=base/r.request.url.split('casa.test/',1)[1]
   if f.is_file():r.fulfill(path=str(f))
   else:r.abort()
  p.route('https://casa.test/**',serve);p.route('https://upload.wikimedia.org/**',lambda r:r.abort());p.set_content(html,wait_until='load');p.evaluate('document.fonts.ready');p.wait_for_timeout(250)
  if w in (1440,390):p.screenshot(path=out/f'{w}-hero.png')
  p.locator('#menu-toggle').click();p.wait_for_timeout(450);assert p.locator('#menu-panel').is_visible();p.keyboard.press('Escape');p.wait_for_timeout(300);assert p.locator('#menu-panel').is_hidden()
  p.locator('.reserve-float').click();p.wait_for_timeout(300);assert p.locator('#reserve-dialog').is_visible();assert p.locator('.reserve-form button').is_disabled();assert p.locator('.reserve-form select option').count()==13
  if w in (1440,390):p.screenshot(path=out/f'{w}-reserva.png')
  p.keyboard.press('Escape');assert p.locator('#reserve-dialog').is_hidden()
  def at(sel,progress=0):
   y=p.locator(sel).evaluate('(e,p)=>e.getBoundingClientRect().top+scrollY+Math.max(0,e.offsetHeight-e.firstElementChild.offsetHeight)*p',progress);p.evaluate('(y)=>scrollTo(0,y)',y);p.wait_for_timeout(300)
  at('.gallery-scroll',.03);p.wait_for_timeout(650);p.locator('.reserve-float').evaluate('e=>e.blur()')
  if w in (1440,390):p.screenshot(path=out/f'{w}-galeria.png')
  at('.video-type',.65);v=p.locator('.video-type-art video');p.wait_for_function("document.querySelector('.video-type-art video').currentTime > .15",timeout=8000)
  assert p.locator('.video-type').evaluate("e=>e.classList.contains('type-mask-ready')");assert p.locator('.video-type-art').evaluate("e=>getComputedStyle(e).maskImage!=='none'")
  a=p.locator('.video-type-art').screenshot();t=v.evaluate('e=>e.currentTime');p.wait_for_timeout(500);c=p.locator('.video-type-art').screenshot();t2=v.evaluate('e=>e.currentTime');assert t2>t;assert ImageChops.difference(Image.open(io.BytesIO(a)).convert('RGB'),Image.open(io.BytesIO(c)).convert('RGB')).getbbox()
  if w in (1440,390):p.screenshot(path=out/f'{w}-video-letras.png')
  p.locator('#aerea').scroll_into_view_if_needed();p.locator('.air-controls button[data-place=gourmet]').click();p.wait_for_timeout(460);assert p.locator('#air-name').inner_text()=='Área gourmet';p.locator('.air-thumbs button').nth(1).click();p.wait_for_timeout(450);assert p.locator('.air-thumbs button').nth(1).get_attribute('aria-pressed')=='true'
  if w in (1440,390):p.screenshot(path=out/f'{w}-aerea.png')
  at('.final-scene',0);assert p.locator('.final-phrase').is_visible()
  if w in (1440,390):p.screenshot(path=out/f'{w}-encerramento.png')
  p.locator('#jacuma').scroll_into_view_if_needed();p.wait_for_timeout(200);assert p.locator('#regional-fallback').is_visible();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  p.emulate_media(reduced_motion='reduce');p.wait_for_timeout(250);assert v.evaluate('e=>e.paused');assert not errors,errors
  results.append({'viewport':[w,h],'video_mask_pixels_changed':True,'video_current_time':[t,t2],'reserve_dialog':True,'aerial_thumbnails':True,'regional_network_fallback':True,'reduced_motion':True,'pageerrors':errors});p.close();print(w,'OK',flush=True);(out/'qa.json').write_text(json.dumps(results,indent=2))
 b.close()
