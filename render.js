const {chromium}=require('playwright');
const {spawn}=require('child_process');
const FPS=30, DUR=150, N=FPS*DUR;
(async()=>{
  const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',String(FPS),'-i','-',
    '-i','/home/user/shortvideo/audio/final_mix.wav',
    '-af','apad','-shortest','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p',
    '-r',String(FPS),'-c:a','aac','-b:a','128k','/home/user/shortvideo/codex-th-v2.mp4'],
    {stdio:['pipe','ignore','pipe']});
  let err='';ff.stderr.on('data',d=>{err+=d;if(err.length>4000)err=err.slice(-2000);});
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file:///home/user/shortvideo/scene.html');
  await p.waitForTimeout(900);
  const t0=Date.now();
  for(let i=0;i<N;i++){
    const t=i/FPS;
    await p.evaluate(x=>window.setTime(x),t);
    const buf=await p.screenshot({type:'jpeg',quality:88});
    if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
    if(i%450===0)console.log(`frame ${i}/${N}  ${((Date.now()-t0)/1000).toFixed(0)}s`);
  }
  ff.stdin.end();await b.close();
  const code=await new Promise(r=>ff.on('close',r));
  console.log('ffmpeg exit',code);
  if(code!==0)console.log(err);
})();
