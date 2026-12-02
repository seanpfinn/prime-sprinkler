const fs=require('fs'),path=require('path');
const S=process.env.S;
const fonts={Montserrat:'Montserrat[wght].ttf','Hanken Grotesk':'HankenGrotesk[wght].ttf','Red Hat Mono':'RedHatMono[wght].ttf'};
const css=Object.entries(fonts).map(([f,file])=>`@font-face{font-family:'${f}';src:url(data:font/ttf;base64,${fs.readFileSync(S+'/fonts/'+file).toString('base64')}) format('truetype');font-weight:100 900;}`).join('')+
`@font-face{font-family:'Bitter';font-style:italic;src:url(data:font/ttf;base64,${fs.readFileSync(S+'/fonts/Bitter-Italic[wght].ttf').toString('base64')}) format('truetype');font-weight:100 900;}`;
const stand=['team-truck.jpg','spray-close.jpg','van-sign.jpg'].map(f=>fs.readFileSync(S+'/src/'+f));
async function setup(page){
  await page.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.fulfill({status:200,contentType:'text/css',body:''}));
  let k=0;
  await page.route(/primesprinkler\.com/,r=>{const u=r.request().url(); if(/\.mp4/.test(u)) return r.fulfill({status:404,body:''});
    const b=/team-truck/.test(u)?stand[0]:/spray|lawn/.test(u)?stand[1]:stand[(k++)%3]; return r.fulfill({status:200,contentType:'image/jpeg',body:b});});
  await page.addInitScript(c=>{document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=c;document.head.appendChild(s);});},css);
}
module.exports={setup};
