import {createRequire} from 'module';const r=createRequire('/tmp/w/');const {chromium}=r('playwright-core');
const url=process.argv[2]||'file:///tmp/site/index.html';const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const [n,w,s] of [['m',390,'light'],['d',1200,'light'],['k',390,'dark']]){const p=await b.newPage({viewport:{width:w,height:850},colorScheme:s});await p.goto(url);
await p.evaluate(async()=>{for(const i of document.images){i.loading='eager'}await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))});
console.log(n,await p.evaluate(()=>({over:document.documentElement.scrollWidth-innerWidth,broken:[...document.images].filter(i=>!i.naturalWidth).length,imgs:document.images.length,anch:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.querySelector(a.getAttribute('href'))).length,h:document.body.scrollHeight})));
await p.screenshot({path:`/tmp/r2/pg_${n}.png`,fullPage:true})}await b.close()
