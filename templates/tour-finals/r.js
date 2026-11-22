const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/tf28.html');await p.waitForTimeout(1500);
for(let i=1;i<=4;i++){const el=await p.$('#s'+i);await el.screenshot({path:`tf28-${i}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
