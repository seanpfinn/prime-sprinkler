const {chromium}=require('playwright');const {setup}=require('./harness');const {spawn}=require('child_process');const fs=require('fs');const S=process.env.S;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});await setup(p);
await p.goto('file://'+S+'/site/og/og-video.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const out=S+'/site/og/og-video.tmp.mp4';
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate','60','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',out],{stdio:['pipe','ignore','inherit']});
const N=480;for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/60);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i===N-1){await p.evaluate(()=>render(8));await p.screenshot({path:S+'/site/og/og-image.jpg',type:'jpeg',quality:90});}}
ff.stdin.end();ff.on('close',c=>{if(c===0)fs.renameSync(out,S+'/site/og/og-video.mp4');console.log('ffmpeg',c);b.close();});})();
