const {chromium}=require('playwright');
(async()=>{
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file:///home/user/shortvideo/scene.html');
  await p.waitForTimeout(800);
  for(const t of process.argv.slice(2).map(Number)){
    await p.evaluate(x=>window.setTime(x),t);
    await p.waitForTimeout(60);
    await p.screenshot({path:`/home/user/shortvideo/still_${t}.jpg`,type:'jpeg',quality:88});
  }
  await b.close();
})();
