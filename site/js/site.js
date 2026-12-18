{
const d=document,R=d.documentElement,$=(s,e=d)=>e.querySelector(s),$$=(s,e=d)=>[...e.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;
const XVT='CSSViewTransitionRule' in window;
const clamp=(v,a=0,b=1)=>v<a?a:v>b?b:v;
const EZ='cubic-bezier(.16,1,.3,1)';
R.classList.add('js');if(!XVT)R.classList.add('novt');
const RTL=(R.dir||'rtl')==='rtl';
let I={};try{I=JSON.parse(($('#i18n')||{}).textContent||'{}')}catch(e){}
let lenis=null;

/* words */
function split(el){
 const walk=n=>{[...n.childNodes].forEach(c=>{
  if(c.nodeType===3){
   const f=d.createDocumentFragment();
   c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const w=d.createElement('span');w.className='w';const s=d.createElement('span');s.textContent=t;w.append(s);f.append(w)});
   c.replaceWith(f);
  }else if(c.nodeType===1&&c.tagName.toLowerCase()!=='svg')walk(c);
 })};
 walk(el);$$('.w',el).forEach((w,i)=>w.style.setProperty('--i',i));
}
$$('.split,.hero h1').forEach(split);

/* intro, first visit only */
let seen=null;try{seen=sessionStorage.getItem('es-intro')}catch(e){}
const intro=!RM&&!seen&&$('#esp');
const start=intro?1250:120;
if(intro){
 const it=d.createElement('div');it.id='intro';it.setAttribute('aria-hidden','true');
 it.innerHTML='<svg viewBox="2 6 72 36">'+$('#esp').innerHTML.replace(/<path /g,'<path pathLength="1" ')+'</svg><i></i>';
 d.body.append(it);
 requestAnimationFrame(()=>requestAnimationFrame(()=>it.classList.add('go')));
 let gone=false;const out=()=>{if(gone)return;gone=true;it.classList.add('out');setTimeout(()=>it.remove(),1100)};
 const tm=setTimeout(out,1150);it.addEventListener('click',()=>{clearTimeout(tm);out()});
 try{sessionStorage.setItem('es-intro','1')}catch(e){}
}

/* hero entrance: words fall into place */
const hero=$('.hero'),hws=$$('.hero h1 .w');
if(hero&&!RM){
 hws.forEach((w,i)=>{const x=(Math.random()-.5)*130,y=(Math.random()-.5)*90,r=(Math.random()-.5)*16;
  w.animate([{transform:`translate(${x}px,${y}px) rotate(${r}deg)`,opacity:0},{transform:'none',opacity:1}],{duration:1500,delay:start+i*80,easing:EZ,fill:'backwards'})});
 $$('.hero .hi').forEach((e,i)=>e.animate([{transform:'translateY(18px)',opacity:0},{transform:'none',opacity:1}],{duration:1100,delay:start+420+i*100,easing:EZ,fill:'backwards'}));
}
setTimeout(()=>R.classList.add('ready'),start+hws.length*80+650);
if(hero&&FINE&&!RM){
 let base=null;
 const mk=()=>{base=hws.map(w=>{const r=w.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2+scrollY]})};
 addEventListener('resize',()=>{base=null});
 hero.addEventListener('pointermove',e=>{
  if(!R.classList.contains('ready'))return;if(!base)mk();
  hws.forEach((w,i)=>{const dx=base[i][0]-e.clientX,dy=base[i][1]-scrollY-e.clientY,dd=Math.hypot(dx,dy)||1,f=Math.max(0,1-dd/240)**2*12;w.style.translate=`${(dx/dd*f).toFixed(2)}px ${(dy/dd*f).toFixed(2)}px`});
 });
 hero.addEventListener('pointerleave',()=>hws.forEach(w=>w.style.translate=''));
}

/* living line field: tangled at rest, straight as you scroll */
function field(cv){
 const g=cv.getContext('2d'),host=cv.parentElement,band=cv.dataset.mode==='band';
 let colA=null,W=0,H=0,C=12,cols=0,rows=0,F=new Float32Array(1),amp=RM?.8:(intro?0:.55),tA=RM?.8:(intro?0:.55),mx=0,my=0,tx=0,ty=0,mi=0,ti=0,sh=.3,tsh=.3,on=true,raf=0,ok=band;
 const T0=performance.now()-Math.random()*20000;
 function rs(){const dp=Math.min(devicePixelRatio||1,band?1:1.25);W=cv.clientWidth;H=cv.clientHeight;cv.width=Math.round(W*dp);cv.height=Math.round(H*dp);g.setTransform(dp,0,0,dp,0,0);C=W<700?10:(W>1500?13:12);cols=Math.ceil(W/C)+2;rows=Math.ceil(H/C)+2;F=new Float32Array(cols*rows)}
 function frame(t){
  if(!W||!H)return;
  const s=1/Math.max(190,Math.min(W,H)*.34),A=amp*Math.min(104,Math.max(40,H*.1)),R2=190*190,gap=W<700?8:9;
  let i0=0,i1=cols,j1=rows;
  if(!band){if(W>860){if(RTL)i1=Math.min(cols,Math.ceil(W*.7/C)+2);else i0=Math.max(0,Math.floor(W*.3/C)-2)}else j1=Math.min(rows,Math.ceil(H*.58/C)+2)}
  if(!colA||colA.length!==cols){colA=new Float32Array(cols)}
  for(let i=i0;i<i1;i++)colA[i]=Math.sin(i*C*s*1.3-t*.19);
  for(let j=0;j<j1;j++){const y=j*C,Y=y*s,rowA=Math.sin(Y*1.7+t*.21);for(let i=i0;i<i1;i++){const x=i*C,X=x*s;
   const wx=rowA+.5*Math.sin(X*2.3-t*.17+Y*.9),wy=colA[i]+.5*Math.cos(Y*2.9+X*.6+t*.13);
   let v=y+A*(Math.sin((X+wx*1.1)*2.4+Math.cos((Y+wy)*1.9)*1.8)*.62+Math.sin((Y+wy*1.2)*3.4+X*1.3)*.3+Math.sin(X*5.1+Y*4.3+t*.3)*.12);
   if(mi>.01){const dx=x-mx,dy=y-my,e=Math.exp(-(dx*dx+dy*dy)/R2)*mi;if(e>.003)v+=-dy*e*.62+e*26*Math.sin(Math.atan2(dy,dx)*3+t*1.6)}
   F[j*cols+i]=v}}
  g.clearRect(0,0,W,H);
  const P=[new Path2D(),new Path2D(),new Path2D()];
  for(let j=0;j<j1-1;j++){const y0=j*C,y1=y0+C;for(let i=i0;i<i1-1;i++){
   const a=F[j*cols+i],b=F[j*cols+i+1],c=F[(j+1)*cols+i+1],e=F[(j+1)*cols+i];
   let k=Math.ceil(Math.min(a,b,c,e)/gap);const k1=Math.floor(Math.max(a,b,c,e)/gap);if(k>k1)continue;
   const x0=i*C,x1=x0+C;
   for(;k<=k1;k++){const L=k*gap,q=[];
    if((a-L)*(b-L)<0)q.push(x0+(L-a)/(b-a)*C,y0);
    if((b-L)*(c-L)<0)q.push(x1,y0+(L-b)/(c-b)*C);
    if((e-L)*(c-L)<0)q.push(x0+(L-e)/(c-e)*C,y1);
    if((a-L)*(e-L)<0)q.push(x0,y0+(L-a)/(e-a)*C);
    if(q.length<4)continue;
    const p=P[((k%3)+3)%3];
    p.moveTo(q[0],q[1]);p.lineTo(q[2],q[3]);if(q.length===8){p.moveTo(q[4],q[5]);p.lineTo(q[6],q[7])}
   }}}
  const gr=g.createLinearGradient(0,0,W,H*.7),c1=clamp(sh,.02,.98);
  gr.addColorStop(0,'#2b3548');gr.addColorStop(clamp(c1-.24,.01,c1),'#5d6d8a');gr.addColorStop(c1,'#eef3fc');gr.addColorStop(clamp(c1+.24,c1,.99),'#5d6d8a');gr.addColorStop(1,'#263043');
  g.lineCap='butt';g.strokeStyle=gr;
  g.globalAlpha=band?.7:.95;g.lineWidth=1.2;g.stroke(P[0]);
  g.globalAlpha=band?.35:.5;g.lineWidth=.85;g.stroke(P[1]);
  g.globalAlpha=band?.18:.26;g.stroke(P[2]);
  g.globalAlpha=1;
 }
 // about 30 frames a second, and no redraw at all once the lines lie straight and still
 let last=0,still=false;
 function tick(now){
  raf=0;if(!on)return;
  const dt=now-last;
  const busy=band||mi>.02||ti>0||Math.abs(tA-amp)>.01;
  if(dt<(busy?31:48)){raf=requestAnimationFrame(tick);return}
  last=now;const f=Math.min(4,dt/16.7),k=(r)=>1-Math.pow(1-r,f);
  const t=(now-T0)/1000;
  amp+=(tA-amp)*k(.04);mx+=(tx-mx)*k(.12);my+=(ty-my)*k(.12);mi+=(ti-mi)*k(.06);
  if(!FINE&&!band)tsh=.45+.28*Math.sin(t*.35);sh+=(tsh-sh)*k(.05);
  const flat=band?(Math.abs(tA-amp)<.003&&mi<.004&&Math.abs(tsh-sh)<.003):(amp<.004&&tA<.004&&mi<.004);
  if(!(flat&&still)){frame(t*.55);still=flat}
  raf=requestAnimationFrame(tick);
 }
 const go=()=>{if(!raf&&on&&!RM)raf=requestAnimationFrame(tick)};
 const wake=()=>{still=false;go()};
 function target(){
  if(RM||!ok)return;const vh=innerHeight;
  if(band){const r=cv.getBoundingClientRect(),n=.12+.88*clamp((r.top+r.height/2-vh/2)/(vh*.5));if(Math.abs(n-tA)>.001){tA=n;still=false}}
  else{const n=(1-clamp(scrollY/(vh*.9)))**1.4;if(n!==tA){tA=n;still=false}}
 }
 rs();frame((performance.now()-T0)/1000*.55);
 if(RM)frame(4);else if(!band)setTimeout(()=>{ok=true;target()},Math.max(0,start-250));else target();
 go();
 const ro=new ResizeObserver(()=>{rs();frame(RM?4:(performance.now()-T0)/1000*.55)});ro.observe(cv);addEventListener('resize',wake);
 const io=new IntersectionObserver(([e])=>{on=e.isIntersecting;go()});io.observe(cv);
 d.addEventListener('visibilitychange',go);
 if(!RM){
  host.addEventListener('pointermove',e=>{still=false;const r=cv.getBoundingClientRect();tx=e.clientX-r.left;ty=e.clientY-r.top;if(mi<.02){mx=tx;my=ty}ti=1;if(FINE)tsh=clamp((e.clientX-r.left)/r.width*1.1-.05)});
  host.addEventListener('pointerleave',()=>{ti=0});
 }
 return target;
}
const fields=$$('canvas.steel').map(field);

