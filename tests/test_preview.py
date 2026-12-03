from playwright.sync_api import sync_playwright
from pathlib import Path
import json, time, base64, mimetypes
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'docs/evidence';OUT.mkdir(exist_ok=True)
results=[]
# Render local project content in an isolated blank test document. The managed Chromium
# does not permit file:// or loopback navigation. This does not test deployment URLs.
html=(BASE/'PREVIEW.html').read_text().replace('data-src=', 'data-test-src=')
for path in (BASE/'public/media').glob('*.jpg'):
 uri='data:'+mimetypes.guess_type(path)[0]+';base64,'+base64.b64encode(path.read_bytes()).decode()
 html=html.replace('public/media/'+path.name,uri)
font=BASE/'public/fonts/Switzer-Variable.woff2'
html=html.replace('public/fonts/Switzer-Variable.woff2','data:font/woff2;base64,'+base64.b64encode(font.read_bytes()).decode())
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
 for width,height in [(1440,900),(1280,800),(1024,768),(768,1024),(390,844)]:
  page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1);page.set_default_timeout(4500)
  errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
  page.set_content(html,wait_until='load');page.evaluate('document.fonts.ready');page.wait_for_timeout(250)
  assert page.evaluate("document.fonts.check('300 60px Switzer')")
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(width,'overflow')
  assert page.locator('.hero h1').evaluate('(e)=>e.scrollWidth <= e.clientWidth+1'),(width,'title overflow')
  # Poster-only test: local video playback tested separately in desktop evidence.
  page.locator('#menu-toggle').click();assert page.locator('#menu-panel').is_visible();page.keyboard.press('Escape');page.locator('#menu-panel').wait_for(state='hidden');assert not page.locator('#menu-panel').is_visible()
  if width==390:page.screenshot(path=OUT/f'{width}-hero.png',animations='disabled')
  def beat(sel,progress):
   pos=page.locator(sel).evaluate('(e)=>e.getBoundingClientRect().top+scrollY+(e.offsetHeight-e.firstElementChild.offsetHeight)*'+str(progress));page.evaluate('(y)=>window.scrollTo(0,y)',pos);page.wait_for_timeout(220)
  states=[]
  for val in [0,.5,.95,.2]:
   beat('.expand-scene',val);states.append(float(page.locator('.expand-scene').evaluate("e=>e.style.getPropertyValue('--expand')")))
   if width==390 and val in (0,.5,.95):page.screenshot(path=OUT/f'{width}-expand-{val}.png')
  assert states[0]<.02 and states[1]>.4 and states[2]>.99 and states[3]<.3,(width,states)
  if width>=768:
   beat('.gallery-scroll',.5);assert float(page.locator('.gallery-scroll').evaluate("e=>e.style.getPropertyValue('--p')"))>.4
   # Existing desktop video capture retained.
   beat('.gallery-scroll',.95);assert float(page.locator('.gallery-scroll').evaluate("e=>e.style.getPropertyValue('--p')"))>.9
  else:assert not page.locator('.gallery-scroll').evaluate("e=>e.classList.contains('horizontal')")
  page.locator('#aerea').scroll_into_view_if_needed();page.locator('.air-controls button[data-place=gourmet]').click();assert page.locator('#air-name').inner_text()=='Área gourmet';page.locator('.air-controls button[data-place=garage]').click();assert page.locator('#air-name').inner_text()=='Garagem e acesso';page.locator('.air-controls button[data-place=pool]').click();assert page.locator('#air-name').inner_text()=='Piscina e área externa'
  if width==390:page.locator('.aerial-photo').scroll_into_view_if_needed();page.screenshot(path=OUT/f'{width}-aerial.png')
  beat('.final-scene',.95);assert float(page.locator('.final-scene').evaluate("e=>e.style.getPropertyValue('--expand')"))>.99
  if width==390:page.screenshot(path=OUT/f'{width}-final.png')
  page.emulate_media(reduced_motion='reduce');page.wait_for_timeout(150);assert not page.locator('#root').evaluate("e=>e.classList.contains('motion-on')");assert page.locator('video').evaluate_all('vs=>vs.every(v=>v.paused)');assert page.locator('#final-title').is_visible();assert not errors,errors
  results.append({'mode':'poster-only; isolated document','viewport':[width,height],'scroll_expansion':states,'font':'loaded','gallery':'horizontal' if width>=768 else 'vertical','hotspots':'3 passed','reduced_motion':'passed','overflow':'none','page_errors':errors});page.close()
 browser.close()
(OUT/'qa-native.json').write_text(json.dumps(results,indent=2,ensure_ascii=False));print(json.dumps(results,indent=2,ensure_ascii=False))
