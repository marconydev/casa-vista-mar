import {test,expect} from '@playwright/test';
for(const width of [390,768,1024,1280,1440])test(`V04 ${width}px`,async({page})=>{
 await page.setViewportSize({width,height:width===390?844:900});await page.goto('/');await page.evaluate(()=>document.fonts.ready);await expect(page.locator('h1')).toContainText('CASA VISTA');
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1)).toBeTruthy();
 await page.locator('#menu-toggle').click();await expect(page.locator('#menu-panel')).toBeVisible();await page.keyboard.press('Escape');await expect(page.locator('#menu-panel')).toBeHidden();
 async function scrollBeat(selector:string,p:number){await page.locator(selector).evaluate((e,progress)=>window.scrollTo(0,e.getBoundingClientRect().top+scrollY+(e.clientHeight-(e.firstElementChild as HTMLElement).offsetHeight)*progress),p);}
 await scrollBeat('.expand-scene',.95);await expect.poll(()=>page.locator('.expand-scene').evaluate(e=>Number((e as HTMLElement).style.getPropertyValue('--expand')))).toBeGreaterThan(.98);
 await scrollBeat('.expand-scene',.2);await expect.poll(()=>page.locator('.expand-scene').evaluate(e=>Number((e as HTMLElement).style.getPropertyValue('--expand')))).toBeLessThan(.4);
 await page.locator('.air-controls [data-place="gourmet"]').click();await expect(page.locator('#air-name')).toHaveText('Área gourmet');
 await page.locator('.air-controls [data-place="garage"]').click();await expect(page.locator('#air-name')).toHaveText('Garagem e acesso');
 await page.emulateMedia({reducedMotion:'reduce'});await expect(page.locator('#root > div')).not.toHaveClass(/motion-on/);await expect(page.locator('#final-title')).toBeVisible();
});