/* magnetic buttons, ripples, spotlight */
if(FINE&&!RM)$$('.mag').forEach(b=>{
 b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.setProperty('--x',((e.clientX-r.left)/r.width-.5)*Math.min(r.width,220)*.2+'px');b.style.setProperty('--y',((e.clientY-r.top)/r.height-.5)*r.height*.4+'px')});
 b.addEventListener('pointerleave',()=>{b.style.setProperty('--x','0px');b.style.setProperty('--y','0px')});
});
d.addEventListener('pointerdown',e=>{
 const b=e.target.closest&&e.target.closest('.btn');if(!b||RM)return;
 const r=b.getBoundingClientRect(),s=d.createElement('i');s.className='rip';s.style.left=e.clientX-r.left+'px';s.style.top=e.clientY-r.top+'px';b.append(s);s.addEventListener('animationend',()=>s.remove());
});
if(FINE)d.addEventListener('pointermove',e=>{const c=e.target.closest&&e.target.closest('.spot');if(!c)return;const r=c.getBoundingClientRect();c.style.setProperty('--mx',e.clientX-r.left+'px');c.style.setProperty('--my',e.clientY-r.top+'px')},{passive:true});

/* odometers */
$$('.num').forEach(el=>{
 const v=el.dataset.v;el.textContent='';
 const sr=d.createElement('span');sr.className='sr';sr.textContent=v;el.append(sr);
 [...v].forEach((ch,i)=>{
  if(/\d/.test(ch)){const o=d.createElement('span');o.className='od';o.setAttribute('aria-hidden','true');const s=d.createElement('span');s.innerHTML=[...'01234567890123456789'].map(n=>'<i>'+n+'</i>').join('');s.style.setProperty('--n',10+ +ch);s.style.transitionDelay=i*90+'ms';o.append(s);el.append(o)}
  else{const c=d.createElement('span');c.setAttribute('aria-hidden','true');c.textContent=ch;el.append(c)}
 });
});

/* the numbers: a globe of users and a histogram of data are built here; all four sculptures grow with the count */
const sts=$('.stats');
if(sts){
 const put=(el,vb,par,...ls)=>{if(el)el.innerHTML=ls.map(x=>`<svg viewBox="${vb}" preserveAspectRatio="${par}" focusable="false">${x}</svg>`).join('')};
 let s=11;const rnd=()=>(s=s*16807%2147483647)/2147483647;
 let g='',ga='',h='';
 for(let la=-78;la<=78;la+=12){const L=la*Math.PI/180,n=Math.max(2,Math.round(26*Math.cos(L)));
  for(let j=0;j<n;j++){const o=-Math.PI/2+(j+.5)*Math.PI/n,z=Math.cos(L)*Math.cos(o),q=rnd();
   const c=`<circle cx="${(80+66*Math.cos(L)*Math.sin(o)).toFixed(1)}" cy="${(80-66*Math.sin(L)).toFixed(1)}" r="${(.55+1.1*z).toFixed(2)}"${q<.07?' class="l a"':q<.62?' class="l"':''} style="--z:${z.toFixed(2)};--d:${Math.round(150+rnd()*2300)}"/>`;if(q<.07)ga+=c;else g+=c}}
 const orb='M4 80a76 22 0 1 0 152 0a76 22 0 1 0 -152 0';
 put($('.sv-u',sts),'0 0 160 160','xMidYMid meet',`<g transform="rotate(-18 80 80)"><path class="orb" d="${orb}"/></g>${g}`,`${ga}`);
 $('.sv-u',sts)?.insertAdjacentHTML('beforeend','<i class="sat-w"><i class="sat-x"><i class="sat-y"></i></i></i>');
 for(let k=0;k<46;k++){const v=.52+.26*Math.sin(k*.42)+.15*Math.sin(k*1.27+1)+.07*Math.sin(k*3.3),hh=Math.max(8,v*112);
  h+=`<rect x="${(2+k*5.2).toFixed(1)}" y="${(130-hh).toFixed(1)}" width="2.4" height="${hh.toFixed(1)}" rx="1.2" style="--k:${k}"/>`}
 put($('.sv-d',sts),'0 0 244 140','none',`<path class="bl" d="M0 132.5H244"/>${h}`);
 const svgs=$$('svg',sts),live=on=>{sts.classList.toggle('live',on);svgs.forEach(x=>{try{on?x.unpauseAnimations():x.pauseAnimations()}catch(e){}})};
 live(false);
 if(!RM)new IntersectionObserver(es=>live(es[0].isIntersecting)).observe(sts);
 const io=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io.disconnect();sts.classList.add('in');$$('.num',sts).forEach(n=>n.classList.add('in'));setTimeout(()=>sts.classList.add('on'),RM?0:2800)},{rootMargin:'0px 0px -8% 0px',threshold:.12});
 io.observe(sts);
}

