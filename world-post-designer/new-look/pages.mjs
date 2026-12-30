import {createRequire} from 'module'; const {chromium}=createRequire('/home/user/Cozy-7/')('playwright');
const N='/tmp/claude-0/s/504754327388/scratchpad/newlook/'; const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1255,height:1796},deviceScaleFactor:2});
p.on('requestfailed',r=>console.log('FAILED',r.url().slice(-90)));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+N+'pages.html'); await p.waitForSelector('body[data-ok]'); await p.waitForTimeout(300); const s=await p.$$('.pg'); let i=0; for(const e of s) await e.screenshot({path:`${N}pg${++i}.png`});
if(process.argv[2]) await p.pdf({path:N+process.argv[2],width:'332mm',height:'475mm',printBackground:true,preferCSSPageSize:true}); await b.close(); console.log(i,'pages');
