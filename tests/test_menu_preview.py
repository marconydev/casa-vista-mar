from pathlib import Path
from playwright.sync_api import sync_playwright
import base64,json
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'docs/evidence-v05-1';OUT.mkdir(exist_ok=True)
html=(BASE/'PREVIEW.html').read_text().replace('data-src=', 'data-test-src=')
for file in (BASE/'public/media').glob('*.jpg'):
 html=html.replace('public/media/'+file.name,'data:image/jpeg;base64,'+base64.b64encode(file.read_bytes()).decode())
font=BASE/'public/fonts/Switzer-Variable.woff2'
html=html.replace('public/fonts/Switzer-Variable.woff2','data:font/woff2;base64,'+base64.b64encode(font.read_bytes()).decode())
results=[]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for w,h in [(1440,900),(1280,800),(1024,768),(768,1024),(390,844)]:
  page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=w==390,is_mobile=w==390);page.set_default_timeout(5000)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html,wait_until='load');page.evaluate('document.fonts.ready');page.wait_for_timeout(100)
  menu=page.locator('#menu-toggle');panel=page.locator('#menu-panel');links=panel.locator('a')
  assert panel.is_hidden();menu.click();assert menu.get_attribute('aria-expanded')=='true';assert panel.is_visible();page.wait_for_timeout(700)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  assert panel.evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  assert page.evaluate("document.fonts.check('300 24px Switzer')")
  if w in [1440,390]:page.screenshot(path=OUT/f'{w}-menu-open.png',animations='disabled')
  if w>390:
   links.nth(1).hover();page.wait_for_timeout(310);assert links.nth(1).locator('.menu-arrow').evaluate('e=>Number(getComputedStyle(e).opacity)')>.99
   assert links.nth(1).locator('.menu-label').evaluate('e=>getComputedStyle(e).transform')!='none'
   if w==1440:page.screenshot(path=OUT/'1440-menu-hover.png',animations='disabled')
  links.first.focus();assert links.first.evaluate('e=>e===document.activeElement');page.keyboard.press('Escape');panel.wait_for(state='hidden');assert menu.evaluate('e=>e===document.activeElement')
  menu.click();page.wait_for_timeout(80);menu.click();page.wait_for_timeout(70);menu.click();page.wait_for_timeout(700);assert panel.is_visible();assert menu.get_attribute('aria-expanded')=='true';assert not panel.evaluate('e=>e.inert')
  links.nth(1).click();panel.wait_for(state='hidden');assert page.evaluate('location.hash')=='#casa';assert page.evaluate('document.activeElement.id')=='casa'
  page.evaluate('scrollTo(0,0)');menu.click();page.wait_for_timeout(700);page.mouse.click(5,h-5);panel.wait_for(state='hidden')
  menu.click();page.wait_for_timeout(90);page.emulate_media(reduced_motion='reduce');page.wait_for_timeout(100);assert panel.is_visible();assert panel.evaluate('e=>e.getAnimations().length')==0
  page.keyboard.press('Escape');assert panel.is_hidden();assert not errors,errors
  results.append({'viewport':[w,h],'open_close':'pass','hover':'pass' if w>390 else 'touch','focus_escape':'pass','rapid_toggle':'pass','anchor':'pass','outside_click':'pass','reduced_motion':'pass','overflow':'none','errors':errors});page.close();(OUT/'qa-menu.json').write_text(json.dumps(results,indent=2))
 browser.close()
print(json.dumps(results))