/* reveals */
const ioR=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');ioR.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.12});
$$('.split,.rv,.num').forEach(e=>ioR.observe(e));
const qEl=$('.q');
if(qEl){
 const qs=qEl.closest('.quote'),orig=qEl.textContent;let done=false;
 const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
 // find where the browser breaks the lines, by measuring each word in place (no styling, so the letters stay joined)
 const lines=()=>{
  const tn=qEl.firstChild;if(!tn||tn.nodeType!==3)return[orig];
  const txt=tn.textContent,r=d.createRange(),out=[],re=/\S+/g;let s=0,top=null,m;
  while((m=re.exec(txt))){r.setStart(tn,m.index);r.setEnd(tn,m.index+m[0].length);const c=r.getClientRects()[0];if(!c)continue;const t=Math.round(c.top);
   if(top===null)top=t;else if(Math.abs(t-top)>6){out.push(txt.slice(s,m.index).trim());s=m.index;top=t}}
  out.push(txt.slice(s).trim());return out.filter(Boolean);
 };
 const build=()=>{
  if(done||RM||qs.classList.contains('in'))return;
  qEl.textContent=orig;qEl.innerHTML=lines().map((l,i)=>`<span class="ql" style="--i:${i}"><span>${esc(l)}</span></span>`).join('');
 };
 build();d.fonts&&d.fonts.ready.then(build);
 let rt=0;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(build,150)});
 const ioQ=new IntersectionObserver(es=>es.forEach(e=>{
  if(!e.isIntersecting)return;ioQ.disconnect();qs.classList.add('in');
  const n=qEl.querySelectorAll('.ql').length||1;
  setTimeout(()=>{done=true;qEl.textContent=orig},(.1+(n-1)*.16+1.4)*1000);
 }),{threshold:.45});
 ioQ.observe(qs);
}

/* capabilities: the bento stands up in a wave and draws itself; drawings live only while on screen; cards lean toward the pointer */
const bento=$('.bento');
if(bento){
 const bxs=$$('.bx',bento),svgs=$$('svg',bento);
 const open=(b,t)=>{b.classList.add('in');setTimeout(()=>b.classList.add('on'),t)};
 if(RM)bxs.forEach(b=>open(b,0));
 else if(matchMedia('(max-width:640px)').matches){
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;e.target.style.setProperty('--i',0);open(e.target,1900);io.unobserve(e.target)}),{threshold:.22});
  bxs.forEach(b=>io.observe(b));
 }else{
  const io=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io.disconnect();bxs.forEach((b,i)=>open(b,1900+i*110))},{threshold:.18});
  io.observe(bento);
 }
 const live=on=>{bento.classList.toggle('live',on);svgs.forEach(s=>{try{on?s.unpauseAnimations():s.pauseAnimations()}catch(e){}})};
 live(false);
 if(!RM)new IntersectionObserver(es=>live(es[0].isIntersecting),{rootMargin:'60px 0px'}).observe(bento);
 if(FINE&&!RM)bxs.forEach(b=>{
  let raf=0,ev=null;
  b.addEventListener('pointermove',e=>{ev=e;if(raf)return;raf=requestAnimationFrame(()=>{raf=0;
   const r=b.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5,k=Math.min(1,420/r.width);
   b.style.setProperty('--ry',(x*10*k).toFixed(2)+'deg');b.style.setProperty('--rx',(-y*8).toFixed(2)+'deg');
   b.style.setProperty('--px',(x*2).toFixed(3));b.style.setProperty('--py',(y*2).toFixed(3))})},{passive:true});
  b.addEventListener('pointerleave',()=>['--rx','--ry','--px','--py'].forEach(p=>b.style.removeProperty(p)));
 });
}

/* selected work: upright cards standing in a row, turned on their vertical axis; the one you point at turns to face you */
let wkCol='';
const wk=$('.wk');
if(wk){
 const cards=$$('.wk-c',wk),n=cards.length,segs=$$('.wkw .wk-seg i'),MQ=matchMedia('(max-width:900px)');
 let act=-1,cur=0;
 // one card height for all, tall enough for the longest text in this language
 const sz={w:0,cw:0};
 const size=()=>{
  const W=wk.clientWidth;if(W===sz.w&&sz.cw)return;sz.w=W;
  const cw=Math.round(Math.min(410,Math.max(290,W*.34)));let ch=Math.round(cw*1.48);
  wk.style.setProperty('--cw',cw+'px');wk.style.setProperty('--ch',ch+'px');
  const over=Math.max(0,...cards.map(c=>{const b=$('.wk-body',c);return b.scrollHeight-b.clientHeight}));
  if(over>0){ch+=Math.ceil(over/.64)+8;wk.style.setProperty('--ch',ch+'px')}
  wk.style.setProperty('--wh',(ch+Math.round(cw*.2))+'px');sz.cw=cw;
 };
 const lay=()=>{
  if(MQ.matches){cards.forEach(c=>{c.style.transform='';c.style.zIndex='';c.style.removeProperty('--dim')});return}
  size();const W=wk.clientWidth,cw=sz.cw;
  // fixed size and fixed place: the card you point at only turns to face you and comes to the top
  const dir=RTL?-1:1,open=act>-1,step=(W-cw)/(n-1);
  cards.forEach((c,i)=>{
   const a=i===act,x=i*step,ry=a?0:-dir*36,z=-i*40,ty=a?-Math.round(cw*.09):0;
   c.style.transform=`translateX(${(dir*x).toFixed(1)}px) translateY(${ty}px) translateZ(${z}px) rotateY(${ry}deg)`;
   c.style.zIndex=a?50:n-i;
   c.style.setProperty('--dim',a?0:(open?.42:Math.min(.36,i*.07)).toFixed(2));
   c.classList.toggle('on',a);c.setAttribute('aria-expanded',a);
  });
 };
 const show=i=>{act=i;wkCol=i>-1?cards[i].dataset.c:'';lay();amb()};
 // phones: a swipe strip, the card in the middle is the current one
 const go=(i,scroll)=>{
  cur=(i+n)%n;wkCol=cards[cur].dataset.c;
  segs.forEach((s,x)=>s.classList.toggle('on',x===cur));
  if(scroll){const c=cards[cur];wk.scrollTo({left:c.offsetLeft-(wk.clientWidth-c.offsetWidth)/2,behavior:RM?'auto':'smooth'})}
  amb();
 };
 let ht=0;
 if(FINE){
  wk.addEventListener('pointermove',e=>{if(MQ.matches||!(e.movementX||e.movementY))return;const c=e.target.closest&&e.target.closest('.wk-c');if(!c)return;const x=cards.indexOf(c);clearTimeout(ht);if(x!==act)show(x)});
  wk.addEventListener('pointerleave',()=>{clearTimeout(ht);if(!MQ.matches)ht=setTimeout(()=>show(-1),180)});
 }
 cards.forEach((c,x)=>{
  c.addEventListener('click',e=>{if(!MQ.matches&&x!==act){e.preventDefault();e.stopPropagation();show(x)}});
  c.addEventListener('focusin',()=>{if(!MQ.matches&&x!==act)show(x)});
 });
 wk.addEventListener('focusout',e=>{if(!MQ.matches&&!wk.contains(e.relatedTarget))show(-1)});
 wk.addEventListener('keydown',e=>{const f=RTL?-1:1,m={ArrowRight:f,ArrowLeft:-f}[e.key];if(m===undefined)return;e.preventDefault();
  if(MQ.matches){go(cur+m,true);return}const t=((act<0?0:act+m)+n)%n;cards[t].focus({preventScroll:true});show(t)});
 let st=0;wk.addEventListener('scroll',()=>{if(!MQ.matches)return;clearTimeout(st);st=setTimeout(()=>{const r=wk.getBoundingClientRect(),mid=r.left+r.width/2;let best=cur,bd=1e9;cards.forEach((c,x)=>{const bb=c.getBoundingClientRect(),dd=Math.abs(bb.left+bb.width/2-mid);if(dd<bd){bd=dd;best=x}});if(best!==cur)go(best)},80)},{passive:true});
 const pv=$('.wkw .wk-prev'),nx=$('.wkw .wk-next');
 pv&&pv.addEventListener('click',()=>go(cur-1,true));nx&&nx.addEventListener('click',()=>go(cur+1,true));
 addEventListener('resize',lay);d.fonts&&d.fonts.ready.then(()=>{sz.w=0;lay()});MQ.addEventListener&&MQ.addEventListener('change',()=>{act=-1;lay();go(0)});
 lay();go(0);if(!MQ.matches)wkCol='';
 // arriving: the cards rise one after another, the last first, and line up in the row
 if(!RM){
  wk.classList.add('pre');
  const ioW=new IntersectionObserver(es=>es.forEach(e=>{
   if(!e.isIntersecting)return;ioW.disconnect();wk.classList.remove('pre');
   cards.forEach((c,x)=>c.animate([{transform:(c.style.transform||'')+` translateY(${180+(n-1-x)*16}px)`,opacity:0,offset:0}],{duration:1150,delay:(n-1-x)*130,easing:EZ,fill:'backwards'}));
  }),{threshold:.25});
  ioW.observe(wk);
 }
}
function amb(){
 const work=$('#work');if(!work)return;const vh=innerHeight,w=work.getBoundingClientRect();
 const c=(w.top<vh*.6&&w.bottom>vh*.4&&wkCol)?wkCol:'#4d6fae';
 if(c!==R.style.getPropertyValue('--amb'))R.style.setProperty('--amb',c);
}

