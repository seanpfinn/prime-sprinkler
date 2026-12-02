const {chromium}=require('playwright');const {setup}=require('./harness');
const S=process.env.S;
(async()=>{const b=await chromium.launch();
for(const [w,h,name] of [[1440,900,'d'],[390,844,'m']]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
  await setup(p);
  await p.goto('file://'+S+'/site/index.html');await p.waitForTimeout(3500);
  await p.screenshot({path:`${S}/shots/hero-${name}.png`});
  const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
  const fl=await p.evaluate(()=>[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).join(','));
  await p.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'));document.querySelectorAll('img').forEach(i=>i.loading='eager')});await p.waitForTimeout(1500);await p.evaluate(async()=>{for(const i of document.images){try{await i.decode()}catch(e){}}});await p.waitForTimeout(300);
  await p.screenshot({path:`${S}/shots/full-${name}.png`,fullPage:true});
  console.log(name,'scrollWidth',sw,'errs',errs,'fonts',fl);
}
await b.close();})();
