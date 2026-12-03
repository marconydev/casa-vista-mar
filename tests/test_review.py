from pathlib import Path
from playwright.sync_api import sync_playwright
import json,base64
base=Path(__file__).resolve().parents[1];html=(base/'REVISAO-EXPERIENCIA.html').read_text().replace('data-src=','data-test-src=')
for f in (base/'public/media').glob('*.jpg'):html=html.replace('public/media/'+f.name,'data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode())
f=base/'public/fonts/Switzer-Variable.woff2';html=html.replace('public/fonts/'+f.name,'data:font/woff2;base64,'+base64.b64encode(f.read_bytes()).decode());out=base/'docs/revisao';results=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for w,h in [(1440,900),(1280,800),(1024,768),(768,1024),(390,844)]:
  page=b.new_page(viewport={'width':w,'height':h});page.set_default_timeout(5000);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('https://upload.wikimedia.org/**',lambda r:r.abort())
  page.set_content(html,wait_until='load');page.evaluate('document.fonts.ready');page.wait_for_timeout(200)
  button=page.locator('#review-conversion-toggle');panel=page.locator('#review-conversion-panel');button.click();page.wait_for_timeout(300);assert panel.is_visible();assert panel.locator('button:disabled').count()==2
  if w in (1440,390):page.screenshot(path=out/f'{w}-conversao-contexto.png')
  page.keyboard.press('Escape');assert panel.is_hidden();assert button.evaluate('e=>e===document.activeElement')
  page.locator('#jacuma').scroll_into_view_if_needed();page.wait_for_timeout(250);assert 'não carregada' in page.locator('#regional-status').inner_text();assert page.locator('.review-credit a').count()==2
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not errors,errors
  results.append({'viewport':[w,h],'conversion_toggle':'passed','disabled_actions':2,'escape_focus':'passed','region_network_failure_fallback':'passed','overflow':'none','pageerrors':errors});page.close();print(w,'OK',flush=True)
 b.close()
(out/'qa-review.json').write_text(json.dumps(results,indent=2))