/* honours: emblems engraved in fine lines. A guilloche seal, a dial whose arc fills to 97 as the number counts, a laurel that grows leaf by leaf */
const hl=$('.hl');
if(hl){
 const f1=v=>v.toFixed(1),S=h=>`<svg viewBox="0 0 200 200" focusable="false">${h}</svg>`,TAU=Math.PI*2;
 const wave=(R0,a,n,ph,N=300)=>{let d='';for(let j=0;j<=N;j++){const t=j/N*TAU,r=R0+a*Math.sin(n*t+ph);d+=(j?'L':'M')+f1(100+r*Math.cos(t))+' '+f1(100+r*Math.sin(t))}return d+'Z'};
 const circ=r=>`M${100-r} 100a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0`;
 const EM={
  seal:()=>{let h='';for(let k=0;k<7;k++)h+=`<path class="gw" d="${wave(78,9,18,k*TAU/7)}"/>`;
   for(let k=0;k<5;k++)h+=`<path class="gw" d="${wave(46,11,10,k*TAU/5)}"/>`;
   h+=`<path class="gc" d="${circ(90)}"/><path class="gc" d="${circ(66)}"/><path class="gc" d="${circ(30)}"/>`;
   let st='';for(let j=0;j<=240;j++){const t=j/240*TAU,r=17+7*Math.cos(8*t);st+=(j?'L':'M')+f1(100+r*Math.cos(t))+' '+f1(100+r*Math.sin(t))}
   return S(h+`<path class="gs" d="${st}Z"/>`)},
  dial:()=>{let tk='',tl='';for(let i=0;i<100;i++){const a=i/100*TAU-Math.PI/2,L=i%10?5:11,c=Math.cos(a),s=Math.sin(a),seg=`M${f1(100+88*c)} ${f1(100+88*s)}L${f1(100+(88-L)*c)} ${f1(100+(88-L)*s)}`;if(i%10)tk+=seg;else tl+=seg}
   const e=.97*TAU-Math.PI/2;
   return S(`<path class="tk" d="${tk}"/><path class="tk l" d="${tl}"/><path class="gc" d="${circ(62)}"/>`+
    `<path class="arc" pathLength="100" d="M100 28a72 72 0 1 1 -0.01 0"/><circle class="tip" r="4" cx="${f1(100+72*Math.cos(e))}" cy="${f1(100+72*Math.sin(e))}"/>`)},
  laurel:()=>{let h='',k=0;const side=dir=>{let stem='';for(let j=0;j<=40;j++){const a=(90+dir*(16+j/40*140))*Math.PI/180;stem+=(j?'L':'M')+f1(100+70*Math.cos(a))+' '+f1(100+70*Math.sin(a))}
    h+=`<path class="stem" d="${stem}"/>`;
    for(let i=0;i<10;i++){const g=(90+dir*(22+i*13.5))*Math.PI/180,x=100+70*Math.cos(g),y=100+70*Math.sin(g),tang=Math.atan2(-dir*Math.sin(g),-dir*Math.cos(g))*180/Math.PI;
     for(const o of[-34,34])h+=`<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(tang+o)})"><path class="lf" style="--k:${i}" d="M0 0Q6.5-9 0-21Q-6.5-9 0 0Z"/></g>`}};
   side(1);side(-1);
   return S(h+`<path class="gs" d="M100 18l3.5 7.6 8.3 1-6.1 5.7 1.6 8.2-7.3-4.1-7.3 4.1 1.6-8.2-6.1-5.7 8.3-1z"/><path class="stem" d="M88 176q12-10 24 0M94 170l-8 14M106 170l8 14"/>`)}
 };
 $$('.hn-em',hl).forEach(e=>{const f=EM[e.dataset.em];if(f)e.innerHTML=f()});
 const cu=$('.cu',hl);if(cu&&!RM)cu.textContent='0';
 const open=()=>{hl.classList.add('in');
  if(cu&&!RM){const to=+cu.dataset.to,t0=performance.now()+300;const f=n=>{const t=Math.max(0,Math.min(1,(n-t0)/1800));cu.textContent=Math.round(to*(1-Math.pow(1-t,3)));if(t<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
  setTimeout(()=>hl.classList.add('on'),RM?0:2500)};
 if(RM)open();else{const io=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io.disconnect();open()},{threshold:.25});io.observe(hl)}
 new IntersectionObserver(es=>hl.classList.toggle('live',es[0].isIntersecting&&!RM)).observe(hl);
}

/* degrees: the line of study draws and lights each degree in turn; publications: rows settle in as their lines draw */
[['.acad',2000],['.pubs',1200]].forEach(([s,t])=>{const e=$(s);if(!e)return;
 if(RM){e.classList.add('in','on');return}
 new IntersectionObserver(es=>e.classList.toggle('live',es[0].isIntersecting)).observe(e);
 const io=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io.disconnect();e.classList.add('in');setTimeout(()=>e.classList.add('on'),t)},{threshold:.2});io.observe(e)});

