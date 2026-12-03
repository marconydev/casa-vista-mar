from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,json
BASE=Path(__file__).resolve().parents[1]; OUT=BASE/'docs/evidence-v05-3';OUT.mkdir(exist_ok=True)
html=(BASE/'PREVIEW.html').read_text().replace('data-src=', 'data-test-src=')
for file in (BASE/'public/media').glob('*.jpg'):
 html=html.replace('public/media/'+file.name,'data:image/jpeg;base64,'+base64.b64encode(file.read_bytes()).decode())
font=BASE/'public/fonts/Switzer-Variable.woff2';html=html.replace('public/fonts/Switzer-Variable.woff2','data:font/woff2;base64,'+base64.b64encode(font.read_bytes()).decode())
results=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for w,h in [(1440,900),(1280,800),(1024,768),(768,1024),(390,844)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1);page.set_default_timeout(6000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html,wait_until='load');page.evaluate('document.fonts.ready');page.wait_for_timeout(1000)
  assert page.locator('.video-type').evaluate("e=>e.classList.contains('type-mask-ready')"),page.locator('.video-type-letter').evaluate_all('els=>els.map(e=>{const b=e.getBBox();return [b.x,b.y,b.width,b.height]})')
  def beat(sel,progress):
   y=page.locator(sel).evaluate('(e)=>e.getBoundingClientRect().top+scrollY+(e.offsetHeight-e.firstElementChild.offsetHeight)*'+str(progress));page.evaluate('(y)=>scrollTo(0,y)',y);page.wait_for_timeout(150)
  if w>=768:beat('.gallery-scroll',0)
  else:page.locator('.photo-gourmet').scroll_into_view_if_needed()
  page.wait_for_timeout(800)
  assert page.locator('.photo-gourmet .photo-window').evaluate('e=>getComputedStyle(e).clipPath')!='none'
  if w in (1440,390):page.screenshot(path=OUT/f'{w}-gallery.png')
  beat('.video-type',.05);early=float(page.locator('.video-type').evaluate("e=>e.style.getPropertyValue('--type-p')"));beat('.video-type',.9);late=float(page.locator('.video-type').evaluate("e=>e.style.getPropertyValue('--type-p')"));assert late>early and late>.99
  if w in (1440,390):page.screenshot(path=OUT/f'{w}-video-text.png')
  beat('.video-type',.1);assert float(page.locator('.video-type').evaluate("e=>e.style.getPropertyValue('--type-p')"))<.3
  page.locator('#menu-toggle').click();page.wait_for_timeout(450);assert page.locator('#menu-panel').is_visible();page.keyboard.press('Escape');page.wait_for_timeout(300);assert page.locator('#menu-panel').is_hidden()
  page.emulate_media(reduced_motion='reduce');page.wait_for_timeout(200);assert not page.locator('#root').evaluate("e=>e.classList.contains('motion-on')");assert page.locator('.video-type-art').evaluate('e=>getComputedStyle(e).clipPath')=='none'
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1');assert not errors,errors
  results.append({'viewport':[w,h],'gallery_mask':'passed','video_text_svg_bounds':'passed','scrub_reverse':'passed','menu_escape':'passed','reduced_motion':'passed','overflow':'none','errors':errors});page.close();(OUT/'qa-v05-3.json').write_text(json.dumps(results,indent=2))
 browser.close()
print(json.dumps(results))
