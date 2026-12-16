// Capture image par image de constellation.html (1920x1080, 30 i/s) dans ./frames
// Usage :
//   vidéo d'ouverture (54 s, avec musique) : node tools/ouverture_capture.js video 54000
//   boucle d'accueil (48 s, muette)        : node tools/ouverture_capture.js loop 48000
// puis : ffmpeg -framerate 30 -i frames/f%05d.jpg [-i music.wav] -c:v libx264 -crf 18 -pix_fmt yuv420p ...
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const MODE=process.argv[2]||'video',DUR=+(process.argv[3]||54000),OUT=process.argv[4]||'frames',ONLY=process.argv[5];
fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+path.resolve(__dirname,'..','constellation.html')+'?'+MODE);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const FPS=30,N=Math.round(DUR/1000*FPS);
const list=ONLY?ONLY.split(',').map(ms=>Math.round(+ms/1000*FPS)):[...Array(N).keys()];
for(const f of list){await p.evaluate(t=>window.__seek(t),f*1000/FPS);
 await p.screenshot({path:`${OUT}/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});
 if(f%300===0)console.log('frame',f,'/',N);}
console.log('errors',errs);await b.close()})();