/* career: a line climbs the stairs to the present; each station rises as the line reaches it, a flag at the top */
const climb=$('.climb');
if(climb){
 const sv=$('.cl-svg',climb),st=$$('.stn',climb),f1=v=>Math.round(v*10)/10;
 const rp=(pts,r)=>{let d=`M${f1(pts[0][0])} ${f1(pts[0][1])}`;
  for(let i=1;i<pts.length-1;i++){const[x0,y0]=pts[i-1],[x1,y1]=pts[i],[x2,y2]=pts[i+1],a=Math.hypot(x1-x0,y1-y0),b=Math.hypot(x2-x1,y2-y1);
   if(Math.abs((x1-x0)*(y2-y1)-(y1-y0)*(x2-x1))<1e-6||a<1||b<1){d+=`L${f1(x1)} ${f1(y1)}`;continue}
   const k=Math.min(r,a/2,b/2);d+=`L${f1(x1-(x1-x0)/a*k)} ${f1(y1-(y1-y0)/a*k)}Q${f1(x1)} ${f1(y1)} ${f1(x1+(x2-x1)/b*k)} ${f1(y1+(y2-y1)/b*k)}`}
  const e=pts[pts.length-1];return d+`L${f1(e[0])} ${f1(e[1])}`};
 const draw=()=>{
  const c={width:climb.clientWidth},rtl=R.dir==='rtl',dir=rtl?-1:1,vert=innerWidth<=900;
  // layout positions, not on-screen ones: the stations are still lowered for their entrance when this runs
  const rs=st.map(s=>({l:s.offsetLeft,r:s.offsetLeft+s.offsetWidth,t:s.offsetTop}));
  const P=[],at=[];
  if(vert){const x=rtl?c.width-16:16;rs.forEach((r,i)=>{at.push(P.length);P.push([x,r.t+10])})}
  else{
   rs.forEach((r,i)=>{const y=r.t-24,xs=rtl?r.r:r.l,xe=rtl?r.l:r.r;
    if(i){P.push([P[P.length-1][0],y])}
    at.push(P.length);P.push([xs,y]);
    if(i<rs.length-1){const n=rs[i+1];P.push([(xe+(rtl?n.r:n.l))/2,y])}else P.push([xe,y])});
  }
  const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));
  const T=L[L.length-1]||1,d=rp(P,14),last=vert?P[P.length-1]:P[P.length-1],top=P[at[at.length-1]];
  const fl=`M${f1(last[0])} ${f1(last[1])}V${f1(last[1]-34)}l${18*dir} 6l${-18*dir} 6`;
  sv.innerHTML=`<path class="gh" d="${d}"/><path class="ln" pathLength="1" d="${d}"/><path class="fl" pathLength="1" d="${fl}"/>`+
   `<circle class="ring" r="6" cx="${f1(top[0])}" cy="${f1(top[1])}"/>`+
   at.map(k=>`<circle class="cd" r="6" cx="${f1(P[k][0])}" cy="${f1(P[k][1])}"/>`).join('');
  fr=at.map(k=>L[k]/T);y0=P[0][1];y1=P[P.length-1][1];upd();
 };
 // the line is drawn by the scroll: it starts as the climb comes up the screen and reaches the summit as you arrive there
 let fr=[],raf=0,y0=0,y1=1;
 const upd=()=>{raf=0;const r=climb.getBoundingClientRect(),vh=innerHeight,
  // phones: the path runs down, so its head stays near the middle of the screen; desktop: it is done while the whole staircase is in view
  p=RM?1:innerWidth<=900?clamp((vh*.62-r.top-y0)/Math.max(1,y1-y0)):clamp((vh*.88-r.top)/(vh*.66));
  const ln=$('.ln',sv);if(ln)ln.style.strokeDashoffset=(1-p).toFixed(4);
  $$('.cd',sv).forEach((c,i)=>c.classList.toggle('on',p>=fr[i]-.002&&p>0));
  st.forEach((s,i)=>{if(p>Math.max(.015,fr[i]-.02))s.classList.add('on')});
  climb.classList.toggle('top',p>.995)};
 addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(upd)},{passive:true});
 draw();d.fonts&&d.fonts.ready.then(draw);let ct=0;addEventListener('resize',()=>{clearTimeout(ct);ct=setTimeout(draw,150)});
 new IntersectionObserver(es=>climb.classList.toggle('live',es[0].isIntersecting&&!RM)).observe(climb);
}

/* principles: each drawing tells its story once it is seen (the wrong way fades, the right one draws in); pointing at it tells it again */
const vw=$('.vows'),vows=$$('.vow');
if(vw){
 if(RM){vw.classList.add('in');vows.forEach(v=>v.classList.add('done'))}
 else{
  const io=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io.disconnect();vw.classList.add('in');vows.forEach((v,i)=>setTimeout(()=>v.classList.add('done'),1000+i*380))},{threshold:.3});io.observe(vw);
  if(FINE)vows.forEach(v=>{let t=0;v.addEventListener('pointerenter',()=>{if(!v.classList.contains('done'))return;clearTimeout(t);v.classList.remove('done');t=setTimeout(()=>v.classList.add('done'),700)})});
 }
 new IntersectionObserver(es=>vw.classList.toggle('live',es[0].isIntersecting&&!RM)).observe(vw);
}

/* rhythm: the black box clears to glass as you scroll to it; a beat then keeps going round the three phases */
const gb=$('.gbox');
if(gb){
 const sv=$('.gb-loop',gb),veil=$('.gb-veil',gb),ns=$$('.gb-n',gb),f=v=>v.toFixed(1);let raf=0,clear=false,gt=0;
 const draw=()=>{const g=gb.getBoundingClientRect(),c=ns.map(n=>{const r=n.getBoundingClientRect();return[r.left+r.width/2-g.left,r.top+r.height/2-g.top]}),q=22,L=c.length-1;let pd;
  if(Math.abs(c[0][1]-c[L][1])<4){ // in a row: along the top through the beats, back along the bottom
   const y=c[0][1],yb=gb.clientHeight-30,s=Math.sign(c[L][0]-c[0][0])||1,xo=s>0?gb.clientWidth-26:26,xi=c[0][0]-s*34;
   pd=`M${f(c[0][0])} ${f(y)}H${f(xo-s*q)}Q${f(xo)} ${f(y)} ${f(xo)} ${f(y+q)}V${f(yb-q)}Q${f(xo)} ${f(yb)} ${f(xo-s*q)} ${f(yb)}H${f(xi+s*q)}Q${f(xi)} ${f(yb)} ${f(xi)} ${f(yb-q)}V${f(y+q)}Q${f(xi)} ${f(y)} ${f(xi+s*q)} ${f(y)}Z`;
  }else{ // stacked: down through the beats, back up along the far side
   const x=c[0][0],xf=R.dir==='rtl'?26:gb.clientWidth-26,s=Math.sign(xf-x)||1,yt=c[0][1]-26,yb=c[L][1]+44;
   pd=`M${f(x)} ${f(c[0][1])}V${f(yb-q)}Q${f(x)} ${f(yb)} ${f(x+s*q)} ${f(yb)}H${f(xf-s*q)}Q${f(xf)} ${f(yb)} ${f(xf)} ${f(yb-q)}V${f(yt+q)}Q${f(xf)} ${f(yt)} ${f(xf-s*q)} ${f(yt)}H${f(x+s*q)}Q${f(x)} ${f(yt)} ${f(x)} ${f(yt+q)}Z`;
  }
  sv.innerHTML=`<path class="tr" d="${pd}"/><path class="bt" pathLength="1" d="${pd}"/>`};
 const upd=()=>{raf=0;if(clear)return;const r=gb.getBoundingClientRect(),vh=innerHeight,p=RM?1:clamp((vh*.92-r.top)/(vh*.5));veil.style.setProperty('--v',p.toFixed(3));if(p>=1){clear=true;gb.classList.add('clear')}};
 draw();upd();d.fonts&&d.fonts.ready.then(draw);addEventListener('resize',()=>{clearTimeout(gt);gt=setTimeout(draw,150)});
 addEventListener('scroll',()=>{if(!raf&&!clear)raf=requestAnimationFrame(upd)},{passive:true});
 new IntersectionObserver(es=>gb.classList.toggle('live',es[0].isIntersecting&&!RM)).observe(gb);
}

/* crystallisation: a vague cloud of points becomes a dependable structure, one stage for each of the five steps.
   The home page shows the five stages side by side; the method page keeps one stage beside the steps and lets it grow as you read */
