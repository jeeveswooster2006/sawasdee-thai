const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:240},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/sub.html');await p.evaluate(()=>document.fonts.ready);
const fs=require('fs');fs.mkdirSync(__dirname+'/fr',{recursive:true});
const N=Math.round(4.2*30);
for(let i=0;i<N;i++){await p.evaluate(t=>frame(t),i/30);await p.locator('#stage').screenshot({path:`${__dirname}/fr/f${String(i).padStart(3,'0')}.png`,omitBackground:true});}
await b.close();})();
