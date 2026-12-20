// node still.js 3 10 25 ...  -> stills/still_<t>.jpg
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{
  const dir=path.join(__dirname,'stills');fs.mkdirSync(dir,{recursive:true});
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file://'+path.join(__dirname,'scene.html'));await p.waitForTimeout(800);
  for(const t of process.argv.slice(2).map(Number)){
    await p.evaluate(x=>window.setTime(x),t);
    await p.screenshot({path:path.join(dir,`still_${t}.jpg`),type:'jpeg',quality:85});
  }
  await b.close();
})();