const CR=(()=>{const P=[],C=[],E=[];let s=17;const r=()=>(s=s*16807%2147483647)/2147483647;
 for(let x=-1;x<=1;x++)for(let y=-1;y<=1;y++)for(let z=-1;z<=1;z++){P.push([x,y,z]);const th=r()*6.2832,ph=Math.acos(2*r()-1),q=.5+r()*.95;C.push([q*Math.sin(ph)*Math.cos(th),q*Math.cos(ph)*.85,q*Math.sin(ph)*Math.sin(th)])}
 P.forEach((a,i)=>P.forEach((b,j)=>{if(j>i&&Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])+Math.abs(a[2]-b[2])===1)E.push([i,j,r()])}));
 E.sort((a,b)=>a[2]-b[2]);
 const G=[];for(const a of[-1.3,1.3])for(const b of[-1.3,1.3])G.push([[-1.3,a,b],[1.3,a,b]],[[a,-1.3,b],[a,1.3,b]],[[a,b,-1.3],[a,b,1.3]]);
 // per stage: cloud→lattice, scope ring, blueprint cube, share of links, nodes under test, glow, growth
 const S=[[0,1,0,0,0,0,0],[1,0,1,0,0,0,0],[1,0,.45,.45,1,0,0],[1,0,0,1,0,0,0],[1,0,0,1,0,1,1]];
 const pr=(p,a,b,sc,cx,cy)=>{const ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b),x=p[0]*ca-p[2]*sa,z1=p[0]*sa+p[2]*ca,y=p[1]*cb-z1*sb,z=p[1]*sb+z1*cb,k=3.4/(3.4+z);return[cx+x*sc*k,cy+y*sc*k,z,k]};
 const pos=(i,m)=>{const a=C[i],b=P[i];return[a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m,a[2]+(b[2]-a[2])*m]};
 return{P,E,G,S,pr,pos,T:[2,12,24],GF:22,GT:[1.95,-.35,.4]};
})();
const cgSvg=(st,a=.62,b=-.42)=>{const[m,ring,guide,share,test,glow,grow]=CR.S[st],sc=30,P=v=>CR.pr(v,a,b,sc,60,60),f=v=>v.toFixed(1);let h='';
 if(ring)h+='<circle class="g" cx="60" cy="60" r="54"/>';
 if(guide)CR.G.forEach(([u,v])=>{const p=P(u),q=P(v);h+=`<path class="g" d="M${f(p[0])} ${f(p[1])}L${f(q[0])} ${f(q[1])}"/>`});
 const pts=CR.P.map((_,i)=>P(CR.pos(i,m)));
 CR.E.slice(0,Math.round(CR.E.length*share)).forEach(([i,j])=>{h+=`<path class="e" d="M${f(pts[i][0])} ${f(pts[i][1])}L${f(pts[j][0])} ${f(pts[j][1])}"/>`});
 if(grow){const p=pts[CR.GF],q=P(CR.GT);h+=`<path class="e" d="M${f(p[0])} ${f(p[1])}L${f(q[0])} ${f(q[1])}"/><circle class="w" cx="${f(q[0])}" cy="${f(q[1])}" r="2.6"/>`}
 pts.map((p,i)=>[p,i]).sort((u,v)=>v[0][2]-u[0][2]).forEach(([p,i])=>{const dp=clamp((p[3]-.72)*2.2);
  h+=`<circle class="${glow?'w':'n'}" cx="${f(p[0])}" cy="${f(p[1])}" r="${f(1.3+1.7*dp)}" opacity="${(.35+.6*dp).toFixed(2)}"/>`;
  if(test&&CR.T.includes(i))h+=`<circle class="t" cx="${f(p[0])}" cy="${f(p[1])}" r="6"/>`});
 return`<svg viewBox="0 0 120 120" focusable="false">${h}</svg>`};
$$('.cg').forEach(g=>g.innerHTML=cgSvg(+g.dataset.s));
// pointing at a step turns its figure slowly in depth; leaving brings it back to rest the short way, just as slowly
if(FINE&&!RM)$$('.cry .hv>li').forEach(li=>{const g=$('.cg',li);if(!g)return;const st=+g.dataset.s,A0=.62,TAU=Math.PI*2;let a=A0,raf=0,hov=false,last=0;
 const tick=now=>{const dt=Math.min(.05,(now-(last||now))/1000);last=now;let go=true;
  if(hov)a+=dt*1.25;else{const tg=A0+Math.round((a-A0)/TAU)*TAU,df=tg-a,sp=Math.min(1.25,Math.abs(df)*2.2+.12)*dt;if(Math.abs(df)<=sp){a=A0;go=false}else a+=Math.sign(df)*sp}
  g.innerHTML=cgSvg(st,a,-.42+Math.sin(a-A0)*.09);raf=go?requestAnimationFrame(tick):0};
 li.addEventListener('pointerenter',()=>{hov=true;if(!raf){last=0;raf=requestAnimationFrame(tick)}});
 li.addEventListener('pointerleave',()=>{hov=false});
});
const cry=$('.cry');
if(cry){if(RM)cry.classList.add('in');else{const io=new IntersectionObserver(es=>{if(!es[0].isIntersecting)return;io.disconnect();cry.classList.add('in')},{threshold:.3});io.observe(cry)}}
const xs=$('.xstage');
if(xs){
 const cv=$('canvas',xs),ctx=cv.getContext('2d'),nEl=$('.xs-n',xs),tEl=$('.xs-t',xs),steps=$$('.step'),labels=steps.map(s=>($('.en',s)||{}).textContent||'');
 let W=0,H=0,D=1,on=false,raf=0,last=0,target=0,idx=-1,ang=.6,pulses=[];const cur=CR.S[0].slice();
 const size=()=>{const r=cv.getBoundingClientRect();D=Math.min(1.5,devicePixelRatio||1);W=r.width;H=r.height;cv.width=Math.round(W*D);cv.height=Math.round(H*D)};
 const frame=now=>{raf=0;if(!W)return;const dt=Math.min(.05,(now-(last||now))/1000);last=now;
  const tg=CR.S[target];for(let i=0;i<cur.length;i++)cur[i]=RM?tg[i]:cur[i]+(tg[i]-cur[i])*Math.min(1,dt*3);
  if(!RM)ang+=dt*.22;
  const b=-.42+(RM?0:Math.sin(now/4200)*.07),sc=Math.min(W,H)*.26,cx=W/2,cy=H/2,[m,ring,guide,share,test,glow,grow]=cur,P=v=>CR.pr(v,ang,b,sc,cx,cy);
  ctx.setTransform(D,0,0,D,0,0);ctx.clearRect(0,0,W,H);ctx.lineWidth=1;
  if(ring>.01){ctx.setLineDash([3,6]);ctx.strokeStyle=`rgba(233,238,247,${.24*ring})`;ctx.beginPath();ctx.arc(cx,cy,sc*1.8,0,6.2832);ctx.stroke()}
  if(guide>.01){ctx.setLineDash([3,5]);ctx.strokeStyle=`rgba(147,177,248,${.38*guide})`;ctx.beginPath();CR.G.forEach(([u,v])=>{const p=P(u),q=P(v);ctx.moveTo(p[0],p[1]);ctx.lineTo(q[0],q[1])});ctx.stroke()}
  ctx.setLineDash([]);
  const pts=CR.P.map((_,i)=>P(CR.pos(i,m))),nE=CR.E.length*share;ctx.lineWidth=1.15;
  CR.E.forEach(([i,j],k)=>{const al=clamp(nE-k);if(al<=0)return;const p=pts[i],q=pts[j],dp=clamp(((p[3]+q[3])/2-.72)*2.2);
   ctx.strokeStyle=`rgba(147,177,248,${((.22+.5*dp)*al*(.7+.3*glow)).toFixed(3)})`;ctx.beginPath();ctx.moveTo(p[0],p[1]);ctx.lineTo(q[0],q[1]);ctx.stroke()});
  if(grow>.01){const p=pts[CR.GF],q=P(CR.GT),gx=p[0]+(q[0]-p[0])*grow,gy=p[1]+(q[1]-p[1])*grow;ctx.strokeStyle='rgba(147,177,248,.8)';ctx.beginPath();ctx.moveTo(p[0],p[1]);ctx.lineTo(gx,gy);ctx.stroke();ctx.fillStyle='#93b1f8';ctx.beginPath();ctx.arc(gx,gy,3.4*grow,0,6.2832);ctx.fill()}
  if(glow>.5&&!RM){if(pulses.length<8&&Math.random()<dt*5)pulses.push({e:CR.E[(Math.random()*CR.E.length)|0],t:0});
   pulses=pulses.filter(p=>(p.t+=dt*1.1)<1);ctx.fillStyle='#e6eeff';
   pulses.forEach(p=>{const a=pts[p.e[0]],c=pts[p.e[1]];ctx.globalAlpha=Math.sin(p.t*Math.PI);ctx.beginPath();ctx.arc(a[0]+(c[0]-a[0])*p.t,a[1]+(c[1]-a[1])*p.t,2.3,0,6.2832);ctx.fill()});ctx.globalAlpha=1}
  pts.map((p,i)=>[p,i]).sort((u,v)=>v[0][2]-u[0][2]).forEach(([p,i])=>{const dp=clamp((p[3]-.72)*2.2),r=1.7+2.6*dp;
   ctx.fillStyle=glow>.5?`rgba(147,177,248,${(.55+.45*dp).toFixed(3)})`:`rgba(233,238,247,${(.32+.6*dp).toFixed(3)})`;
   if(glow>.05){const f0=ctx.fillStyle;ctx.fillStyle=`rgba(58,111,240,${(.22*glow).toFixed(3)})`;ctx.beginPath();ctx.arc(p[0],p[1],r+5,0,6.2832);ctx.fill();ctx.fillStyle=f0}
   ctx.beginPath();ctx.arc(p[0],p[1],r,0,6.2832);ctx.fill();
   if(test>.01&&CR.T.includes(i)){ctx.strokeStyle=`rgba(147,177,248,${(.9*test).toFixed(3)})`;ctx.beginPath();ctx.arc(p[0],p[1],r+7+(RM?0:2*Math.sin(now/300+i)),0,6.2832);ctx.stroke()}});
  if(on&&!RM)raf=requestAnimationFrame(n=>{raf=setTimeout(()=>{raf=0;if(on)raf=requestAnimationFrame(frame)},16)})};
 const pick=()=>{const vh=innerHeight;let k=0;steps.forEach((s,i)=>{const v=$('.verb',s);if(v&&v.getBoundingClientRect().top<vh*.58)k=i});
  if(k!==idx){idx=k;target=k;nEl.textContent='0'+(k+1);tEl.textContent=labels[k];if(RM||!raf)raf=requestAnimationFrame(frame)}};
 size();pick();
 addEventListener('resize',()=>{size();if(!raf)raf=requestAnimationFrame(frame)});addEventListener('scroll',pick,{passive:true});
 new IntersectionObserver(es=>{on=es[0].isIntersecting;if(on&&!raf){last=0;raf=requestAnimationFrame(frame)}},{rootMargin:'100px 0px'}).observe(xs);
}

