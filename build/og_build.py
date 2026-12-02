"""Builds og/og-video.html: a 1200x630 composition driven by a deterministic render(t)."""
import base64, os, sys
B = os.path.dirname(os.path.abspath(__file__))
S = os.path.dirname(B)
OUT = sys.argv[1]
vb, db, dc, dr = open(os.path.join(B, 'logo-paths.txt')).read().split('\n')[:4]
photo = base64.b64encode(open(os.path.join(S, 'src', 'team-truck.jpg'), 'rb').read()).decode()

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Prime Sprinkler social preview</title>
<link href="https://fonts.googleapis.com/css2?family=Bitter:ital,wght@1,600&family=Hanken+Grotesk:wght@500;700&family=Montserrat:wght@800;900&display=swap" rel="stylesheet">
<style>
html,body{{margin:0;background:#f4efe3}}
.gb{{--logo-ink:transparent;--logo-red:transparent;--logo-cream:currentColor}}
#stage{{position:relative;width:1200px;height:630px;overflow:hidden;background:#f4efe3;font-family:'Hanken Grotesk',sans-serif}}
.badge{{position:absolute;left:18px;top:18px;right:18px;bottom:18px;background:#121211;border-radius:30px;overflow:hidden}}
.key{{position:absolute;left:28px;top:28px;right:28px;bottom:28px;border:3px solid #f6f1e4;border-radius:21px;z-index:5}}
.logo{{position:absolute;left:74px;top:66px;width:250px;will-change:transform,opacity}}
.eyebrow{{position:absolute;left:76px;top:176px;font:700 14px/1 'Hanken Grotesk';letter-spacing:.12em;text-transform:uppercase;color:#ff8f8f;display:flex;gap:10px;align-items:center;will-change:opacity}}
.eyebrow::before{{content:"";width:22px;height:2px;background:currentColor}}
.h1{{position:absolute;left:74px;top:196px;font:900 58px/1.06 'Montserrat';letter-spacing:-.03em;color:#fff8df}}
.ln{{display:block;overflow:hidden;padding:.2em .14em .12em;margin:-.2em -.14em -.12em;white-space:nowrap}}
.ln span{{display:block;will-change:transform}}
.h1 em{{font-family:'Bitter';font-style:italic;font-weight:600;color:#ff8f8f;letter-spacing:-.015em}}
.sub{{position:absolute;left:76px;top:404px;font:500 19px/1.4 'Hanken Grotesk';color:rgba(255,248,223,.82);will-change:opacity,transform}}
.sub b{{color:#fff8df}}
.frame{{position:absolute;left:660px;top:78px;width:470px;height:352px;border:3px solid #f6f1e4;border-radius:18px;overflow:hidden;will-change:transform,opacity}}
.frame img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;will-change:transform}}
.sticker{{position:absolute;left:612px;top:44px;width:124px;height:124px;border-radius:50%;background:#b5121b;color:#fff;display:grid;place-content:center;text-align:center;box-shadow:0 0 0 4px #121211,0 0 0 7px #f6f1e4;z-index:3;will-change:transform,opacity}}
.sticker b{{display:block;font:900 44px/1 'Montserrat';letter-spacing:-.03em;font-variant-numeric:tabular-nums}}
.sticker span{{display:block;font:700 11px/1.25 'Hanken Grotesk';letter-spacing:.06em;text-transform:uppercase;width:8.5em;margin:4px auto 0}}
.grass{{position:absolute;left:0;right:0;top:446px;height:56px;display:flex;color:#f6f1e4}}
.grass svg{{height:100%;width:auto;flex:none;transform-origin:50% 100%;will-change:transform}}
.strip{{position:absolute;left:0;right:0;top:500px;height:120px;background:#121211;border-top:3px solid #f6f1e4;overflow:hidden}}
.tick{{position:absolute;top:22px;left:0;white-space:nowrap;font:800 17px/1 'Montserrat';letter-spacing:.14em;text-transform:uppercase;color:#f6f1e4;will-change:transform}}
.tick i{{font-style:normal;color:#ff8f8f;margin:0 20px}}
.tabbar{{position:absolute;left:50%;top:548px;width:520px;margin-left:-260px;height:56px;border-radius:20px;background:#1d1d1b;box-shadow:0 0 0 2px #f6f1e4,0 16px 30px -10px rgba(0,0,0,.6);display:flex;align-items:center;gap:6px;padding:5px;box-sizing:border-box;z-index:6;will-change:transform,opacity}}
.tabbar .lg{{width:46px;height:46px;display:grid;place-items:center}}
.tabbar .lg svg{{width:36px}}
.tabbar .ti{{flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;color:rgba(255,248,223,.8);font:700 11px/1 'Hanken Grotesk';letter-spacing:.02em}}
.tabbar .ti svg{{width:20px;height:20px}}
.tabbar .cta{{height:46px;padding:0 20px;border-radius:15px;background:#b5121b;color:#fff;font:700 15px/46px 'Hanken Grotesk'}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><symbol id="brand-logo" viewBox="{vb}"><path fill="var(--logo-ink,#141414)" d="{db}"/><path fill="var(--logo-cream,#f6f1e4)" fill-rule="evenodd" d="{dc}"/><path fill="var(--logo-red,#a8141c)" fill-rule="evenodd" d="{dr}"/></symbol></svg>
<div id="stage">
 <div class="badge">
  <div class="key" id="key"></div>
  <svg class="logo" id="logo" viewBox="{vb}"><use href="#brand-logo"/></svg>
  <div class="eyebrow" id="eb">Lawn irrigation · Staten Island</div>
  <div class="h1"><span class="ln"><span id="l1">Staten Island</span></span><span class="ln"><span id="l2">sprinklers, done</span></span><span class="ln"><span id="l3">like <em>our own yard.</em></span></span></div>
  <div class="sub" id="sub">Family-owned since 1975 · <b>718-605-9685</b></div>
  <div class="frame" id="frame"><img id="ph" src="data:image/jpeg;base64,{photo}" alt=""></div>
  <div class="sticker" id="st"><b id="stn">0</b><span>seasons on Staten Island</span></div>
  <div class="grass" id="grass"></div>
  <div class="strip"><div class="tick" id="tick"></div></div>
  <div class="tabbar" id="tb"><span class="lg"><svg viewBox="58 36 104 130">{open(os.path.join(B,'mono-inner.txt')).read()}</svg></span>
   <span class="ti"><svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/></svg>Services</span>
   <span class="ti"><svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M4 5h16v11H9l-5 4z"/></svg>Reviews</span>
   <span class="ti"><svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>Call</span>
   <span class="cta">Get an estimate</span></div>
 </div>
</div>
<script>
const $=id=>document.getElementById(id);
const g=$('grass'); for(let i=0;i<4;i++){{ g.insertAdjacentHTML('beforeend','<svg viewBox="40 185 1030 77" class="gb"><use href="#brand-logo" x="5" y="5" width="1107" height="340"/></svg>'); }}
const blades=[...g.querySelectorAll('svg')];
const unit='Installation<i>•</i>Repair<i>•</i>Start-ups<i>•</i>Winterization<i>•</i>Driveway boring<i>•</i>Staten Island, NY<i>•</i>718-605-9685<i>•</i>';
$('tick').innerHTML=unit.repeat(6);
const clamp=x=>x<0?0:x>1?1:x, u=(t,a,b)=>clamp((t-a)/(b-a));
const ease=x=>1-Math.pow(1-x,3);
const spring=x=>x<=0?0:x>=1.6?1:1-Math.exp(-6.5*x)*Math.cos(9*x);
const fade=(t,a)=>u(t,a,a+.25);
function render(t){{
  $('key').style.opacity=fade(t,0);
  const lg=spring(u(t,.15,.15+1.6)*1.6/1); $('logo').style.opacity=fade(t,.15); $('logo').style.transform=`translate3d(0,${{(1-lg)*-40}}px,0)`;
  $('eb').style.opacity=fade(t,.5);
  [['l1',.6],['l2',.72],['l3',.84]].forEach(([id,a])=>{{ const p=ease(u(t,a,a+.8)); $(id).style.transform=`translate3d(0,${{(1-p)*110}}%,0)`; }});
  const fr=spring(u(t,1.2,2.8)*1.6); $('frame').style.opacity=fade(t,1.2); $('frame').style.transform=`translate3d(0,${{(1-fr)*36}}px,0) scale(${{.96+.04*fr}})`;
  $('ph').style.transform=`scale(${{1.0+0.07*u(t,1.2,8)}})`;
  const sp=spring(u(t,2.0,3.6)*1.6); $('st').style.opacity=fade(t,2.0); $('st').style.transform=`rotate(${{-30+22*sp}}deg) scale(${{.4+.6*sp}})`;
  $('stn').textContent=Math.round(51*ease(u(t,2.2,3.4)));
  blades.forEach((b,i)=>{{ const p=spring(u(t,2.6+i*.08,2.6+i*.08+1.4)*1.6/1.4*1.4); b.style.transform=`scaleY(${{Math.max(0,p)}})`; }});
  const tk=Math.round(Math.max(0,t-2.4)*60); $('tick').style.transform=`translate3d(${{-tk}}px,0,0)`;
  $('sub').style.opacity=u(t,3.2,3.45); $('sub').style.transform=`translate3d(0,${{(1-ease(u(t,3.2,3.9)))*14}}px,0)`;
  const tb=spring(u(t,6.0,7.6)*1.6); $('tb').style.opacity=u(t,6.0,6.25); $('tb').style.transform=`translate3d(0,${{(1-tb)*110}}px,0)`;
}}
window.render=render; render(0);
</script></body></html>'''
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'og-video.html'), 'w').write(html)
print('ok')
