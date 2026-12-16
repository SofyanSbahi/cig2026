// Capture image par image de constellation.html?video (1920x1080, 30 i/s, 48 s) dans ./frames
// Usage : node tools/ouverture_capture.js && python3 tools/ouverture_musique.py
//   ffmpeg -framerate 30 -i frames/f%05d.jpg -i music.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest media/CIG2026_ouverture.mp4
const {chromium}=require('playwright');const path=require('path');require('fs').mkdirSync('frames',{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+path.resolve(__dirname,'..','constellation.html')+'?video');await p.waitForTimeout(800);
const FPS=30,DUR=48000,N=Math.round(DUR/1000*FPS);
for(let f=0;f<N;f++){await p.evaluate(t=>window.__seek(t),f*1000/FPS);
 await p.screenshot({path:`frames/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});
 if(f%240===0)console.log('frame',f,'/',N);}
console.log('errors',errs);await b.close()})();