/* contact: the card leans toward the pointer and a sheen follows it */
const vcc=$('.vc-card');
if(vcc&&FINE&&!RM){let raf=0,ev=null;
 vcc.addEventListener('pointermove',e=>{ev=e;if(raf)return;raf=requestAnimationFrame(()=>{raf=0;const r=vcc.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width,y=(ev.clientY-r.top)/r.height;
  vcc.style.setProperty('--ry',((x-.5)*8).toFixed(2)+'deg');vcc.style.setProperty('--rx',((.5-y)*7).toFixed(2)+'deg');
  vcc.style.setProperty('--mx',(x*100).toFixed(1)+'%');vcc.style.setProperty('--my',(y*100).toFixed(1)+'%');vcc.style.setProperty('--sh',((x-.5)*120).toFixed(1)+'%')})},{passive:true});
 vcc.addEventListener('pointerleave',()=>['--rx','--ry','--mx','--my','--sh'].forEach(p=>vcc.style.removeProperty(p)));
}


/* vertical thread (approach page) */
const rail=$('.rail');
if(rail){
 const th=$('#thread'),steps=$$('.step');
 th.innerHTML='<path class="td"/><path class="dn"/>'+steps.map(()=>'<circle class="nd" r="6"/>').join('')+'<circle class="gx2" r="10"/><circle class="gx" r="4"/>';
 const pTd=$('.td',th),pDn=$('.dn',th),nds=$$('.nd',th),gx=$('.gx',th),gx2=$('.gx2',th);
 let nodeY=[],thOn=false,thRaf=0;
 const layout=()=>{const rt=rail.getBoundingClientRect().top;nodeY=steps.map(s=>{const v=$('.verb',s).getBoundingClientRect();return v.top+v.height*.55-rt});th.setAttribute('viewBox',`0 0 ${rail.clientWidth} ${rail.clientHeight}`)};
 const draw=now=>{
  thRaf=0;const t=RM?0:now/1000,h=rail.clientHeight,w=rail.clientWidth,cx=w/2,A=w<80?12:36;
  const fr=RM?h+400:innerHeight*.55-rail.getBoundingClientRect().top;
  const pt=y=>{const s=clamp((y-fr)/240+.5),a=A*s*s*(3-2*s);return[cx+a*(Math.sin(y*.031+t*.9)*.55+Math.sin(y*.083-t*1.4)*.3+Math.sin(y*.0127+t*.3)*.45),y+a*.55*Math.cos(y*.11-t*1.2)]};
  let dn='',td='',prev=null;
  for(let y=0;y<=h;y+=5){const p=pt(y),s=p[0].toFixed(1)+','+p[1].toFixed(1);if(y<=fr)dn+=(dn?'L':'M')+s;else td+=(td?'L':'M'+(prev||s)+'L')+s;prev=s}
  pDn.setAttribute('d',dn||'M0,0');pTd.setAttribute('d',td||'M0,0');
  nds.forEach((n,i)=>{const y=nodeY[i]||0,p=pt(y);n.setAttribute('cx',p[0]);n.setAttribute('cy',p[1]);const o=y<fr;n.classList.toggle('on',o);steps[i].classList.toggle('on',o)});
  const f=pt(clamp(fr,0,h)),vis=fr>0&&fr<h;
  [gx,gx2].forEach(c=>{c.setAttribute('cx',f[0]);c.setAttribute('cy',f[1])});gx.style.opacity=vis?1:0;gx2.style.opacity=vis?.4:0;
  if(thOn&&!RM)thRaf=requestAnimationFrame(n2=>{thRaf=0;thRaf=setTimeout(()=>{thRaf=0;if(thOn)thRaf=requestAnimationFrame(draw)},16)});
 };
 layout();draw(0);
 const roT=new ResizeObserver(()=>{layout();draw(performance.now())});roT.observe(rail);
 const ioT=new IntersectionObserver(([e])=>{thOn=e.isIntersecting;if(thOn&&!thRaf&&!RM)thRaf=requestAnimationFrame(draw)},{rootMargin:'100px 0px'});ioT.observe(rail);
}

/* horizontal thread (home) */
const hz=$('.hz');
if(hz){
 const sv=$('svg',hz),items=$$('.hv>li',hz);
 sv.innerHTML='<path/>'+items.map(()=>'<circle class="nd" r="6"/>').join('');
 const path=$('path',sv),nds=$$('.nd',sv);let on=false,rf=0;
 const draw=now=>{
  rf=0;const t=RM?0:now/1000,w=sv.clientWidth,h=sv.clientHeight||44;if(!w)return;
  const r=hz.getBoundingClientRect(),vh=innerHeight,p=RM?1:clamp((vh*.85-r.top)/(vh*.5)),A=Math.min(20,h*.45)*(1-p),cy=h/2;
  sv.setAttribute('viewBox',`0 0 ${w} ${h}`);
  const py=x=>cy+A*(Math.sin(x*.035+t*.9)*.55+Math.sin(x*.09-t*1.3)*.3+Math.sin(x*.013+t*.3)*.45);
  let s='';for(let x=0;x<=w;x+=5){const xx=x+A*.6*Math.cos(x*.1-t*1.2);s+=(s?'L':'M')+xx.toFixed(1)+','+py(x).toFixed(1)}
  path.setAttribute('d',s);hz.classList.toggle('done',p>.98);
  const sr=sv.getBoundingClientRect();
  items.forEach((it,i)=>{const ir=it.getBoundingClientRect(),x=RTL?ir.right-sr.left-6:ir.left-sr.left+6,o=p>(i+.6)/items.length;nds[i].setAttribute('cx',x);nds[i].setAttribute('cy',py(x));nds[i].classList.toggle('on',o);it.classList.toggle('on',o)});
  if(on&&!RM){if(p>.995)return;rf=requestAnimationFrame(()=>{rf=setTimeout(()=>{rf=0;if(on)rf=requestAnimationFrame(draw)},16)})}
 };
 addEventListener('scroll',()=>{if(on&&!rf&&!RM)rf=requestAnimationFrame(draw)},{passive:true});
 draw(0);
 const ioH=new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!rf&&!RM)rf=requestAnimationFrame(draw)});ioH.observe(hz);
}

/* header, progress */
const hd=$('#hd'),prog=$('#prog');let lastY=scrollY,ticking=false;
function upd(){
 ticking=false;const y=scrollY,vh=innerHeight;
 hd.classList.toggle('solid',y>30);
 if(Math.abs(y-lastY)>6){hd.classList.toggle('hide',y>lastY&&y>vh*.8&&!R.classList.contains('menu'));lastY=y}
 prog.style.transform=`scaleX(${clamp(y/Math.max(1,R.scrollHeight-vh)).toFixed(4)})`;
 fields.forEach(f=>f());amb();
}
function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(upd)}}
addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);upd();

