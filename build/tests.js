const {chromium}=require('playwright');const {setup}=require('./harness');const S=process.env.S;
const axePath=S+'/node_modules/axe-core/axe.min.js';
(async()=>{const b=await chromium.launch();
for(const [w,h] of [[1440,900],[390,844],[360,740]]){
  for(const rm of ['no-preference','reduce']){
    const p=await b.newPage({viewport:{width:w,height:h},reducedMotion:rm});const errs=[];p.on('pageerror',e=>errs.push(e.message));
    await setup(p);await p.goto('file://'+S+'/site/index.html');await p.waitForTimeout(rm==='reduce'?600:3200);
    await p.addStyleTag({content:'html{scroll-behavior:auto!important}'});
    const ov=await p.evaluate(()=>{const vw=innerWidth;return {sw:document.documentElement.scrollWidth,vw,bad:[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>vw+1&&!e.closest('.chips ul,.tablist,.vthumbs,.gal-grid,.rev-grid,.yard-svg,.mnav,svg')}).slice(0,5).map(e=>e.className)}});
    const tb=async()=>p.evaluate(()=>{const t=document.getElementById('tabbar');const cs=getComputedStyle(t);const r=t.getBoundingClientRect();return {disp:cs.display,tf:cs.transform,bottomIn:r.bottom<=innerHeight,on:[...t.querySelectorAll('.ti.on')].map(a=>a.dataset.spy)}});
    const res={hero:await tb()};
    for(const id of ['services','reviews','yard','contact']){ await p.evaluate(id=>{const e=document.getElementById(id);scrollTo(0,e.getBoundingClientRect().top+scrollY-innerHeight*0.3)},id); await p.waitForTimeout(250); res[id]=await tb(); }
    await p.evaluate(()=>scrollTo(0,document.body.scrollHeight)); await p.waitForTimeout(250); res.footer=await tb();
    console.log(w,rm,'overflow',JSON.stringify(ov),'errs',errs.length?errs:'none');
    console.log('  tabbar',JSON.stringify(res));
    await p.close();
  }
}
// axe
for(const [w,h] of [[1440,900],[390,844]]){
  const p=await b.newPage({viewport:{width:w,height:h},reducedMotion:'reduce'});await setup(p);await p.goto('file://'+S+'/site/index.html');await p.waitForTimeout(800);
  await p.evaluate(()=>document.querySelectorAll('.rv').forEach(e=>e.classList.add('in')));
  await p.addScriptTag({path:axePath});
  const r=await p.evaluate(async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']}});return r.violations.map(v=>({id:v.id,n:v.nodes.length,ex:v.nodes.slice(0,3).map(n=>n.target.join(' ')+' '+JSON.stringify((n.any[0]||{}).data||'').slice(0,120))}))});
  console.log('axe',w,JSON.stringify(r,null,1));
  await p.close();
}
// tabs keyboard + layout stability
{ const p=await b.newPage({viewport:{width:1440,height:900}});await setup(p);await p.goto('file://'+S+'/site/index.html');await p.waitForTimeout(1200);
  await p.focus('#t-install');await p.keyboard.press('ArrowRight');let a=await p.evaluate(()=>[document.activeElement.id,document.getElementById('p-repair').hidden]);
  await p.keyboard.press('End');let c=await p.evaluate(()=>[document.activeElement.id,document.getElementById('p-bore').hidden]);
  await p.keyboard.press('Home');let d=await p.evaluate(()=>document.activeElement.id);
  console.log('tabs keys',a,c,d);
  for(const [w,h] of [[1440,900],[390,844],[360,740]]){ await p.setViewportSize({width:w,height:h}); await p.waitForTimeout(400);
    const hs=[]; for(const id of ['t-install','t-repair','t-season','t-bore']){ await p.click('#'+id); hs.push(await p.evaluate(()=>[Math.round(document.getElementById('panels').getBoundingClientRect().height),Math.round(document.getElementById('puller').getBoundingClientRect().top+scrollY)].join('/'))); }
    console.log('panels stable',w,hs.join(' ')); }
  // first tab = skip link
  await p.setViewportSize({width:1440,height:900}); await p.goto('file://'+S+'/site/index.html'); await p.waitForTimeout(500); await p.keyboard.press('Tab'); console.log('first tab',await p.evaluate(()=>document.activeElement.className));
  await p.close(); }
// menu
{ const p=await b.newPage({viewport:{width:390,height:844}});await setup(p);await p.goto('file://'+S+'/site/index.html');await p.waitForTimeout(1500);
  await p.click('#menuBtn');await p.waitForTimeout(300);const f=await p.evaluate(()=>[document.activeElement.textContent,document.getElementById('menuBtn').getAttribute('aria-expanded')]);
  await p.keyboard.press('Escape');await p.waitForTimeout(200);const g=await p.evaluate(()=>[document.activeElement.id,document.getElementById('menuBtn').getAttribute('aria-expanded')]);
  console.log('menu',f,g); await p.close(); }
await b.close();})();
