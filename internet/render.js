// node render.js [out.mp4] [workers]  -> วิดีโอไม่มีเสียง 1080x1920 30fps
// แบ่งช่วงเวลาให้หลาย Chromium ช่วยกันถ่าย แล้วต่อไฟล์ด้วย ffmpeg concat
const {chromium}=require('playwright');const {spawn,execFileSync}=require('child_process');
const path=require('path');const fs=require('fs');
const FPS=30,OUT=process.argv[2]||path.join(__dirname,'internet-th-v1.mp4'),W=+(process.argv[3]||3);
async function part(k,i0,i1){
  const file=path.join(__dirname,`_part${k}.mp4`);
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-i','-',
    '-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-r',String(FPS),file],{stdio:['pipe','inherit','inherit']});
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file://'+path.join(__dirname,'scene.html'));await p.waitForTimeout(900);
  for(let i=i0;i<i1;i++){
    await p.evaluate(x=>window.setTime(x),i/FPS);
    const buf=await p.screenshot({type:'jpeg',quality:90});
    if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
    if((i-i0)%600===0)console.log(`worker ${k}: ${i-i0}/${i1-i0}`);
  }
  ff.stdin.end();await b.close();
  const code=await new Promise(r=>ff.on('close',r));if(code)throw new Error('ffmpeg '+code);
  return file;
}
(async()=>{
  const b=await chromium.launch();const p=await b.newPage();
  await p.goto('file://'+path.join(__dirname,'scene.html'));
  const TOTAL=await p.evaluate(()=>window.TOTAL);await b.close();
  const N=Math.round(TOTAL*FPS),step=Math.ceil(N/W);const t0=Date.now();
  const files=await Promise.all([...Array(W).keys()].map(k=>part(k,k*step,Math.min(N,(k+1)*step))));
  const list=path.join(__dirname,'_parts.txt');fs.writeFileSync(list,files.map(f=>`file '${f}'`).join('\n'));
  execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-safe','0','-i',list,'-c','copy','-movflags','+faststart',OUT]);
  files.forEach(f=>fs.unlinkSync(f));fs.unlinkSync(list);
  console.log(`done ${OUT}  ${N} frames  ${((Date.now()-t0)/1000).toFixed(0)}s`);
})();