/* current page marker */
const dot=$('#nav .dot'),cur=$('#nav a[aria-current=page]');
const placeDot=()=>{if(!dot)return;if(cur){dot.style.opacity=1;dot.style.left=cur.offsetLeft+14+'px';dot.style.width=cur.offsetWidth-28+'px'}};
placeDot();addEventListener('resize',placeDot);d.fonts&&d.fonts.ready.then(placeDot);


/* menu */
const mb=$('#mb'),mn=$('#mn');
function menu(o){R.classList.toggle('menu',o);mb.setAttribute('aria-expanded',o);const r=mb.getBoundingClientRect();mn.style.setProperty('--ox',r.left+r.width/2+'px');mn.style.setProperty('--oy',r.top+r.height/2+'px');if(o)hd.classList.remove('hide');lenis&&(o?lenis.stop():lenis.start())}
mb&&mb.addEventListener('click',()=>menu(!R.classList.contains('menu')));

/* language menu */
const lg=$('#lg'),lgb=$('#lgb');
if(lg&&lgb){
 const set=o=>{lg.classList.toggle('open',o);lgb.setAttribute('aria-expanded',o)};
 lgb.addEventListener('click',e=>{e.stopPropagation();set(!lg.classList.contains('open'))});
 d.addEventListener('click',e=>{if(!lg.contains(e.target))set(false)});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&lg.classList.contains('open')){set(false);lgb.focus()}});
}
// remember the language here and in a cookie, so the site's front door (/) opens it next time
const keep=l=>{try{localStorage.setItem('es-lang',l)}catch(e){}try{d.cookie='eiad_locale='+l+';path=/;max-age=31536000;samesite=lax'}catch(e){}};
$$('a[data-lang]').forEach(a=>a.addEventListener('click',()=>keep(a.dataset.lang)));
keep(R.lang);

/* links: smooth on the same page, a soft hand-off between pages */
const norm=p=>p.replace(/index\.html$/,'');
function scrollToEl(t){
 if(lenis)lenis.scrollTo(t,{offset:t===0?0:-88,duration:1.5});
 else if(t===0)scrollTo({top:0,behavior:RM?'auto':'smooth'});else t.scrollIntoView({behavior:RM?'auto':'smooth'});
}
d.addEventListener('click',e=>{
 const a=e.target.closest&&e.target.closest('a[href]');if(!a||a.target==='_blank'||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button)return;
 let u;try{u=new URL(a.getAttribute('href'),location.href)}catch(x){return}
 if(u.origin!==location.origin)return;
 const same=norm(u.pathname)===norm(location.pathname);
 if(same){
  const t=!u.hash||u.hash==='#top'?0:$(u.hash);if(t==null)return;
  e.preventDefault();if(R.classList.contains('menu'))menu(false);scrollToEl(t);return;
 }
 if(R.classList.contains('menu'))menu(false);
 if(XVT||RM)return;
 e.preventDefault();d.body.classList.add('leaving');setTimeout(()=>{location.href=u.href},300);
});
addEventListener('pageshow',()=>d.body.classList.remove('leaving'));

/* copy */
function done(b){const l=$('.lbl',b),o=l.dataset.o||(l.dataset.o=l.textContent);b.classList.add('done');l.textContent=I.copied||'✓';clearTimeout(b._t);b._t=setTimeout(()=>{b.classList.remove('done');l.textContent=o},1900)}
async function copy(txt,b){
 try{await navigator.clipboard.writeText(txt);done(b)}
 catch(e){const ta=d.createElement('textarea');ta.value=txt;ta.style.position='fixed';ta.style.opacity='0';d.body.append(ta);ta.select();let ok=false;try{ok=d.execCommand('copy')}catch(x){}ta.remove();if(ok)done(b);else $('.lbl',b).textContent=I.manual||''}
}
$$('[data-copy]').forEach(b=>b.addEventListener('click',()=>copy(b.dataset.copy,b)));

/* message composer */
const cmpF=$('#cmp');
if(cmpF){
 const ids=['c-ctx','c-con','c-out'],lbs=I.labels||['','',''];
 const msg=()=>{const p=ids.map((id,i)=>{const v=$('#'+id).value.trim();return v?lbs[i]+': '+v:''}).filter(Boolean);return (I.hello||'')+(p.length?'\n\n'+p.join('\n'):'')};
 const sync=()=>{
  $('#wa').href='https://wa.me/60183035842?text='+encodeURIComponent(msg());
  let n=0;ids.forEach(id=>{const f=$('#'+id),h=!!f.value.trim();n+=h;f.closest('.fld').classList.toggle('has',h);if(!CSS.supports('field-sizing','content')){f.style.height='auto';f.style.height=f.scrollHeight+2+'px'}});
  $('#cmpn').textContent=n?(I.ready||'').replace('{n}',n):(I.note||'');
 };
 cmpF.addEventListener('input',sync);cmpF.addEventListener('submit',e=>e.preventDefault());sync();
 $('#cpm').addEventListener('click',e=>copy(msg(),e.currentTarget));
}

/* lightbox: the picture grows out of its card */
const lb=$('#lb');
if(lb){
 const lbi=$('#lbi'),lbc=$('#lbc');let from=null;
 const flip=(a,b)=>`translate(${a.left-b.left}px,${a.top-b.top}px) scale(${a.width/b.width},${a.height/b.height})`;
 d.addEventListener('click',e=>{
  const v=e.target.closest&&e.target.closest('.wk-c.on .wk-img');if(!v||v.classList.contains('no-zoom'))return;
  const im=$('img',v);from=im;lbi.src=im.currentSrc||im.src;lbi.alt=im.alt;lb.hidden=false;d.body.style.overflow='hidden';lenis&&lenis.stop();
  const run=()=>{if(RM||lb.hidden)return;const a=im.getBoundingClientRect(),b=lbi.getBoundingClientRect();im.style.visibility='hidden';
   lbi.animate([{transform:flip(a,b),borderRadius:'4px'},{transform:'none',borderRadius:'14px'}],{duration:750,easing:EZ});
   lb.animate([{backgroundColor:'rgba(4,7,14,0)'},{backgroundColor:'rgba(4,7,14,.92)'}],{duration:500,easing:'ease-out'});
   lbc.animate([{opacity:0},{opacity:1}],{duration:400,delay:300,fill:'backwards'})};
  (lbi.decode?lbi.decode():Promise.resolve()).then(run,run);lbc.focus({preventScroll:true});
 });
 const closeLb=()=>{
  if(lb.hidden)return;
  const fin=()=>{lb.hidden=true;d.body.style.overflow='';if(from){from.style.visibility='';const fc=from.closest('button,[tabindex]');fc&&fc.focus({preventScroll:true})}lenis&&lenis.start();lbi.getAnimations().forEach(x=>x.cancel());lb.getAnimations().forEach(x=>x.cancel())};
  if(RM||!from)return fin();
  const a=from.getBoundingClientRect(),b=lbi.getBoundingClientRect();
  lbi.animate([{transform:'none'},{transform:flip(a,b)}],{duration:600,easing:'cubic-bezier(.7,0,.2,1)',fill:'forwards'}).finished.then(fin,fin);
  lb.animate([{backgroundColor:'rgba(4,7,14,.92)'},{backgroundColor:'rgba(4,7,14,0)'}],{duration:600,fill:'forwards'});
 };
 lb.addEventListener('click',closeLb);addEventListener('keydown',e=>{if(e.key==='Escape')closeLb()});
}
addEventListener('keydown',e=>{if(e.key==='Escape'&&R.classList.contains('menu'))menu(false)});

/* smooth scrolling, when the library is there */
if(!RM){
 const s=d.createElement('script');s.src='https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js';
 s.onload=()=>{try{lenis=new Lenis({lerp:.1,wheelMultiplier:.9});lenis.on('scroll',onScroll);const lr=t=>{lenis.raf(t);requestAnimationFrame(lr)};requestAnimationFrame(lr)}catch(e){lenis=null}};
 d.head.append(s);
}
}
