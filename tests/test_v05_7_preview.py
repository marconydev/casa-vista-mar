from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,json
BASE=Path(__file__).resolve().parents[1]; OUT=BASE/'docs/evidence-v05-7'; OUT.mkdir(exist_ok=True)
def embed(html):
 for f in (BASE/'public/media').glob('*.jpg'):
  html=html.replace('public/media/'+f.name,'data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode())
 f=BASE/'public/fonts/Switzer-Variable.woff2';return html.replace('public/fonts/'+f.name,'data:font/woff2;base64,'+base64.b64encode(f.read_bytes()).decode())
html=embed((BASE/'PREVIEW.html').read_text().replace('data-src=', 'data-test-src=')); study=embed((BASE/'ESTUDO-CONVERSAO.html').read_text());results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for w,h in [(1440,900),(1280,800),(1024,768),(768,1024),(390,844)]:
  pg=b.new_page(viewport={'width':w,'height':h});pg.set_default_timeout(6000);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
  pg.set_content(html,wait_until='load');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(750)
  def beat(sel,progress):
   y=pg.locator(sel).evaluate('(e)=>e.getBoundingClientRect().top+scrollY+(e.offsetHeight-e.firstElementChild.offsetHeight)*'+str(progress));pg.evaluate('(y)=>scrollTo(0,y)',y);pg.wait_for_timeout(100)
  def prop(sel,k):return float(pg.locator(sel).evaluate('(e,k)=>e.style.getPropertyValue(k)',k))
  for sel,k in [('.expand-scene','--expand'),('.video-type','--type-p'),('.final-scene','--expand')]:
   beat(sel,.08);a=prop(sel,k);beat(sel,.94);c=prop(sel,k);beat(sel,.08);d=prop(sel,k);assert c>.96 and a<.2 and abs(d-a)<.025,(w,sel,a,c,d)
  if w>=768:
   beat('.gallery-scroll',.85);assert prop('.gallery-scroll','--p')>.82;beat('.gallery-scroll',.1);assert prop('.gallery-scroll','--p')<.13
  if w in (1440,390):
   beat('.expand-scene',.48);pg.screenshot(path=OUT/f'{w}-expansao.png');beat('.video-type',.7);pg.screenshot(path=OUT/f'{w}-tipografia.png');beat('.final-scene',.9);pg.screenshot(path=OUT/f'{w}-encerramento.png')
  pg.locator('#air-title').scroll_into_view_if_needed();pg.wait_for_timeout(400)
  pg.locator('.hotspot[data-place="gourmet"]').click();assert pg.locator('#air-name').inner_text()=='Área gourmet';assert pg.locator('.air-controls [data-place="gourmet"]').get_attribute('aria-pressed')=='true';assert pg.locator('#air-image').evaluate('e=>e.getAnimations().length>0')
  pg.locator('.air-controls [data-place="garage"]').click();pg.locator('.air-controls [data-place="pool"]').click();assert pg.locator('#air-name').inner_text()=='Piscina e área externa'
  pg.wait_for_timeout(520);assert pg.locator('#air-image').evaluate('e=>e.getAnimations().length===0')
  if w in (1440,390):
   pg.locator('.air-controls').scroll_into_view_if_needed();pg.screenshot(path=OUT/f'{w}-aerea.png')
  pg.locator('#menu-toggle').click();pg.wait_for_timeout(500);assert pg.locator('#menu-panel').is_visible();pg.keyboard.press('Escape');pg.wait_for_timeout(300);assert pg.locator('#menu-panel').is_hidden()
  pg.emulate_media(reduced_motion='reduce');pg.wait_for_timeout(200);assert not pg.locator('#root').evaluate("e=>e.classList.contains('motion-on')");assert pg.locator('.hero .motion-toggle').is_disabled();pg.locator('.air-controls [data-place="gourmet"]').click();assert pg.locator('#air-image').evaluate('e=>e.getAnimations().length===0');assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not errors,errors
  pg.close();pg=b.new_page(viewport={'width':w,'height':h});pg.set_content(study,wait_until='load');pg.locator('#conversion-toggle').click();pg.wait_for_timeout(300);assert pg.locator('#conversion-panel').is_visible();assert pg.locator('#conversion-panel button:disabled').count()==2
  if w in (1440,390):pg.screenshot(path=OUT/f'{w}-conversao.png')
  pg.keyboard.press('Escape');assert pg.locator('#conversion-panel').is_hidden();assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1');pg.close();results.append({'viewport':[w,h],'scroll_forward_reverse':'passed','gallery_reverse': 'passed' if w>=768 else 'vertical','air_selection_and_animation':'passed','rapid_selection':'passed','menu_escape':'passed','reduced_motion':'passed','conversion_study_toggle':'passed','overflow':'none','pageerrors':errors});(OUT/'qa-v05-7.json').write_text(json.dumps(results,indent=2));print(w,'OK',flush=True)
 b.close()
