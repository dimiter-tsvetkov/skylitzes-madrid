const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:800}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+process.cwd()+'/site/skylitzes.html');await p.waitForTimeout(500);
const im=p.locator('#viewer .scan img, .scan img').first();await im.scrollIntoViewIfNeeded();await im.click();
console.log('open',await p.evaluate(()=>!document.getElementById('zv').hidden));
await p.click('#zin');await p.click('#zin');console.log(await p.textContent('#zpct'));
await p.click('#zfit');console.log(await p.textContent('#zpct'));
await p.keyboard.press('Escape');console.log('closed',await p.evaluate(()=>document.getElementById('zv').hidden));
console.log(errs);await b.close()})()
