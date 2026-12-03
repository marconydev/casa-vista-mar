from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,json,re
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'docs/evidence-v05-2';OUT.mkdir(exist_ok=True)
html=(BASE/'PREVIEW.html').read_text().replace('data-src=', 'data-test-src=')
old=(BASE/'tests/fixtures/v05-1-preview.html').read_text().replace('data-src=', 'data-test-src=')
for file in (BASE/'public/media').glob('*.jpg'):
 uri='data:image/jpeg;base64,'+base64.b64encode(file.read_bytes()).decode()
 html=html.replace('public/media/'+file.name,uri);old=old.replace('public/media/'+file.name,uri)
font=BASE/'public/fonts/Switzer-Variable.woff2';uri='data:font/woff2;base64,'+base64.b64encode(font.read_bytes()).decode()
html=html.replace('public/fonts/Switzer-Variable.woff2',uri);old=old.replace('public/fonts/Switzer-Variable.woff2',uri)
results=[]
selectors=['#hero-title','#intro-title','#env-title','.house-facts h3','#air-title','#region-title','#feedback-title','.scene-caption h2','#final-title']
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for w,h in [(1440,900),(1280,800),(1024,768),(768,1024),(390,844)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1);page.set_default_timeout(6000)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  baseline=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
  baseline.set_content(old,wait_until='load');baseline.evaluate('document.fonts.ready');baseline.wait_for_timeout(1000)
  before={s:baseline.locator(s).evaluate('e=>({text:e.textContent,h:e.offsetHeight,w:e.offsetWidth})') for s in selectors};baseline.close()
  page.set_content(html,wait_until='load');page.evaluate('document.fonts.ready');page.wait_for_timeout(1050)
  assert page.evaluate("document.fonts.check('300 24px Switzer')")
  assert page.locator('#hero-title .kinetic-inner').count()==2,errors
  assert page.locator('#hero-title .kinetic-active').count()==0
  after={s:page.locator(s).evaluate('e=>({text:e.textContent,h:e.offsetHeight,w:e.offsetWidth})') for s in selectors}
  delta={s:[after[s]['w']-before[s]['w'],after[s]['h']-before[s]['h']] for s in selectors}
  assert all(before[s]['text']==after[s]['text'] for s in selectors), (w,'text changed')
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert page.locator('#hero-title').evaluate('e=>e.scrollWidth<=e.clientWidth+1'), (w,'hero overflow')
  if w in (1440,390):page.screenshot(path=OUT/f'{w}-hero.png')
  page.locator('#intro-title').scroll_into_view_if_needed();page.wait_for_timeout(120)
  assert page.locator('#intro-title .kinetic-active').count()==2, (w,'intro animation missing')
  if w in (1440,390):page.screenshot(path=OUT/f'{w}-intro-motion.png')
  page.wait_for_timeout(760);assert page.locator('#intro-title .kinetic-active').count()==0
  if w in (1440,390):page.screenshot(path=OUT/f'{w}-intro-settled.png')
  page.evaluate('scrollTo(0,0)');page.wait_for_timeout(100);page.locator('#intro-title').scroll_into_view_if_needed();page.wait_for_timeout(100);assert page.locator('#intro-title .kinetic-active').count()==0
  def beat(sel,progress):
   y=page.locator(sel).evaluate('(e)=>e.getBoundingClientRect().top+scrollY+(e.offsetHeight-e.firstElementChild.offsetHeight)*'+str(progress));page.evaluate('(y)=>scrollTo(0,y)',y);page.wait_for_timeout(120)
  beat('.expand-scene',.95);assert page.locator('.scene-caption h2 .kinetic-inner').evaluate('e=>Math.abs(new DOMMatrix(getComputedStyle(e).transform).m42)<2')
  beat('.expand-scene',.2);assert page.locator('.scene-caption h2 .kinetic-inner').evaluate('e=>new DOMMatrix(getComputedStyle(e).transform).m42>10')
  page.locator('#env-title').scroll_into_view_if_needed();page.wait_for_timeout(90);assert page.locator('#env-title .kinetic-inner').count()==3
  page.emulate_media(reduced_motion='reduce');page.wait_for_timeout(100)
  assert not page.locator('#root').evaluate("e=>e.classList.contains('motion-on')")
  assert page.locator('.kinetic-active').count()==0
  assert page.locator('#final-title .kinetic-inner').evaluate('e=>getComputedStyle(e).transform')=='none'
  page.locator('#menu-toggle').click();assert page.locator('#menu-panel').is_visible();page.keyboard.press('Escape');assert page.locator('#menu-panel').is_hidden()
  assert not errors,errors
  results.append({'viewport':[w,h],'texts':'identical','dimensions_delta_px':delta,'masked_entrance':'passed','reverse_no_replay':'passed','caption_scrub_reverse':'passed','reduced_motion':'passed','menu_escape':'passed','overflow':'none','errors':errors});page.close();(OUT/'qa-typography.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
 browser.close()
print(json.dumps(results,ensure_ascii=False))
