import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="ELEMENTAL BATTLE", page_icon="⚔️", layout="wide")
st.markdown("<style>#MainMenu,header,footer{visibility:hidden}.block-container{padding:0!important;max-width:100%!important}</style>", unsafe_allow_html=True)

APP = r'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}html,body{margin:0;background:#080a10;color:#e8eaf0;font:12px Consolas,monospace}
body{background:radial-gradient(ellipse at 50% 10%,#1a2240 0,#090b12 65%) fixed}
#shell{width:min(920px,96vw);margin:0 auto;padding:12px 8px}
.brand{text-align:center;letter-spacing:8px;font-size:24px;font-weight:700;background:linear-gradient(90deg,#ff8a24,#ffe56b,#45b7ff,#a77cff,#ff8a24);background-size:300%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:fl 6s linear infinite;filter:drop-shadow(0 0 12px #4baeff88)}
@keyframes fl{to{background-position:300%}}
.tag{text-align:center;color:#7d8ba2;font-size:9px;letter-spacing:4px;margin:4px 0 14px}
.panel{background:#0d111bf5;border:1px solid #343c4c;box-shadow:0 10px 40px #000a,inset 0 0 28px #19223855;padding:20px;border-radius:6px;max-width:560px;margin:0 auto}
.panel.wide{max-width:900px;padding:12px}
.h{text-align:center;color:#72caff;letter-spacing:3px;font-size:14px;margin:3px 0 14px}
.sub{text-align:center;color:#8792a6;font-size:11px;line-height:1.6;margin:0 0 12px}
.btn{display:block;width:100%;margin:8px 0;padding:13px;color:#e9effa;background:#121927;border:1px solid #58647a;border-radius:3px;font:12px Consolas,monospace;letter-spacing:1.2px;cursor:pointer;transition:.15s}
.btn:hover{background:#1a2940;border-color:#78cfff;box-shadow:0 0 14px #32aaff44;transform:translateY(-1px)}
.green{border-color:#55bf7b}.gold{border-color:#d7a64b}.blue{border-color:#4a9ce0}.red{border-color:#c65b65}.purple{border-color:#9a78dc}
.btn.sm{width:auto;display:inline-block;padding:8px 12px;margin:0;min-width:90px}
.bal{display:flex;justify-content:center;gap:20px;margin:6px 0 14px}.gt{color:#ffd27c}.mt{color:#85caff}
.tabs{display:flex;flex-wrap:wrap;justify-content:center;gap:5px;margin:8px 0 12px}
.tab{background:#121a28;border:1px solid #38465a;color:#bfc9da;padding:8px 10px;font:10px Consolas;cursor:pointer}.tab.on{border-color:#66c8ff;color:#fff;background:#1a2a3e}
.item{display:flex;gap:12px;align-items:center;border-top:1px solid #283142;padding:11px 2px}.item .d{flex:1}.item small{display:block;color:#8490a5;margin-top:4px;font-size:10px}
.hud{display:flex;justify-content:space-between;margin-bottom:6px;font-size:11px}.wl{color:#ffd27c;letter-spacing:1px}.hr{color:#93a6c1}
.bars{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:6px}.bl{font-size:10px;margin-bottom:3px}
.bar{height:8px;background:#202838;border:1px solid #313c50;border-radius:5px;overflow:hidden}.fill{height:100%;transition:width .12s}
.hp{background:linear-gradient(90deg,#e63e55,#ff7d69)}.mp{background:linear-gradient(90deg,#237ce8,#55caff)}
#aw{position:relative;border:1px solid #30394a;box-shadow:inset 0 0 45px #000;overflow:hidden}
#arena{display:block;width:100%;height:auto;aspect-ratio:900/520;touch-action:none;cursor:crosshair;background:#070a10}
#am{position:absolute;left:50%;top:10px;transform:translateX(-50%);color:#ffd47c;text-shadow:0 0 8px #000;font-size:11px;pointer-events:none}
.ctl{display:flex;justify-content:space-between;gap:10px;padding:10px 0 0;flex-wrap:wrap;align-items:center}
.cb{background:#111927;border:1px solid #536078;color:#e7edf7;padding:10px 12px;font:11px Consolas;cursor:pointer;margin-right:5px}.cb:hover{border-color:#6ecaff}.cb.sk{border-color:#b47a3c}
.hint{font-size:10px;color:#77849b;line-height:1.8}
.pad{display:none;grid-template-columns:repeat(3,34px);gap:4px}.pad button{height:30px;background:#111927;color:#dce7f7;border:1px solid #46536a;touch-action:none}
.toast{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);background:#172235;border:1px solid #5a7799;padding:9px 16px;z-index:9;pointer-events:none;opacity:0;transition:opacity .2s}.toast.show{opacity:1}
.menu{max-width:620px;margin:0 auto}
.chips{display:flex;justify-content:center;gap:10px;margin-bottom:14px}
.chip{padding:6px 14px;border-radius:20px;background:#0d1320;border:1px solid #2a3550}
.orbs{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:0 auto 10px;max-width:460px}
.orbs i{width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,var(--c) 45%,#0007);box-shadow:0 0 12px var(--c);animation:bob 3s ease-in-out infinite}
.orbs i:nth-child(2n){animation-delay:-1s}.orbs i:nth-child(3n){animation-delay:-2s}
@keyframes bob{50%{transform:translateY(-6px)}}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.card{position:relative;text-align:left;padding:16px 16px 16px 22px;background:linear-gradient(135deg,#131b2c,#0c111c);border:1px solid #2a3550;border-radius:10px;color:#e8eaf0;font:inherit;cursor:pointer;overflow:hidden;transition:.18s}
.card:before{content:'';position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--c);box-shadow:0 0 14px var(--c)}
.card:hover{transform:translateY(-3px);border-color:var(--c);box-shadow:0 8px 26px #0008}
.card b{display:block;font-size:15px;letter-spacing:2px;margin-bottom:6px}.card small{color:#8d99b0;font-size:11px;line-height:1.5}
.card.wide{grid-column:1/-1}
.code{text-align:center;font:700 34px Consolas;letter-spacing:10px;color:#ffe56b;margin:8px 0 14px;text-shadow:0 0 14px #ffb84a88;user-select:all}
.inp{width:100%;padding:12px;background:#0d1320;border:1px solid #58647a;color:#fff;font:16px Consolas;text-align:center;letter-spacing:6px;text-transform:uppercase;border-radius:3px}
@media(max-width:600px){.cards{grid-template-columns:1fr}}
@media(max-width:600px){.pad{display:grid}.hint{display:none}.brand{font-size:17px}}
@media(prefers-reduced-motion:reduce){.brand{animation:none}}
</style><script src="https://cdn.jsdelivr.net/npm/peerjs@1.5.4/dist/peerjs.min.js"></script></head><body>
<div id="shell"><div class="brand">ELEMENTAL BATTLE</div><div class="tag">CONTROL THE ELEMENTS</div><main id="app"></main></div>
<div id="toast" class="toast"></div>
<script>
(()=>{'use strict';
const $=i=>document.getElementById(i),app=$('app'),R=(a,b)=>Math.random()*(b-a)+a,H=Math.hypot;
const E={ // skill, mana, dmg, color, type, cooldown
Fire:['Fireball',25,38,'#ff8a24','ball',2.5],Ice:['Frost Nova',30,30,'#79dfff','nova',4],
Water:['Tsunami',35,38,'#329dff','fan',3.5],Wind:['Cyclone',35,30,'#a9f3e5','fan',3],
Earth:['Quake',40,40,'#b58a51','nova',4],Shadow:['Shadow Step',40,48,'#a77cff','blink',3.5],
Lightning:['Thunderstorm',45,36,'#ffe56b','chain',4],Nature:['Nature Bind',35,26,'#69d477','zone',4],
Poison:['Toxic Cloud',35,16,'#a9dc54','zone',4],Blood:['Blood Nova',35,34,'#ff536f','heal',3.5],
Smoke:['Smoke Veil',30,26,'#b5bdc9','nova',3.5],Void:['Black Hole',100,22,'#a48aff','zone',8],
Meteor:['Meteor Rain',50,60,'#ff7540','meteor',6],Light:['Light Cannon',35,55,'#fff1a0','beam',3],
Crystal:['Crystal Burst',40,34,'#8beaff','fan',3.5],Metal:['Steel Storm',40,30,'#bac5d4','fan',3.5],
Magma:['Volcano',50,60,'#ff532b','meteor',6],Time:['Time Stop',40,40,'#e8b7ff','freeze',7],
Sand:['Sandstorm',35,20,'#e0c079','zone',4],Plasma:['Plasma Beam',45,60,'#ff6bd6','beam',3],Spirit:['Soul Burst',40,34,'#9fffe0','heal',3.5],
Gravity:['Gravity Well',80,26,'#7a8cff','zone',7],Aurora:['Aurora Blast',45,34,'#6dffb0','fan',3.5],Cosmic:['Supernova',90,90,'#ff9bf5','nova',7]};
const CH={Rare:[100,'coins',['Wind','Earth','Shadow','Lightning','Sand']],Epic:[250,'coins',['Nature','Smoke','Blood','Spirit']],
Legendary:[5,'gems',['Poison','Meteor','Light','Metal','Plasma','Aurora']],Mythical:[10,'gems',['Time','Void','Crystal','Magma','Gravity','Cosmic']]};
const COS={Accessories:[['Blue Flame Crown',100],['Dark Wings',150],['Energy Halo',200]],'Weapon Skin':[['Flame Sword',120],['Ice Blade',150],['Void Katana',250]],
'Elements Aura':[['Fire Aura',100],['Water Aura',100],['Shadow Aura',200]],'Kill effect':[['Explosion',150],['Lightning Burst',200]],
'Skill effect':[['Blue Energy',150],['Dark Energy',200]],Titles:[['Element Master',300],['The Destroyer',500]]};
const AU={'Fire Aura':'#ff8a24','Water Aura':'#329dff','Shadow Aura':'#a77cff'};
const T={grunt:{r:14,hp:1,sp:1,dm:1,c:'#ff694f'},fast:{r:10,hp:.5,sp:2.1,dm:.7,c:'#ffd24f'},tank:{r:22,hp:3.2,sp:.55,dm:1.6,c:'#ff4fa0'},
shooter:{r:13,hp:.8,sp:.8,dm:1,c:'#4fffc0'},boss:{r:30,hp:14,sp:.6,dm:2.5,c:'#cc75ff'}};
const S={page:'menu',coins:0,gems:0,un:['Fire','Ice','Water'],el:'Fire',inv:[],dl:0,ml:0,cat:'Accessories',best:0,el2:'Fire',mm:0,keys:{}},NET={on:0,role:'',rk:{},rm:null,rh:0};
try{Object.assign(S,JSON.parse(localStorage.eb||'{}'))}catch(e){}
const save=()=>{try{localStorage.eb=JSON.stringify({coins:S.coins,gems:S.gems,un:S.un,el:S.el,inv:S.inv,dl:S.dl,ml:S.ml,best:S.best})}catch(e){}};
const has=n=>S.inv.includes(n),PL=()=>['Void','Gravity'].includes(S.el);let G=null,ctx=null,T0=0,AC;
function toast(m){const t=$('toast');t.textContent=m;t.classList.add('show');clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove('show'),1500)}
function sfx(f=300,d=.1,ty='sine',v=.04,sl=0){try{AC=AC||new AudioContext();const n=AC.currentTime,o=AC.createOscillator(),g=AC.createGain();o.type=ty;o.frequency.setValueAtTime(f,n);o.frequency.exponentialRampToValueAtTime(Math.max(30,f+sl),n+d);g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+d);o.connect(g);g.connect(AC.destination);o.start();o.stop(n+d)}catch(e){}}
const b=(l,a,c='',n='')=>`<button class="btn ${c}" data-a="${a}" data-n="${n}">${l}</button>`;
const P=(h,body)=>app.innerHTML=`<section class="panel"><div class="h">${h}</div>${body}</section>`;
function page(p){S.page=p;({
menu:()=>{const cd=(t,s,a,c,w)=>`<button class="card ${w||''}" style="--c:${c}" data-a="${a}"><b>${t}</b><small>${s}</small></button>`;
app.innerHTML=`<section class="menu"><div class="chips"><span class="chip gt">◈ ${S.coins}</span><span class="chip mt">◆ ${S.gems}</span><span class="chip">Best ${S.best}</span></div><div class="orbs">${Object.keys(E).map(k=>`<i style="--c:${E[k][3]};opacity:${S.un.includes(k)?1:.22}" title="${k}"></i>`).join('')}</div><p class="sub">${S.un.length} of ${Object.keys(E).length} elements unlocked</p><div class="cards">${cd('SURVIVE','Solo waves, bosses and endless mode','diff','#55bf7b','wide')}${cd('1V1 ONLINE','Find an opponent over the internet, or play a friend with a room code','online','#55d6ff','wide')}${cd('LOCAL CO-OP','Two players, one keyboard','coop','#4a9ce0')}${cd('LOCAL DUEL','1v1, last mage standing','duel','#ff5c67')}${cd('STORE','Chests, upgrades, cosmetics','store','#d7a64b')}${cd('ELEMENTS','Pick your power','pick','#9a78dc')}</div></section>`},
diff:()=>P('SELECT DIFFICULTY',b('EASY · 20 WAVES','Easy','green')+b('NORMAL · 30 WAVES','Normal','gold')+b('HARD · 50 WAVES','Hard','red')+b('ENDLESS','Endless','purple')+b('BACK','menu')),
store,pick,online,battle:renderBattle,
result:()=>P(G.mode==='duel'?G.winner+' WINS':G.won?'VICTORY':'GAME OVER',`<p class="sub">Score ${G.score} · Best ${S.best}<br>Wave ${G.w} · Kills ${G.kills}</p>${NET.on?(NET.role==='h'?b('REMATCH','rematch','green'):'<p class="sub">Waiting for the host…</p>'):b('PLAY AGAIN','diff','green')}${b('MAIN MENU','menu')}`)}[p])()}
function store(){const cats=[...Object.keys(COS),'Chests','Upgrades'];let c='';
 if(COS[S.cat])c=COS[S.cat].map(([n,p])=>`<div class="item"><div class="d"><b>${n}</b><small>${p} ECoins</small></div><button class="btn sm" data-a="buy" data-n="${n}|${p}">${has(n)?'OWNED':'BUY'}</button></div>`).join('');
 else if(S.cat==='Chests')c=Object.entries(CH).map(([n,[p,w,d]])=>`<div class="item"><div class="d"><b>${n.toUpperCase()} CHEST</b><small>${p} ${w==='coins'?'ECoins':'EGems'} · ${d.join(' / ')} (${100/d.length|0}% each)</small></div><button class="btn sm" data-a="chest" data-n="${n}">OPEN</button></div>`).join('');
 else c=[['damage','Damage Boost',S.dl,100],['money','Money Booster',S.ml,150]].map(([k,n,l,p])=>`<div class="item"><div class="d"><b>${n}</b><small>Level ${l}/5</small></div><button class="btn sm" data-a="up" data-n="${k}">${l>=5?'MAX':p*(l+1)+' COINS'}</button></div>`).join('');
 P('ELEMENTAL STORE',`<div class="bal"><span class="gt">◈ ${S.coins} ECoins</span><span class="mt">◆ ${S.gems} EGems</span></div><div class="tabs">${cats.map(x=>`<button class="tab ${S.cat===x?'on':''}" data-a="cat" data-n="${x}">${x}</button>`).join('')}</div>${c}<p class="sub" style="margin-top:14px">Unlocked: ${S.un.join(' · ')}</p>${b('BACK','menu')}`)}
function online(){P('PLAY ONLINE',(NET.role==='h'&&!NET.mm?`<p class="sub">Share this code with your friend</p><div class="code">${NET.code}</div>`:'')+`<p class="sub">${NET.mm&&!NET.on?'Searching for an opponent… keep this tab open.':NET.msg||'Host a room, or join your friend’s room.'}</p>`+(NET.role?'':b('FIND 1V1 MATCH','find','gold')+b('HOST CO-OP','host','green','coop')+b('HOST DUEL','host','red','duel')+`<hr style="border:0;border-top:1px solid #283142;margin:14px 0"><input id="jc" class="inp" maxlength="5" placeholder="ROOM CODE">`+b('JOIN','join','blue'))+b('BACK','menu'))}
const ns=o=>{try{NET.c&&NET.c.open&&NET.c.send(typeof o==='string'?o:JSON.stringify(o))}catch(e){}};
const SK=['w','mode','hp','mhp','mp','mmp','dn','cd','combo','ct','score','shake','ban','bt','red','aim','p','en','sh','eb','pk','zn','bm','rg','lt','tx','kills','over','won','winner'];
function snap(){const o={t:'s',el:S.el,q:G.q};for(const k of SK)o[k]=G[k];o.L=G.L===1/0?-1:G.L;o.pt=G.pt.slice(-50);return JSON.stringify(o,(k,v)=>k==='hl'||k==='sv'?undefined:typeof v==='number'?Math.round(v*10)/10:v)}
function netStop(){clearInterval(NET.t1);const c=NET.c,p=NET.peer;NET.c=null;NET.peer=null;try{c&&c.close();p&&p.destroy()}catch(e){}Object.assign(NET,{on:0,role:'',code:'',msg:'',rk:{},rm:null,rh:0,ended:0,mm:0,miss:null,taken:null,got:0})}
function wire(c){c.on('data',onData);c.on('close',()=>{if(NET.c===c){if(NET.miss&&!NET.got)return NET.miss();toast('Opponent disconnected');netStop();page('menu')}})}
function startNet(){NET.ended=0;start(NET.gm==='duel'?'Endless':'Normal',NET.gm);G.q.el=NET.cel||'Fire';ns({t:'go'})}
function netFind(n){if(n>3){netHost('duel','Q'+(Math.random()*4|0));NET.mm=1;NET.taken=()=>{if(++NET.ft>5){netStop();NET.msg='No match found. Try again.';return online()}netFind(0)};return online()}
 netJoin('Q'+n,()=>netFind(n+1));NET.mm=1;online()}
function netHost(mode,cd){if(typeof Peer==='undefined')return toast('Online library failed to load');netStop();
 const code=cd||Array.from({length:5},()=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[Math.random()*32|0]).join('');NET.role='h';NET.code=code;NET.gm=mode;NET.msg='Opening room…';online();
 const pr=NET.peer=new Peer('ebattle-'+code);pr.on('open',()=>{NET.msg='Waiting for your friend…';online()});
 pr.on('error',e=>{if(e.type==='unavailable-id'&&NET.taken)return NET.taken();NET.msg='Connection error: '+e.type;NET.role='';online()});
 pr.on('connection',c=>{if(NET.c){c.close();return}NET.c=c;wire(c);c.on('open',()=>{NET.on=1})})}
function netJoin(code,miss){if(typeof Peer==='undefined')return toast('Online library failed to load');netStop();NET.miss=miss;NET.role='c';NET.msg='Connecting…';online();
 const pr=NET.peer=new Peer();pr.on('error',e=>{if(e.type==='peer-unavailable'&&NET.miss)return NET.miss();NET.msg=e.type==='peer-unavailable'?'Room not found. Check the code.':'Connection error: '+e.type;NET.role='';online()});
 pr.on('open',()=>{const c=NET.c=pr.connect('ebattle-'+code);wire(c);c.on('open',()=>{NET.on=1;NET.msg='Connected. Waiting for the host…';online();ns({t:'hi',el:S.el});
  NET.t1=setInterval(()=>{if(S.page==='battle'&&G)ns({t:'i',k:Object.fromEntries(Object.entries(S.keys).filter(e=>e[1])),mon:G.mon,mx:G.mx,my:G.my,h:G.hold})},33)})})}
function onData(d){let m;try{m=typeof d==='string'?JSON.parse(d):d}catch(e){return}
 if(NET.role==='h'){if(m.t==='hi'){NET.cel=m.el;clearInterval(NET.t1);NET.t1=setInterval(()=>{if(G&&G.en)ns(snap())},33);startNet()}
  else if(m.t==='i'){NET.rk=m.k||{};NET.rm=m.mon?{x:m.mx,y:m.my}:null;NET.rh=m.h}
  else if(m.t==='c'&&S.page==='battle'&&G&&G.q&&!G.over)as2(cast)}
 else if(m.t==='s'){G=Object.assign(G||{mon:0,mx:450,my:260,hold:0},m);G.hel=m.el;if(G.L<0)G.L=1/0;if(m.over&&!NET.ended){NET.ended=1;setTimeout(()=>page('result'),800)}}
 else if(m.t==='go'){NET.got=1;NET.miss=null;NET.ended=0;G={mon:0,mx:450,my:260,hold:0};page('battle')}}
function pick(){const m=S.mm,tb=(cur,a)=>`<div class="tabs">${S.un.map(x=>`<button class="tab ${x===cur?'on':''}" style="${x===cur?'box-shadow:0 0 12px '+E[x][3]:''}" data-a="${a}" data-n="${x}">${x}</button>`).join('')}</div>`,e=E[S.el],e2=E[S.el2];
 P(m?'PLAYER 1':'SELECT ELEMENT',tb(S.el,'el')+`<p class="sub" style="color:${e[3]}">${e[0]} · ${e[1]} mana · ${e[4]}</p>`+(m?`<div class="h">PLAYER 2</div>`+tb(S.el2,'el2')+`<p class="sub" style="color:${e2[3]}">${e2[0]} · ${e2[1]} mana</p><p class="sub">P1: WASD · J attack · Space skill · Shift dash<br>P2: Arrows · , attack · . skill · / dash</p>`+b(m==='coop'?'START CO-OP':'START DUEL','go','green'):G&&!G.over?b('BACK TO BATTLE','battle'):'')+b('BACK','menu'))}
function renderBattle(){const e=E[S.el];P('',`<div class="hud"><span class="wl" id="wt"></span><span class="hr">${S.el.toUpperCase()}</span></div>
<div class="bars"><div><div class="bl" id="ht" style="color:#ff7580"></div><div class="bar"><div class="fill hp" id="hf"></div></div></div><div><div class="bl" id="mt2" style="color:#70bdff"></div><div class="bar"><div class="fill mp" id="mf"></div></div></div></div>
<div id="aw"><canvas id="arena" width="900" height="520"></canvas><div id="am"></div></div>
<div class="ctl"><div class="hint">WASD MOVE · MOUSE AIM · CLICK/J ATTACK<br>SPACE/RIGHT-CLICK SKILL · SHIFT DASH</div>
<div class="pad"><span></span><button data-h="arrowup">▲</button><span></span><button data-h="arrowleft">◀</button><button data-h="arrowdown">▼</button><button data-h="arrowright">▶</button></div>
<div><button class="cb" data-a="m1">⚔</button><button class="cb sk" data-a="skill">✦ ${e[0]}</button><button class="cb" data-a="dash">DASH</button><button class="cb" data-a="pick">ELEMENT</button><button class="cb" data-a="menu">MENU</button></div></div>`);
 const c=$('arena');c.classList.add('x');app.firstChild.className='panel wide';
 const m=ev=>{const r=c.getBoundingClientRect();G.mx=(ev.clientX-r.left)*900/r.width;G.my=(ev.clientY-r.top)*520/r.height;G.mon=1};
 c.addEventListener('pointermove',m);c.addEventListener('pointerdown',ev=>{m(ev);if(ev.button===2)NET.role==='c'?ns({t:'c'}):cast();else G.hold=1;});
 c.addEventListener('pointerup',()=>G.hold=0);c.addEventListener('contextmenu',ev=>ev.preventDefault());c.addEventListener('pointerleave',()=>{G.hold=0;G.mon=0})}

// ---------- run state ----------
function start(d,mode='solo'){G={mode,dn:0,isq:0,d,L:{Easy:20,Normal:30,Hard:50,Endless:1/0}[d],w:1,hp:100,mhp:100,mp:150,mmp:150,p:{x:450,y:290,r:14,hit:0,dash:0,dcd:0,dx:0,dy:0},
 en:[],sh:[],eb:[],pk:[],pt:[],zn:[],bm:[],rg:[],lt:[],tx:[],score:0,combo:0,ct:0,shake:0,stop:0,cd:0,m1:0,aim:0,over:0,won:0,end:0,mx:450,my:260,mon:0,hold:0,kills:0,ban:'',bt:0,red:0};
 if(mode!=='solo'){const du=mode==='duel';G.q={p:{x:du?780:520,y:290,r:14,hit:0,dash:0,dcd:0,dx:0,dy:0},hp:du?120:100,mhp:du?120:100,mp:150,mmp:150,cd:0,m1:0,aim:Math.PI,dn:0,el:S.el2};G.p.x=du?120:380;if(du)G.hp=G.mhp=120}
 if(mode==='duel'){G.ban='DUEL';G.bt=2}else wave();page('battle')}
function wave(){G.end=0;const w=G.w,boss=w%5===0,n=Math.min(4+(w*.7|0),18)-(boss?2:0),pool=['grunt','grunt','grunt'];
 if(w>2)pool.push('fast','fast');if(w>3)pool.push('shooter');if(w>5)pool.push('tank');if(w>8)pool.push('shooter','tank');
 for(let i=0;i<n;i++)add(pool[R(0,pool.length)|0]);if(boss)add('boss');
 G.ban=boss?'⚠ BOSS WAVE '+w:'WAVE '+w;G.bt=2;sfx(boss?80:220,.5,'sawtooth',.05,boss?-40:200)}
function add(k){const t=T[k],w=G.w;let x,y;do{const a=R(0,6.283);x=Math.max(30,Math.min(870,450+Math.cos(a)*470));y=Math.max(30,Math.min(490,260+Math.sin(a)*300))}while(H(x-G.p.x,y-G.p.y)<250);
 const hp=(30+w*10)*t.hp;G.en.push({k,x,y,r:t.r,hp,max:hp,sp:(42+w*1.2)*t.sp,dm:Math.round((8+w*.6)*t.dm),c:t.c,s0:.9,slow:0,fz:0,bn:0,fl:0,sh:R(1,2.5),id:R(0,9)})}
const near=(c,rg,ex=[])=>G.en.filter(e=>!ex.includes(e)&&e.s0<=0).sort((a,b)=>H(a.x-c.x,a.y-c.y)-H(b.x-c.x,b.y-c.y)).find(e=>H(e.x-c.x,e.y-c.y)<rg);
function burst(x,y,c,n){for(let i=0;i<n;i++){const a=R(0,6.283),v=R(50,260);G.pt.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:R(.25,.7),m:.7,c,r:R(1.5,4)})}}
const txt=(x,y,s,c,z)=>G.tx.push({x,y,s,c,z,l:.8});
function hit(e,d,col){if(e.s0>0||e.dead)return;const c=Math.random()<.15;d=Math.round(d*(c?2:1));e.hp-=d;e.fl=.1;txt(e.x,e.y-e.r,d+(c?'!':''),c?'#ffe56b':'#fff',c?18:12);burst(e.x,e.y,col,c?10:4);sfx(c?520:260,.06,'triangle',.03);if(c)G.stop=.04;if(e.hp<=0)kill(e,col)}
function kill(e,col){e.dead=1;G.en=G.en.filter(x=>x!==e);G.kills++;G.combo++;G.ct=2.5;G.score+=Math.round(e.max*(1+G.combo*.1));burst(e.x,e.y,col,28);
 const big=has('Explosion')||has('Lightning Burst');G.rg.push({x:e.x,y:e.y,r:0,max:big?130:e.k==='boss'?220:55,col,t:.45});
 G.shake=Math.max(G.shake,e.k==='boss'?20:4);G.stop=e.k==='boss'?.15:.03;sfx(150,.2,'sawtooth',.05,-90);
 const n=e.k==='boss'?6:1;for(let i=0;i<n;i++){const r=Math.random();if(r<.5||n>1)G.pk.push({x:e.x,y:e.y,k:'c',vx:R(-90,90),vy:R(-90,90)});else if(r<.65)G.pk.push({x:e.x,y:e.y,k:'h',vx:0,vy:0});else if(r<.85)G.pk.push({x:e.x,y:e.y,k:'m',vx:0,vy:0})}
 if(e.k==='boss'){S.gems++;toast('+1 EGem');G.pk.push({x:e.x,y:e.y,k:'h',vx:0,vy:0})}
 if(!G.en.length)clear()}
function clear(){if(G.end||G.over)return;G.end=1;
 if(G.d==='Endless'){S.coins+=Math.round(10*(1+S.ml*.1));S.gems++}
 else if(G.w>=G.L){const r={Easy:[200,0],Normal:[500,0],Hard:[1000,10]}[G.d];S.coins+=Math.round(r[0]*(1+S.ml*.1));S.gems+=r[1];G.won=1;return finish()}
 G.ban='WAVE CLEARED';G.bt=1.2;G.lt.push({t:1.4,f:()=>{G.w++;G.mp=Math.min(G.mmp,G.mp+30);G.hp=Math.min(G.mhp,G.hp+8);wave()}})}
function finish(){G.over=1;S.best=Math.max(S.best,G.score);save();setTimeout(()=>page('result'),G.won?900:800)}
function hurtP(d){const p=G.p;if(p.hit>0||G.over)return;G.hp-=d;p.hit=.7;G.shake=12;G.red=.5;G.combo=0;burst(p.x,p.y,'#ff5668',12);sfx(90,.25,'sawtooth',.06,-40);if(G.hp<=0){G.hp=0;G.dn=1}}
function proj(a,dmg,r,col,o={}){const s=o.spd||600;G.sh.push({x:G.p.x,y:G.p.y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,dmg,r,col,l:1.3,pierce:o.pierce||0,aoe:o.aoe||0,burn:o.burn,hl:[],o:G.isq|0})}
const tgt=o=>o?(G.isq?G.sv:G):G.q;
function dmgP(t,d,x,y,r){if(t.dn||t.p.hit>0||H(t.p.x-x,t.p.y-y)>r+t.p.r)return 0;t.hp-=d;t.p.hit=.5;burst(t.p.x,t.p.y,'#ff5668',10);sfx(110,.2,'sawtooth',.05,-50);G.shake=Math.max(G.shake,6);if(t.hp<=0){t.hp=0;t.dn=1}return 1}
function ring(x,y,r,D,col,fx,o=G.isq|0){G.rg.push({x,y,r:0,max:r,col,t:.45});for(const e of [...G.en])if(H(e.x-x,e.y-y)<r+e.r){hit(e,D,col);if(fx==='slow')e.slow=2.5;if(fx==='heal')G.hp=Math.min(G.mhp,G.hp+4)}if(G.mode==='duel'&&D)dmgP(tgt(o),D,x,y,r)}
function beam(x1,y1,x2,y2,col,w,D,zig){G.bm.push({x1,y1,x2,y2,col,w,t:.25,zig});if(!D)return;const l=(x2-x1)**2+(y2-y1)**2,d=e=>{const u=Math.max(0,Math.min(1,((e.x-x1)*(x2-x1)+(e.y-y1)*(y2-y1))/l));return H(e.x-x1-u*(x2-x1),e.y-y1-u*(y2-y1))};
 for(const e of [...G.en])if(d(e)<w+e.r)hit(e,D,col);if(G.mode==='duel'){const t=tgt(G.isq|0);if(d(t.p)<w+t.p.r)dmgP(t,D,t.p.x,t.p.y,99)}}
function m1(){const e=E[S.el];G.m1=.22;proj(G.aim,14+S.dl*5,6,e[3],{spd:720});sfx(500,.07,'square',.015,-200)}
function cast(){if(S.page!=='battle'||G.over||G.dn)return;const[nm,cost,dm,col,ty,cd]=E[S.el],p=G.p,a=G.aim,D=dm+S.dl*8;
 if(G.cd>0)return toast('Cooldown '+G.cd.toFixed(1)+'s');if(G.mp<cost)return toast('Not enough mana');
 G.mp-=cost;G.cd=cd;G.shake=Math.max(G.shake,8);toast(nm+'!');sfx(180,.3,'sawtooth',.05,300);
 if(ty==='ball')proj(a,D,13,col,{aoe:110,burn:1,spd:520});
 else if(ty==='fan')for(let i=-2;i<=2;i++)proj(a+i*.2,D,9,col,{pierce:3,spd:620});
 else if(ty==='nova'||ty==='heal')ring(p.x,p.y,175,D,col,ty==='heal'?'heal':'slow');
 else if(ty==='chain'){let c={x:p.x,y:p.y},ex=[];for(let i=0;i<7;i++){const t=near(c,420,ex);if(!t)break;ex.push(t);beam(c.x,c.y,t.x,t.y,col,3,0,1);hit(t,D,col);c=t}if(G.mode==='duel'){const t=tgt(G.isq|0);beam(p.x,p.y,t.p.x,t.p.y,col,3,0,1);dmgP(t,D,t.p.x,t.p.y,99)}}
 else if(ty==='beam')beam(p.x,p.y,p.x+Math.cos(a)*1000,p.y+Math.sin(a)*1000,col,22,D);
 else if(ty==='zone')G.zn.push({x:(G.mon&&!G.isq)?G.mx:p.x+Math.cos(a)*180,y:(G.mon&&!G.isq)?G.my:p.y+Math.sin(a)*180,r:PL()?200:130,t:PL()?3.5:4,col,dmg:D,pull:PL(),tk:0,o:G.isq|0});
 else if(ty==='meteor'){const cx=(G.mon&&!G.isq)?G.mx:p.x+Math.cos(a)*200,cy=(G.mon&&!G.isq)?G.my:p.y+Math.sin(a)*200;for(let i=0;i<7;i++){const x=cx+R(-100,100),y=cy+R(-100,100),o=G.isq|0;G.lt.push({t:.5+i*.17,x,y,r:70,col,f:()=>{ring(x,y,70,D,col,0,o);G.shake=8;sfx(70,.3,'sawtooth',.06,-30)}})}}
 else if(ty==='freeze'){for(const e of G.en){e.fz=2.8;hit(e,D,col)}if(G.mode==='duel'){const t=tgt(G.isq|0);dmgP(t,D,t.p.x,t.p.y,99)}G.rg.push({x:p.x,y:p.y,r:0,max:900,col,t:.8})}
 else if(ty==='blink'){ring(p.x,p.y,90,D,col);p.x=Math.max(22,Math.min(878,p.x+Math.cos(a)*230));p.y=Math.max(22,Math.min(498,p.y+Math.sin(a)*230));p.hit=Math.max(p.hit,.5);ring(p.x,p.y,110,D,col)}}
const FL=['p','hp','mhp','mp','mmp','cd','m1','aim','dn'];
function as2(fn){const q=G.q,sv={};for(const k of FL){sv[k]=G[k];G[k]=q[k]}G.sv=sv;G.isq=1;const e=S.el;S.el=q.el;try{fn()}finally{for(const k of FL){q[k]=G[k];G[k]=sv[k]}G.isq=0;S.el=e}}
function dash(){if(!G||G.over||G.dn||G.p.dcd>0)return;const p=G.p,l=H(p.ix||0,p.iy||0);p.dx=l?p.ix/l:Math.cos(G.aim);p.dy=l?p.iy/l:Math.sin(G.aim);p.dash=.17;p.dcd=1.1;p.hit=Math.max(p.hit,.3);sfx(700,.15,'sine',.04,-500)}
const C1={r:['d'],l:['a'],u:['w'],d:['s'],f:['j'],h:['shift']},C1s={r:['d','arrowright'],l:['a','arrowleft'],u:['w','arrowup'],d:['s','arrowdown'],f:['j'],h:['shift']},C2={r:['arrowright'],l:['arrowleft'],u:['arrowup'],d:['arrowdown'],f:[','],h:['/']};
function pctl(dt,c){const p=G.p,N=G.isq&&NET.on,k=N?NET.rk:S.keys,K=a=>a.some(x=>k[x]);p.hit=Math.max(0,p.hit-dt);p.dcd-=dt;G.cd-=dt;G.m1-=dt;G.mp=Math.min(G.mmp,G.mp+4*dt);if(G.dn)return;
 const ax=K(c.r)-K(c.l),ay=K(c.d)-K(c.u),l=H(ax,ay)||1;p.ix=ax;p.iy=ay;if(K(c.h))dash();
 if(p.dash>0){p.dash-=dt;p.x+=p.dx*850*dt;p.y+=p.dy*850*dt;G.pt.push({x:p.x,y:p.y,vx:0,vy:0,l:.25,m:.25,c:E[S.el][3],r:12})}else{p.x+=ax/l*235*dt;p.y+=ay/l*235*dt}
 p.x=Math.max(22,Math.min(878,p.x));p.y=Math.max(22,Math.min(498,p.y));
 const tg=G.mode==='duel'?(G.isq?G.sv.p:G.q.p):near(p,1e9);
 if(N&&NET.rm)G.aim=Math.atan2(NET.rm.y-p.y,NET.rm.x-p.x);else if(!G.isq&&G.mon)G.aim=Math.atan2(G.my-p.y,G.mx-p.x);else if(tg)G.aim=Math.atan2(tg.y-p.y,tg.x-p.x);
 if((K(c.f)||(!G.isq&&G.hold||N&&NET.rh))&&G.m1<=0&&!p.dash)m1()}

function update(dt){const p=G.p,k=S.keys,el=E[S.el],solo=G.mode==='solo';
 if(G.stop>0){G.stop-=dt;return}
 G.bt-=dt;G.red-=dt;G.ct-=dt;if(G.ct<=0)G.combo=0;
 pctl(dt,solo||NET.on?C1s:C1);if(!solo)as2(()=>pctl(dt,NET.on?C1s:C2));
 if(solo?G.dn:G.mode==='coop'?G.dn&&G.q.dn:G.dn||G.q.dn){G.winner=G.dn?'PLAYER 2':'PLAYER 1';finish()}
 for(const e of G.en){if(e.dead)continue;if(e.s0>0){e.s0-=dt;continue}e.fl=Math.max(0,e.fl-dt);
  if(e.fz>0){e.fz-=dt;continue}
  if(e.bn>0){e.bn-=dt;e.tk=(e.tk||0)+dt;if(e.tk>.4){e.tk=0;hit(e,5,'#ff8a24')}}
  const q2=G.q,tp=(!solo&&q2&&!q2.dn&&(G.dn||H(q2.p.x-e.x,q2.p.y-e.y)<H(p.x-e.x,p.y-e.y)))?q2.p:p,dx=tp.x-e.x,dy=tp.y-e.y,d=H(dx,dy)||1,sp=e.sp*(e.slow>0?.4:1);e.slow-=dt;
  if(e.k==='shooter'&&d<260){e.x-=dx/d*sp*.6*dt;e.y-=dy/d*sp*.6*dt}else{e.x+=dx/d*sp*dt;e.y+=dy/d*sp*dt}
  e.sh-=dt;if(e.sh<=0){if(e.k==='shooter'){e.sh=2;eb(e,Math.atan2(dy,dx))}else if(e.k==='boss'){e.sh=2.4;const o=R(0,6);for(let i=0;i<14;i++)eb(e,o+i*.449)}else e.sh=9e9}
  if(d<tp.r+e.r){if(tp===p)hurtP(e.dm);else as2(()=>hurtP(e.dm))}}
 for(const s of [...G.sh]){s.x+=s.vx*dt;s.y+=s.vy*dt;s.l-=dt;G.pt.push({x:s.x,y:s.y,vx:R(-20,20),vy:R(-20,20),l:.3,m:.3,c:has('Blue Energy')?'#45b7ff':has('Dark Energy')?'#a77cff':s.col,r:s.r*.5});
  let gone=s.l<=0||s.x<0||s.x>900||s.y<0||s.y>520;
  for(const e of G.en)if(!gone||s.l>0){if(s.hl.includes(e)||e.s0>0||H(e.x-s.x,e.y-s.y)>e.r+s.r)continue;
   if(s.aoe)ring(s.x,s.y,s.aoe,s.dmg,s.col,0,s.o);else hit(e,s.dmg,s.col);if(s.burn)e.bn=3;
   s.hl.push(e);if(s.pierce>0)s.pierce--;else{gone=1;break}}
  if(G.mode==='duel'&&!gone){const t=s.o?G:G.q;if(!s.hl.includes(t)&&!t.dn&&H(t.p.x-s.x,t.p.y-s.y)<t.p.r+s.r){s.hl.push(t);if(s.aoe)ring(s.x,s.y,s.aoe,s.dmg,s.col,0,s.o);else dmgP(t,s.dmg,s.x,s.y,99);if(s.pierce>0)s.pierce--;else gone=1}}
  if(gone)G.sh=G.sh.filter(x=>x!==s)}
 G.eb=G.eb.filter(q=>{q.x+=q.vx*dt;q.y+=q.vy*dt;if(q.x<0||q.x>900||q.y<0||q.y>520)return 0;if(H(q.x-p.x,q.y-p.y)<p.r+q.r&&p.hit<=0){hurtP(q.dm);return 0}const w=G.q;if(!solo&&w&&!w.dn&&H(q.x-w.p.x,q.y-w.p.y)<w.p.r+q.r&&w.p.hit<=0){as2(()=>hurtP(q.dm));return 0}return 1});
 for(const z of G.zn){z.t-=dt;z.tk-=dt;for(const e of G.en){const dx=z.x-e.x,dy=z.y-e.y,d=H(dx,dy)||1;if(d<z.r&&e.s0<=0){if(z.pull){e.x+=dx/d*170*dt;e.y+=dy/d*170*dt}e.slow=.3}}
  if(z.tk<=0){z.tk=.3;for(const e of [...G.en])if(H(z.x-e.x,z.y-e.y)<z.r)hit(e,z.dmg,z.col);if(G.mode==='duel')dmgP(z.o?G:G.q,z.dmg,z.x,z.y,z.r)}}
 G.zn=G.zn.filter(z=>z.t>0);
 for(const q of G.pk){const w=G.q,u=(!solo&&w&&!w.dn&&(G.dn||H(w.p.x-q.x,w.p.y-q.y)<H(p.x-q.x,p.y-q.y)))?w.p:p,d=H(u.x-q.x,u.y-q.y)||1;q.x+=q.vx*dt;q.y+=q.vy*dt;q.vx*=.95;q.vy*=.95;if(d<130){q.x+=(u.x-q.x)/d*420*dt;q.y+=(u.y-q.y)/d*420*dt}
  if(d<u.r+9){q.got=1;const f=()=>{if(q.k==='c')S.coins+=Math.round(2*(1+S.ml*.1));else if(q.k==='h')G.hp=Math.min(G.mhp,G.hp+12);else G.mp=Math.min(G.mmp,G.mp+28);sfx(900,.08,'sine',.03,400)};u===p?f():as2(f)}}
 G.pk=G.pk.filter(q=>!q.got);
 for(const q of G.pt){q.x+=q.vx*dt;q.y+=q.vy*dt;q.vx*=.97;q.vy*=.97;q.l-=dt}G.pt=G.pt.filter(q=>q.l>0);
 for(const o of [...G.rg,...G.bm,...G.tx])o.l!==undefined?(o.l-=dt,o.y-=25*dt):o.t-=dt;for(const o of G.rg)o.r=o.max*(1-Math.max(0,o.t)/(o.max>800?.8:.45));
 G.rg=G.rg.filter(o=>o.t>0);G.bm=G.bm.filter(o=>o.t>0);G.tx=G.tx.filter(o=>o.l>0);
 for(const o of [...G.lt]){o.t-=dt;if(o.t<=0){G.lt=G.lt.filter(x=>x!==o);if(!G.over||!o.x)o.f()}}}
function eb(e,a){G.eb.push({x:e.x,y:e.y,vx:Math.cos(a)*230,vy:Math.sin(a)*230,r:6,dm:Math.round(e.dm*.8)})}

function orb(x,y,r,c,t,sp,n=10){ctx.save();ctx.translate(x,y);ctx.shadowBlur=22;ctx.shadowColor=c;ctx.rotate(t*sp);ctx.beginPath();
 for(let i=0;i<n*2;i++){const a=i*Math.PI/n,q=i%2?r+2:r+8;ctx[i?'lineTo':'moveTo'](Math.cos(a)*q,Math.sin(a)*q)}ctx.closePath();ctx.globalAlpha=.3;ctx.fillStyle=c;ctx.fill();ctx.globalAlpha=1;ctx.strokeStyle=c;ctx.lineWidth=1.4;ctx.stroke();ctx.rotate(-t*sp);
 const g=ctx.createRadialGradient(-r*.3,-r*.3,1,0,0,r);g.addColorStop(0,'#fff');g.addColorStop(.3,c);g.addColorStop(1,'#1a0a14');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.fill();ctx.restore()}
function draw(dt){const c=$('arena');if(!c)return;ctx=c.getContext('2d');const x=ctx,t=T0,pc=E[G.hel||S.el][3],p=G.p;
 x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.shadowBlur=0;x.fillStyle='rgba(7,10,16,.4)';x.fillRect(0,0,900,520);
 G.shake*=Math.pow(.02,dt);x.translate(R(-1,1)*G.shake,R(-1,1)*G.shake);
 x.strokeStyle='#131b2a';x.lineWidth=1;x.beginPath();for(let i=0;i<=900;i+=36){x.moveTo(i,0);x.lineTo(i,520)}for(let i=0;i<=520;i+=36){x.moveTo(0,i);x.lineTo(900,i)}x.stroke();
 x.fillStyle='#7f98c0';for(let i=0;i<40;i++){x.globalAlpha=.12+.1*Math.sin(t*2+i);x.fillRect((i*137.5+t*(4+i%5*3))%900,(i*61)%520,2,2)}x.globalAlpha=1;
 for(const z of G.zn){x.save();x.globalAlpha=.18+.06*Math.sin(t*8);x.fillStyle=z.pull?'#10001f':z.col;x.shadowBlur=30;x.shadowColor=z.col;x.beginPath();x.arc(z.x,z.y,z.r,0,7);x.fill();x.globalAlpha=.8;x.strokeStyle=z.col;x.setLineDash([8,8]);x.lineDashOffset=-t*40;x.stroke();x.restore()}
 for(const o of G.lt)if(o.x){x.strokeStyle=o.col;x.globalAlpha=.5+.3*Math.sin(t*30);x.beginPath();x.arc(o.x,o.y,o.r,0,7);x.stroke();x.globalAlpha=1}
 for(const q of G.pk){orb(q.x,q.y,5,q.k==='c'?'#ffd27c':q.k==='h'?'#69df7b':'#70bdff',t,3,4)}
 for(const e of G.en){x.save();x.globalAlpha=e.s0>0?.3+.3*Math.sin(t*30):1;
  orb(e.x,e.y,e.r,e.fl>0?'#fff':e.fz>0?'#bfefff':e.bn>0?'#ff8a24':e.c,t+e.id,-.8,e.k==='boss'?16:8);x.restore();
  if(e.s0<=0){const w=e.k==='boss'?64:e.r*2+6;x.fillStyle='#18251c';x.fillRect(e.x-w/2,e.y-e.r-16,w,4);x.fillStyle='#69df7b';x.fillRect(e.x-w/2,e.y-e.r-16,w*Math.max(0,e.hp/e.max),4)}}
 for(const q of G.eb)orb(q.x,q.y,q.r,'#ff4f7a',t,6,5);
 x.globalCompositeOperation='lighter';
 for(const o of G.bm){x.save();x.globalAlpha=Math.min(1,o.t*5);x.strokeStyle=o.col;x.shadowBlur=24;x.shadowColor=o.col;x.lineWidth=o.w*Math.min(1,o.t*5)||3;x.lineCap='round';x.beginPath();x.moveTo(o.x1,o.y1);
  if(o.zig){for(let i=1;i<8;i++)x.lineTo(o.x1+(o.x2-o.x1)*i/8+R(-14,14),o.y1+(o.y2-o.y1)*i/8+R(-14,14))}x.lineTo(o.x2,o.y2);x.stroke();x.restore()}
 for(const s of G.sh)orb(s.x,s.y,s.r,s.col,t*6,6,6);
 for(const q of G.pt){x.globalAlpha=Math.max(0,q.l/q.m);x.fillStyle=q.c;x.beginPath();x.arc(q.x,q.y,q.r,0,7);x.fill()}x.globalAlpha=1;
 for(const o of G.rg){x.globalAlpha=Math.max(0,o.t*2);x.strokeStyle=o.col;x.lineWidth=6*Math.max(.2,o.t*2);x.shadowBlur=20;x.shadowColor=o.col;x.beginPath();x.arc(o.x,o.y,o.r,0,7);x.stroke()}
 x.globalCompositeOperation='source-over';x.globalAlpha=1;x.shadowBlur=0;
 x.save();x.globalAlpha=p.hit>0&&!p.dash?.4+.4*Math.sin(t*40):1;
 for(const n of S.inv)if(AU[n]){x.strokeStyle=AU[n];x.globalAlpha*=.5;x.lineWidth=2;x.beginPath();x.arc(p.x,p.y,34+3*Math.sin(t*4),0,7);x.stroke();for(let i=0;i<4;i++){const a=t*2+i*1.57;x.fillStyle=AU[n];x.fillRect(p.x+Math.cos(a)*40,p.y+Math.sin(a)*40,4,4)}x.globalAlpha=1}
 if(has('Energy Halo')||has('Blue Flame Crown')){x.strokeStyle=has('Energy Halo')?'#fff1a0':'#45b7ff';x.lineWidth=2;x.beginPath();x.ellipse(p.x,p.y-27,13,4,0,0,7);x.stroke()}
 if(!G.dn)orb(p.x,p.y,p.r,pc,t,1.4,16);x.restore();
 if(G.mode!=='solo'){const q=G.q;x.font='10px Consolas';x.textAlign='center';x.fillStyle='#fff';if(!G.dn)x.fillText('P1',p.x,p.y-30);if(!q.dn){x.save();x.globalAlpha=q.p.hit>0&&!q.p.dash?.4+.4*Math.sin(t*40):1;orb(q.p.x,q.p.y,q.p.r,E[q.el][3],t,1.4,16);x.restore();x.fillText('P2',q.p.x,q.p.y-30)}
  x.fillStyle='#233';x.fillRect(700,14,180,7);x.fillStyle='#ff5c67';x.fillRect(700,14,180*q.hp/q.mhp,7);x.fillStyle='#233';x.fillRect(700,24,180,5);x.fillStyle=E[q.el][3];x.fillRect(700,24,180*q.mp/q.mmp,5);x.textAlign='right';x.fillText('PLAYER 2',880,42);x.textAlign='left'}
 x.strokeStyle=pc;x.globalAlpha=.5;x.lineWidth=1.5;x.beginPath();x.moveTo(p.x+Math.cos(G.aim)*26,p.y+Math.sin(G.aim)*26);x.lineTo(p.x+Math.cos(G.aim)*40,p.y+Math.sin(G.aim)*40);x.stroke();
 if(G.mon){x.beginPath();x.arc(G.mx,G.my,9,0,7);x.stroke()}x.globalAlpha=1;
 x.textAlign='center';for(const o of G.tx){x.globalAlpha=Math.min(1,o.l*2);x.fillStyle=o.c;x.font=`bold ${o.z}px Consolas`;x.fillText(o.s,o.x,o.y)}x.globalAlpha=1;
 x.textAlign='left';x.font='bold 14px Consolas';x.fillStyle='#e8eaf0';x.fillText('SCORE '+G.score,12,24);
 if(G.combo>1){x.fillStyle='#ffd27c';x.font=`bold ${16+Math.min(G.combo,20)}px Consolas`;x.fillText('x'+G.combo+' COMBO',12,48);x.fillRect(12,54,90*Math.max(0,G.ct/2.5),3)}
 const cd=E[S.el][5];x.fillStyle='#233';x.fillRect(12,498,100,5);x.fillStyle=pc;x.fillRect(12,498,100*(1-Math.max(0,G.cd)/cd),5);x.fillStyle='#fff';x.fillRect(120,498,60*(1-Math.max(0,p.dcd)/1.1),5);
 if(G.bt>0){x.textAlign='center';x.globalAlpha=Math.min(1,G.bt);x.fillStyle=G.ban[0]==='⚠'?'#cc75ff':'#ffd27c';x.font='bold 40px Consolas';x.shadowBlur=20;x.shadowColor=x.fillStyle;x.fillText(G.ban,450,150-(2-Math.min(2,G.bt))*8);x.shadowBlur=0;x.globalAlpha=1}
 if(G.red>0||G.hp<30){const g=x.createRadialGradient(450,260,200,450,260,560);g.addColorStop(0,'#f000');g.addColorStop(1,'rgba(255,30,60,'+Math.max(G.red,G.hp<30?.25+.15*Math.sin(t*6):0)+')');x.fillStyle=g;x.fillRect(0,0,900,520)}}

let last=performance.now();
function frame(now){const dt=Math.min(.035,(now-last)/1000);last=now;T0+=dt;
 if(S.page==='battle'&&G&&G.en&&$('arena')){if(!G.over&&NET.role!=='c')update(dt);draw(dt);const M=NET.role==='c'?G.q:G;
  $('wt').textContent=G.mode==='duel'?'DUEL':`WAVE ${G.w} / ${G.L===1/0?'∞':G.L}`;$('ht').textContent=`HP ${Math.ceil(M.hp)} / ${M.mhp}`;$('hf').style.width=M.hp/M.mhp*100+'%';
  $('mt2').textContent=`MANA ${Math.ceil(M.mp)} / ${M.mmp}`;$('mf').style.width=M.mp/M.mmp*100+'%';$('am').textContent=G.en.length?G.en.length+' REMAINING':''}
 requestAnimationFrame(frame)}
requestAnimationFrame(frame);

app.addEventListener('click',ev=>{const t=ev.target.closest('[data-a]');if(!t)return;const a=t.dataset.a,n=t.dataset.n;
 if(['Easy','Normal','Hard','Endless'].includes(a))return start(a);
 if(a==='pick'||a==='menu')S.mm=0;if(a==='menu')netStop();if(['menu','diff','pick','battle'].includes(a))return page(a);
 if(a==='store'){S.cat='Accessories';return page('store')}
 if(a==='soon')return toast('Online modes need a multiplayer server');
 if(a==='cat'){S.cat=n;return store()}
 if(a==='el'){S.el=n;save();toast(n+' selected');return page(S.mm?'pick':G&&!G.over?'battle':'menu')}
 if(a==='el2'){S.el2=n;return page('pick')}
 if(a==='coop'||a==='duel'){S.mm=a;return page('pick')}
 if(a==='go')return start(S.mm==='duel'?'Endless':'Normal',S.mm);
 if(a==='online')return page('online');if(a==='host')return netHost(n);
 if(a==='find'){NET.ft=0;return netFind(0)}
 if(a==='join'){const c=(($('jc')||{}).value||'').trim().toUpperCase();return c.length<5?toast('Enter the 5-character code'):netJoin(c)}
 if(a==='rematch')return startNet();
 if(NET.role==='c'&&['m1','skill','dash'].includes(a)){if(a==='skill')ns({t:'c'});return}if(a==='m1'){if(G.m1<=0)m1();return}if(a==='skill')return cast();if(a==='dash')return dash();
 if(a==='buy'){const[nm,p]=n.split('|');if(has(nm))return toast('Already owned');if(S.coins<+p)return toast('Not enough ECoins');S.coins-=p;S.inv.push(nm);save();toast(nm+' purchased');return store()}
 if(a==='up'){const k=n==='damage'?'dl':'ml',l=S[k],p=(n==='damage'?100:150)*(l+1);if(l>=5)return toast('Max level');if(S.coins<p)return toast('Not enough ECoins');S.coins-=p;S[k]++;save();toast('Upgraded');return store()}
 if(a==='chest'){const[p,w,d]=CH[n];if(S[w]<p)return toast('Not enough '+w);S[w]-=p;const g=d[R(0,d.length)|0];if(S.un.includes(g))toast(g+' duplicate · +'+(w==='gems'?'5':'30')+' ECoins'),S.coins+=w==='gems'?5:30;else{S.un.push(g);toast('NEW ELEMENT · '+g+'!')}save();store()}});
document.addEventListener('keydown',e=>{const k=e.key.toLowerCase();if(['arrowup','arrowdown','arrowleft','arrowright',' ','/'].includes(k))e.preventDefault();S.keys[k]=true;if(e.repeat||!G)return;
 if(k===' ')NET.role==='c'?ns({t:'c'}):cast();if(k==='.'&&G.mode!=='solo'&&!NET.on&&S.page==='battle')as2(cast);if(k==='escape'&&S.page==='battle'){netStop();page('menu')}});
document.addEventListener('keyup',e=>S.keys[e.key.toLowerCase()]=false);
document.addEventListener('pointerdown',e=>{const h=e.target.closest('[data-h]');if(h){e.preventDefault();S.keys[h.dataset.h]=true}});
document.addEventListener('pointerup',()=>['arrowup','arrowdown','arrowleft','arrowright'].forEach(k=>S.keys[k]=false));
page('menu');
})();
</script></body></html>'''

components.html(APP, height=900, scrolling=False)
"""Adds XP, levels and 3-card level-up upgrades (Common -> Mythic) to ELEMENTAL BATTLE.

Usage:  python add_levels.py app.py      ->  writes app_leveled.py
Run it:  streamlit run app_leveled.py
"""
import sys, pathlib

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "app.py")
out = src.with_name(src.stem + "_leveled.py")
code = src.read_text(encoding="utf-8")

P = []  # (old, new) pairs, each old must match exactly once

# ---------- CSS ----------
P.append((r""".card.wide{grid-column:1/-1}""", r""".card.wide{grid-column:1/-1}
#lvl{position:absolute;inset:0;background:rgba(5,8,14,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;z-index:5;animation:pop .25s}
.lt{font:700 28px Consolas;letter-spacing:8px;color:#ffe56b;text-shadow:0 0 16px #ffb84a}.ls{color:#8d99b0;font-size:11px}
.lrow{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}
.lc{position:relative;width:190px;min-height:170px;padding:14px;text-align:center;background:linear-gradient(160deg,#16203a,#0b0f1a);border:2px solid var(--c);border-radius:10px;color:#e8eaf0;font:inherit;cursor:pointer;box-shadow:0 0 18px var(--c);transition:.15s;display:flex;flex-direction:column;gap:8px;justify-content:center}
.lc:hover{transform:translateY(-6px) scale(1.04)}.lc em{font-style:normal;font-size:9px;letter-spacing:3px;color:var(--c)}
.lc b{font-size:14px}.lc small{color:#a3aec2;font-size:11px;line-height:1.5}.lc i{position:absolute;top:6px;right:9px;font-style:normal;color:#5d6b84;font-size:10px}
.lc.m{animation:hue 3s linear infinite}@keyframes hue{to{filter:hue-rotate(360deg)}}@keyframes pop{from{opacity:0;transform:scale(.96)}}
@media(max-width:600px){.lc{width:92%;min-height:0;padding:8px;gap:3px}.lt{font-size:18px}#lvl{gap:5px}}"""))

P.append(("'Solo waves, bosses and endless mode'", "'Solo waves, bosses, levels and upgrade cards'"))

# ---------- run state ----------
P.append((r"""hold:0,kills:0,ban:'',bt:0,red:0};""",
 r"""hold:0,kills:0,ban:'',bt:0,red:0,u:{dmg:1,sd:1,spd:1,reg:1,mag:1,cdr:1,cn:1,crit:.15,ms:0,pr:0,ls:0,kx:0,rev:0,st:0,stt:2,dil:0,sg:0,sgt:5,om:0},lv:1,xp:0,xn:45,pend:0,pick:null,cards:[],names:[]};"""))

# ---------- attacks / skills use upgrades ----------
P.append((r"""function m1(){const e=E[S.el];G.m1=.22;proj(G.aim,14+S.dl*5,6,e[3],{spd:720});sfx(500,.07,'square',.015,-200)}""",
 r"""function m1(){const e=E[S.el],u=G.u,d=Math.round((14+S.dl*5)*u.dmg);G.m1=.22;for(let i=0;i<=u.ms;i++)proj(G.aim+(i-u.ms/2)*.16,d,6,e[3],{spd:720,pierce:u.pr});if(u.om)for(let i=0;i<4;i++)proj(G.aim+Math.PI/4+i*Math.PI/2,d*.6|0,5,e[3],{spd:560});sfx(500,.07,'square',.015,-200)}"""))
P.append((r"""if(S.page!=='battle'||G.over||G.dn)return;const[nm,cost,dm,col,ty,cd]=E[S.el],p=G.p,a=G.aim,D=dm+S.dl*8;""",
 r"""if(S.page!=='battle'||G.over||G.dn||G.pick)return;const[nm,cost,dm,col,ty,cd0]=E[S.el],p=G.p,a=G.aim,u=G.u,cd=cd0*u.cdr,D=Math.round((dm+S.dl*8)*u.dmg*u.sd);"""))
P.append((r"""if(!G||G.over||G.dn||G.p.dcd>0)return;""", r"""if(!G||G.over||G.dn||G.pick||G.p.dcd>0)return;"""))
P.append((r"""p.x+=ax/l*235*dt;p.y+=ay/l*235*dt""", r"""p.x+=ax/l*235*G.u.spd*dt;p.y+=ay/l*235*G.u.spd*dt"""))
P.append((r"""G.mp=Math.min(G.mmp,G.mp+4*dt);if(G.dn)return;""", r"""G.mp=Math.min(G.mmp,G.mp+4*G.u.reg*dt);if(G.dn)return;"""))
P.append((r"""const c=Math.random()<.15;""", r"""const c=Math.random()<(G.u?G.u.crit:.15);"""))
P.append((r"""sp=e.sp*(e.slow>0?.4:1);""", r"""sp=e.sp*(e.slow>0?.4:1)*(1-G.u.dil);"""))
P.append((r"""if(d<130){q.x+=""", r"""if(d<130*G.u.mag){q.x+="""))
P.append((r"""Math.round(2*(1+S.ml*.1))""", r"""Math.round(2*(1+S.ml*.1)*G.u.cn)"""))

# ---------- update loop hooks ----------
P.append((r"""if(G.stop>0){G.stop-=dt;return}""", r"""if(G.pick)return;if(G.stop>0){G.stop-=dt;return}"""))
P.append((r"""G.bt-=dt;G.red-=dt;G.ct-=dt;if(G.ct<=0)G.combo=0;""", r"""G.bt-=dt;G.red-=dt;G.ct-=dt;if(G.ct<=0)G.combo=0;perk(dt);"""))
P.append((r"""G.kills++;G.combo++;G.ct=2.5;""", r"""G.kills++;G.combo++;G.ct=2.5;perkKill(e,col);"""))
P.append((r"""sfx(90,.25,'sawtooth',.06,-40);if(G.hp<=0){G.hp=0;G.dn=1}}""",
 r"""sfx(90,.25,'sawtooth',.06,-40);if(G.hp<=0){if(G.u.rev>0){G.u.rev--;G.hp=G.mhp*.6;p.hit=2;G.rg.push({x:p.x,y:p.y,r:0,max:320,col:'#ffb84a',t:.6});toast('Phoenix Heart! Revived')}else{G.hp=0;G.dn=1}}}"""))
P.append((r"""G.over=1;S.best=Math.max(S.best,G.score);save();""",
 r"""G.over=1;G.pick=null;if(G.mode!=='duel'&&!NET.on)S.coins+=(G.lv||1)*5;S.best=Math.max(S.best,G.score);save();"""))

# ---------- UI / HUD ----------
P.append((r"""draw(dt);const M=""", r"""draw(dt);if(G.pick&&!G.over&&!$('lvl'))showCards();const M="""))
P.append(("`WAVE ${G.w} / ${G.L===1/0?'∞':G.L}`", "`WAVE ${G.w} / ${G.L===1/0?'∞':G.L}`+(G.lv?` · LV ${G.lv}`:'')"))
P.append((r"""<br>Wave ${G.w} · Kills ${G.kills}</p>""", r"""<br>Wave ${G.w} · Kills ${G.kills} · Level ${G.lv||1}</p>"""))
P.append((r"""const cd=E[S.el][5];""", r"""const cd=E[S.el][5]*(G.u?G.u.cdr:1);"""))
P.append((r"""x.fillText('SCORE '+G.score,12,24);""",
 r"""x.fillText('SCORE '+G.score,12,24);if(G.lv){x.fillStyle='#233';x.fillRect(0,515,900,5);x.fillStyle='#ffd27c';x.fillRect(0,515,900*Math.min(1,G.xp/G.xn),5);G.cards.forEach((c,i)=>{x.fillStyle=c;x.fillRect(886-i*9,500,7,7)})}"""))
P.append((r"""if(['Easy','Normal','Hard','Endless'].includes(a))return start(a);""",
 r"""if(a==='card')return pickCard(+n);if(['Easy','Normal','Hard','Endless'].includes(a))return start(a);"""))
P.append((r"""if(k===' ')NET.role==='c'?ns({t:'c'}):cast();""",
 r"""if(G.pick&&'123'.includes(k)&&+k)return pickCard(+k-1);if(k===' ')NET.role==='c'?ns({t:'c'}):cast();"""))

# ---------- the level + card system ----------
P.append((r"""function eb(e,a){""", r"""const RC=[['COMMON','#b9c2d0',60,0],['RARE','#4aa8ff',26,.45],['EPIC','#b36bff',10,.4],['LEGENDARY','#ffb84a',3.5,.3],['MYTHIC','#ff4fa0',.6,.15]];
const CD=[
['🗡️ Sharpened Focus',0,'+15% damage',g=>g.u.dmg*=1.15],
['👟 Swift Boots',0,'+12% move speed',g=>g.u.spd*=1.12],
['❤️ Iron Body',0,'+25 max HP and heal 25',g=>{g.mhp+=25;g.hp=Math.min(g.mhp,g.hp+25)}],
['💧 Mana Spring',0,'+35% mana regeneration',g=>g.u.reg*=1.35],
['🧲 Magnet Field',0,'+50% pickup range',g=>g.u.mag*=1.5],
['🪙 Coin Purse',0,'+30% coins from pickups',g=>g.u.cn*=1.3],
['✨ Twin Shot',1,'Attacks fire +1 projectile',g=>g.u.ms++],
['⏳ Arcane Haste',1,'Skill cooldowns -15%',g=>g.u.cdr*=.85],
['🎯 Lucky Strike',1,'+12% critical chance',g=>g.u.crit+=.12],
['🩸 Vampiric Touch',1,'Heal 2 HP per kill',g=>g.u.ls+=2],
['🔷 Deep Reservoir',1,'+50 max mana and refill',g=>{g.mmp+=50;g.mp=g.mmp}],
['💥 Chain Reaction',2,'Enemies explode on death',g=>g.u.kx++],
['🔱 Piercing Orbs',2,'Attacks pierce +2 enemies',g=>g.u.pr+=2],
['⚡ Overcharge',2,'+35% skill damage',g=>g.u.sd*=1.35],
['🛡️ Second Wind',2,'Full heal and +40 max HP',g=>{g.mhp+=40;g.hp=g.mhp}],
['🔥 Phoenix Heart',3,'Revive once with 60% HP',g=>g.u.rev++],
['🌩️ Storm Core',3,'Auto-lightning strikes nearby foes',g=>g.u.st++],
['🕰️ Time Dilation',3,'Enemies move 20% slower',g=>g.u.dil=Math.min(.6,g.u.dil+.2)],
['💎 Glass Cannon',3,'+80% damage, -30% max HP',g=>{g.u.dmg*=1.8;g.mhp=Math.round(g.mhp*.7);g.hp=Math.min(g.hp,g.mhp)}],
['👑 Elemental Ascension',4,'+60% damage, +25% speed, -30% cooldowns, +50 max HP',g=>{const u=g.u;u.dmg*=1.6;u.spd*=1.25;u.cdr*=.7;g.mhp+=50;g.hp=g.mhp}],
['🕳️ Singularity',4,'A black hole pulls and crushes enemies every 6s',g=>g.u.sg++],
['🌌 Omni Nova',4,'Attacks fire 4 extra orbs, +30% damage',g=>{g.u.om=1;g.u.dmg*=1.3}]];
function drawCards(){const w=RC.map((r,i)=>i?r[2]+G.lv*r[3]:Math.max(18,r[2]-G.lv*1.6)),out=[];
 for(let s=0;s<3;s++){let t=R(0,w.reduce((a,b)=>a+b)),i=0;for(;i<4;i++){if(t<w[i])break;t-=w[i]}
  if(s===0&&G.lv%5===0)i=Math.max(i,3);
  let pool=[];for(let k=i;k>=0&&!pool.length;k--)pool=CD.filter(c=>c[1]===k&&!out.includes(c)&&!(k===4&&G.names.includes(c[0])));
  out.push(pool[R(0,pool.length)|0])}return out}
function openPick(){G.pick=drawCards();sfx(660,.4,'triangle',.05,500)}
function xp(n){if(!G.u||G.mode==='duel'||NET.on)return;G.xp+=n;
 while(G.xp>=G.xn){G.xp-=G.xn;G.lv++;G.xn=Math.round(G.xn*1.2+15);G.pend++;txt(G.p.x,G.p.y-34,'LEVEL UP!','#ffe56b',20)}
 if(G.pend&&!G.pick&&!G.over){G.pend--;openPick()}}
function perkKill(e,col){const u=G.u;xp(Math.round(6+e.max*.14));if(u.ls)G.hp=Math.min(G.mhp,G.hp+u.ls);if(u.kx)ring(e.x,e.y,85,Math.round(22*u.kx*u.dmg),col)}
function perk(dt){const u=G.u,p=G.p;if(G.dn)return;
 if(u.st){u.stt-=dt;if(u.stt<=0){u.stt=2.2/u.st;const t=near(p,520);if(t){beam(p.x,p.y,t.x,t.y,'#ffe56b',3,0,1);hit(t,Math.round(32*u.dmg),'#ffe56b')}}}
 if(u.sg){u.sgt-=dt;if(u.sgt<=0){u.sgt=6;const t=near(p,1e9);if(t)G.zn.push({x:t.x,y:t.y,r:190,t:3.2,col:'#a48aff',dmg:Math.round(24*u.dmg),pull:1,tk:0,o:0})}}}
function showCards(){const a=$('aw');if(!a||!G.pick)return;const d=document.createElement('div');d.id='lvl';
 d.innerHTML=`<div class="lt">LEVEL ${G.lv}</div><div class="ls">Choose an upgrade · press 1, 2 or 3${G.pend?' · '+G.pend+' more waiting':''}</div><div class="lrow">${G.pick.map((c,i)=>`<button class="lc${c[1]===4?' m':''}" style="--c:${RC[c[1]][1]}" data-a="card" data-n="${i}"><em>${RC[c[1]][0]}</em><b>${c[0]}</b><small>${c[2]}</small><i>${i+1}</i></button>`).join('')}</div>`;a.appendChild(d)}
function pickCard(i){const c=G.pick&&G.pick[i];if(!c)return;c[3](G);G.cards.push(RC[c[1]][1]);G.names.push(c[0]);G.pick=null;const o=$('lvl');if(o)o.remove();
 toast(c[0]+' · '+RC[c[1]][0]);sfx(880,.2,'sine',.05,400);G.rg.push({x:G.p.x,y:G.p.y,r:0,max:160,col:RC[c[1]][1],t:.45});
 if(G.pend>0&&!G.over){G.pend--;openPick()}}
function eb(e,a){"""))

for old, new in P:
    n = code.count(old)
    if n != 1:
        sys.exit(f"Patch failed: expected 1 match, found {n} for:\n{old[:90]}...")
    code = code.replace(old, new)

out.write_text(code, encoding="utf-8")
print(f"OK - {len(P)} patches applied -> {out}\nRun: streamlit run {out.name}")
