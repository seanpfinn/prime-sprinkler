var Yd=(function(){
    var svg=document.getElementById('yardsvg'); if(!svg) return null;
    var $=function(id){ return document.getElementById(id) };
    var HEADS={z1:[330,120],z2:[400,230,50]}, ZX={z1:672,z2:700}, ZY={z1:364,z2:384};
    function clamp(x){ return x<0?0:x>1?1:x }
    function u(t,a,b){ return clamp((t-a)/(b-a)) }
    function e3(x){ return 1-Math.pow(1-x,3) }
    function mix(a,b,k){ return 'rgb('+a.map(function(v,i){return Math.round(v+(b[i]-v)*k)}).join(',')+')' }
    function bell(x){ return x<=0||x>=1?0:Math.sin(Math.PI*x) }
    var flow={}; ['main','cu','pvb','z1','z2'].forEach(function(k){ var el=$('w-'+k); flow[k]={el:el,L:el.getTotalLength()} });
    var heads=[]; Object.keys(HEADS).forEach(function(z){ var L=flow[z].L, v=ZY[z]-354; HEADS[z].forEach(function(x){
      var r=$('w-r'+x); heads.push({x:x,z:z,riser:{el:r,L:r.getTotalLength()},dHead:v+(ZX[z]-x),pop:$('pp'+x),spray:$('s'+x),puff:$('pf'+x),ring:$('rg'+x)}); }) });
    function seg(f,a,b){ a=clamp(a); b=clamp(b); var L=f.L; if(b<=a){ f.el.style.strokeDasharray='0 '+(L*2); f.el.style.strokeDashoffset=0; return; }
      f.el.style.strokeDasharray=((b-a)*L)+' '+(L*2); f.el.style.strokeDashoffset=(-a*L); }
    /* air dots */
    var airG=$('air'), airPaths=[flow.cu,flow.pvb,flow.z1,flow.z2], dots=[];
    airPaths.forEach(function(f,pi){ for(var i=0;i<7;i++){ var c=document.createElementNS('http://www.w3.org/2000/svg','circle'); c.setAttribute('r',2.4); airG.appendChild(c); dots.push({c:c,f:f,i:i}); } });
    /* snow */
    var snowG=$('snow'), flakes=[], seed=11; function rnd(){ seed=(seed*16807)%2147483647; return seed/2147483647 }
    for(var i=0;i<70;i++){ var c=document.createElementNS('http://www.w3.org/2000/svg','circle'); c.setAttribute('r',(1.2+rnd()*2.2).toFixed(1)); snowG.appendChild(c); flakes.push({c:c,x:rnd()*1200,s:22+rnd()*30,p:rnd(),w:rnd()*6.28}); }
    var rachioTxt=$('rachio-txt'), rachioRing=$('rachio-ring'), shut=$('shut-h');
    var T={spring:6.2,winter:6.4};
    var steps={spring:['Pressurize the system','Check each zone','Inspect heads and valves','Adjust coverage','Reprogram the controller'],winter:['Shut down the supply','Blow out the lines with compressed air','Protect components from freeze damage']};
    function state(mode,t){
      var s={}; if(mode==='spring'){
        s.W=1-e3(u(t,0,.9)); s.shut=90*(1-u(t,.3,.6));
        s.f={main:[0,1],cu:[0,u(t,.6,1.4)],pvb:[0,u(t,1.4,2.0)],z1:[0,u(t,2.0,2.9)],z2:[0,u(t,2.9,3.8)]};
        s.zd={z1:u(t,2.0,2.9),z2:u(t,2.9,3.8)}; s.air=0; s.airFront=0;
        s.step=t<2?0:t<3.8?1:t<4.6?2:t<5.4?3:4; s.inspect=bell(u(t,3.8,4.6)); s.adjust=u(t,4.6,5.4);
        s.rachio=t>=5.4?'SPRING':t>.3?'ON':'OFF'; s.cover=s.W; s.retract=0; s.sprayMul=1;
      } else {
        s.W=e3(u(t,4.0,5.6)); s.shut=90*u(t,.3,.8);
        var a={cu:u(t,1.0,1.6),pvb:u(t,1.6,2.0),z1:u(t,2.0,3.0),z2:u(t,2.2,3.4)};
        s.f={main:[0,1],cu:[a.cu,1],pvb:[a.pvb,1],z1:[a.z1,1],z2:[a.z2,1]};
        s.zd={z1:1,z2:1}; s.airFront=a; s.air=u(t,1.0,1.2)*(1-u(t,3.6,4.0));
        s.step=t<1?0:t<3.8?1:2; s.inspect=0; s.adjust=1; s.rachio=t>=4.5?'WINTER':t>=.3?'OFF':'SPRING';
        s.cover=u(t,4.2,4.8); s.retract=u(t,3.9,4.5); s.sprayMul=1-u(t,0,.7); s.t=t;
      }
      return s;
    }
    var clock=0;
    function draw(mode,t){
      var s=state(mode,t);
      Object.keys(s.f).forEach(function(k){ seg(flow[k],s.f[k][0],s.f[k][1]) });
      heads.forEach(function(h){
        var L=flow[h.z].L, ext=L+h.riser.L+40, d, rf, pop, airAt=0;
        if(mode==='spring'){ d=s.zd[h.z]*ext; rf=clamp((d-h.dHead)/h.riser.L); pop=clamp((d-h.dHead-h.riser.L)/30); seg(h.riser,0,rf);
          var sp=pop*(.55+.45*s.adjust); h.spray.setAttribute('transform','translate('+h.x+' 278) scale('+sp.toFixed(3)+')'); h.spray.setAttribute('opacity',pop?1:0);
          h.puff.setAttribute('opacity',0);
        } else {
          var af=s.airFront[h.z]*ext; airAt=clamp((af-h.dHead)/h.riser.L); seg(h.riser,airAt,1);
          pop=1-s.retract; var sp2=s.sprayMul; h.spray.setAttribute('transform','translate('+h.x+' 278) scale('+sp2.toFixed(3)+')'); h.spray.setAttribute('opacity',sp2>0.01?1:0);
          var arrive=(h.dHead+h.riser.L)/ext; var zs=h.z==='z1'?[2.0,3.0]:[2.2,3.4]; var ta=zs[0]+(zs[1]-zs[0])*arrive; var pb=bell(u(t,ta,ta+.9));
          h.puff.setAttribute('opacity',(pb*.9).toFixed(3)); h.puff.setAttribute('transform','translate('+h.x+' '+(280-pb*10).toFixed(1)+') scale('+(.6+pb*.6).toFixed(3)+')');
        }
        h.pop.setAttribute('transform','translate(0 '+(-12*pop).toFixed(2)+')');
        h.ring.setAttribute('opacity',(s.inspect*.95).toFixed(3));
      });
      $('rg-v').setAttribute('opacity',(s.inspect*.95).toFixed(3));
      /* air dots */
      dots.forEach(function(o){ var k=o.f===flow.cu?'cu':o.f===flow.pvb?'pvb':o.f===flow.z1?'z1':'z2'; var fr=s.airFront?s.airFront[k]||0:0;
        if(!s.air||fr<=0){ o.c.setAttribute('opacity',0); return; }
        var dd=((o.i/7+clock*.55)%1)*fr*o.f.L; var p=o.f.el.getPointAtLength(dd); o.c.setAttribute('cx',p.x.toFixed(1)); o.c.setAttribute('cy',p.y.toFixed(1)); o.c.setAttribute('opacity',(s.air*.95).toFixed(2)); });
      shut.setAttribute('transform','rotate('+s.shut.toFixed(1)+' 1050 432)');
      rachioTxt.textContent=s.rachio; rachioTxt.setAttribute('fill',s.rachio==='WINTER'?'#9fd7ff':s.rachio==='OFF'?'#5f7a66':'#7cf09a');
      rachioRing.setAttribute('stroke',s.rachio==='SPRING'?'#7cf09a':s.rachio==='WINTER'?'#9fd7ff':'#555');
      var W=s.W; $('sky-w').setAttribute('opacity',W.toFixed(3)); var gc=mix([90,154,66],[176,168,136],W), lc=mix([79,138,58],[150,142,112],W); $('g-lawn').style.color=gc; $('g-side').style.color=gc; $('lawn-a').setAttribute('fill',lc); $('lawn-b').setAttribute('fill',lc);
      $('frost').setAttribute('height',(46*W).toFixed(1)); $('frost-line').setAttribute('y1',(302+46*W).toFixed(1)); $('frost-line').setAttribute('y2',(302+46*W).toFixed(1));
      $('frost-line').setAttribute('opacity',W.toFixed(2)); $('frost-l').setAttribute('opacity',W.toFixed(2)); $('frost-l').setAttribute('y',(298+46*W).toFixed(1));
      $('snow-ground').setAttribute('height',(5*W).toFixed(2)); $('snow-ground').setAttribute('y',(299-5*W).toFixed(2));
      $('roof-snow').setAttribute('height',0);
      $('pvb-cover').setAttribute('opacity',s.cover.toFixed(3));
      snowG.setAttribute('opacity',W.toFixed(3));
      if(W>0.01) flakes.forEach(function(f){ var y=((f.p*320+clock*f.s)%320)-10; f.c.setAttribute('cx',(f.x+Math.sin(clock*.8+f.w)*8).toFixed(1)); f.c.setAttribute('cy',y.toFixed(1)); });
      return s;
    }
    return {draw:draw,T:T,steps:steps,setClock:function(c){clock=c}};
  })();
  if(Yd){
    var yMode=null, yT=0, yPlaying=false, yStart=0, yRaf=0, yPlayed=false, yVisible=false, yLastStep=-1;
    var nowEl=document.getElementById('yardNow'), labEl=document.getElementById('yardLab'), lists={spring:document.getElementById('steps-spring'),winter:document.getElementById('steps-winter')};
    var mBtns={spring:document.getElementById('m-spring'),winter:document.getElementById('m-winter')};
    var nyM=ny.getMonth(), defMode=(nyM>=9||nyM<=1)?'winter':'spring';
    function setUI(mode,step,announce){
      Object.keys(mBtns).forEach(function(k){ mBtns[k].setAttribute('aria-pressed',k===mode) });
      labEl.textContent=mode==='spring'?'Spring start-up':'Winterization';
      Object.keys(lists).forEach(function(k){ lists[k].hidden=k!==mode });
      [].forEach.call(lists[mode].children,function(li,i){ li.classList.toggle('on',i===step); li.classList.toggle('done',i<step); if(i===step) li.setAttribute('aria-current','step'); else li.removeAttribute('aria-current'); });
      if(step!==yLastStep||announce){ nowEl.textContent='Step '+(step+1)+' of '+Yd.steps[mode].length+': '+Yd.steps[mode][step]; yLastStep=step; }
    }
    function frame(ts){
      yRaf=0; var c=ts/1000; Yd.setClock(c);
      if(yPlaying){ yT=(ts-yStart)/1000; if(yT>=Yd.T[yMode]){ yT=Yd.T[yMode]; yPlaying=false; } }
      var s=Yd.draw(yMode,yT); setUI(yMode,s.step);
      if(yPlaying || (yVisible && s.W>0.01 && !reduce)) yRaf=requestAnimationFrame(frame);
    }
    function play(mode){ yMode=mode; yLastStep=-1; if(reduce){ yT=Yd.T[mode]; var s=Yd.draw(mode,yT); setUI(mode,s.step,true); return; }
      yPlaying=true; yStart=performance.now(); if(!yRaf) yRaf=requestAnimationFrame(frame); }
    yMode=defMode; var s0=Yd.draw(defMode,0); setUI(defMode,s0.step);
    Object.keys(mBtns).forEach(function(k){ mBtns[k].addEventListener('click',function(){ yPlayed=true; play(k) }) });
    document.getElementById('m-replay').addEventListener('click',function(){ yPlayed=true; play(yMode) });
    var yardSec=document.getElementById('yard');
    window.__yardCheck=function(vh){ var r=document.getElementById('yardsvg').getBoundingClientRect(); var vis=r.bottom>0&&r.top<vh; var was=yVisible; yVisible=vis;
      if(!yPlayed && r.top<vh*0.7 && r.bottom>vh*0.2){ yPlayed=true; play(defMode); }
      else if(vis && !was && !yRaf && !reduce) yRaf=requestAnimationFrame(frame); };
  }
