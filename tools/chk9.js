const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/site/skylitzes.html#fb027');await p.waitForTimeout(800);
const r=await p.evaluate(()=>{
const lis=[...document.querySelectorAll('li[id^="n-"]')];const ids=lis.map(l=>l.id);
const nums=lis.map(l=>l.querySelector('.nn')?.textContent);
const anch=[...document.querySelectorAll('a.anm')];
const aid=[...document.querySelectorAll('[id^="a-"]')].map(x=>x.id);
const missing=lis.filter(l=>l.querySelector('.toa')&&!document.getElementById(l.querySelector('.toa').getAttribute('href').slice(1))).length;
return {notes:lis.length,dupIds:ids.length-new Set(ids).size,dupNums:nums.length-new Set(nums).size,anm:anch.length,dupA:aid.length-new Set(aid).size,missing,maxnum:Math.max(...nums.map(Number)),multi:lis.filter(l=>l.querySelectorAll('.toa').length>1).length}});
console.log(JSON.stringify(r));await b.close()})()
