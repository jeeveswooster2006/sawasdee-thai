const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1800},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/art.html');await p.waitForTimeout(800);await p.evaluate(()=>document.fonts.ready);
await (await p.$('#bg')).screenshot({path:__dirname+'/tiktok-background-3d.png'});
const av=await b.newPage({viewport:{width:1600,height:1800},deviceScaleFactor:1.5});await av.goto('file://'+__dirname+'/art.html');await av.waitForTimeout(800);
await (await av.$('#av')).screenshot({path:__dirname+'/tiktok-avatar-3d.png'});await b.close()})();
