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
#lvl{position:absolute;inset:0;background:rgba(5,8,14,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;z-index:5;animation:pop .25s}
.lt{font:700 28px Consolas;letter-spacing:8px;color:#ffe56b;text-shadow:0 0 16px #ffb84a}.ls{color:#8d99b0;font-size:11px}
.lrow{display:flex;gap:12px;flex-wrap:wrap;justify-content:center}
.lc{position:relative;width:190px;min-height:170px;padding:14px;text-align:center;background:linear-gradient(160deg,#16203a,#0b0f1a);border:2px solid var(--c);border-radius:10px;color:#e8eaf0;font:inherit;cursor:pointer;box-shadow:0 0 18px var(--c);transition:.15s;display:flex;flex-direction:column;gap:8px;justify-content:center}
.lc:hover{transform:translateY(-6px) scale(1.04)}.lc em{font-style:normal;font-size:9px;letter-spacing:3px;color:var(--c)}
.lc b{font-size:14px}.lc small{color:#a3aec2;font-size:11px;line-height:1.5}.lc i{position:absolute;top:6px;right:9px;font-style:normal;color:#5d6b84;font-size:10px}
.lc.m{animation:hue 3s linear infinite}@keyframes hue{to{filter:hue-rotate(360deg)}}@keyframes pop{from{opacity:0;transform:scale(.96)}}
.code{text-align:center;font:700 34px Consolas;letter-spacing:10px;color:#ffe56b;margin:8px 0 14px;text-shadow:0 0 14px #ffb84a88;user-select:all}
.inp{width:100%;padding:12px;background:#0d1320;border:1px solid #58647a;color:#fff;font:16px Consolas;text-align:center;letter-spacing:6px;text-transform:uppercase;border-radius:3px}
@media(max-width:600px){.cards{grid-template-columns:1fr}}
@media(max-width:600px){.pad{display:grid}.hint{display:none}.brand{font-size:17px}.lc{width:92%;min-height:0;padding:8px;gap:3px}.lt{font-size:18px}#lvl{gap:5px}}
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
app.innerHTML=`<section class="menu"><div class="chips"><span class="chip gt">◈ ${S.coins}</span><span class="chip mt">◆ ${S.gems}</span><span class="chip">Best ${S.best}</span></div><div class="orbs">${Object.keys(E).map(k=>`<i style="--c:${E[k][3]};opacity:${S.un.includes(k)?1:.22}" title="${k}"></i>`).join('')}</div><p class="sub">${S.un.length} of ${Object.keys(E).length} elements unlocked</p><div class="cards">${cd('SURVIVE','Solo waves, bosses, levels and upgrade cards','diff','#55bf7b','wide')}${cd('1V1 ONLINE','Find an opponent over the internet, or play a friend with a room code','online','#55d6ff','wide')}${cd('LOCAL CO-OP','Two players, one keyboard','coop','#4a9ce0')}${cd('LOCAL DUEL','1v1, last mage standing','duel','#ff5c67')}${cd('STORE','Chests, upgrades, cosmetics','store','#d7a64b')}${cd('ELEMENTS','Pick your power','pick','#9a78dc')}</div></section>`},
diff:()=>P('SELECT DIFFICULTY',b('EASY · 20 WAVES','Easy','green')+b('NORMAL · 30 WAVES','Normal','gold')+b('HARD · 50 WAVES','Hard','red')+b('ENDLESS','Endless','purple')+b('BACK','menu')),
store,pick,online,battle:renderBattle,
result:()=>P(G.mode==='duel'?G.winner+' WINS':G.won?'VICTORY':'GAME OVER',`<p class="sub">Score ${G.score} · Best ${S.best}<br>Wave ${G.w} · Kills ${G.kills} · Level ${G.lv||1}</p>${NET.on?(NET.role==='h'?b('REMATCH','rematch','green'):'<p class="sub">Waiting for the host…</p>'):b('PLAY AGAIN','diff','green')}${b('MAIN MENU','menu')}`)}[p])()}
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
 en:[],sh:[],eb:[],pk:[],pt:[],zn:[],bm:[],rg:[],lt:[],tx:[],score:0,combo:0,ct:0,shake:0,stop:0,cd:0,m1:0,aim:0,over:0,won:0,end:0,mx:450,my:260,mon:0,hold:0,kills:0,ban:'',bt:0,red:0,u:{dmg:1,sd:1,spd:1,reg:1,mag:1,cdr:1,cn:1,crit:.15,ms:0,pr:0,ls:0,kx:0,rev:0,st:0,stt:2,dil:0,sg:0,sgt:5,om:0},lv:1,xp:0,xn:45,pend:0,pick:null,cards:[],names:[]};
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
function hit(e,d,col){if(e.s0>0||e.dead)return;const c=Math.random()<(G.u?G.u.crit:.15);d=Math.round(d*(c?2:1));e.hp-=d;e.fl=.1;txt(e.x,e.y-e.r,d+(c?'!':''),c?'#ffe56b':'#fff',c?18:12);burst(e.x,e.y,col,c?10:4);sfx(c?520:260,.06,'triangle',.03);if(c)G.stop=.04;if(e.hp<=0)kill(e,col)}
function kill(e,col){e.dead=1;G.en=G.en.filter(x=>x!==e);G.kills++;G.combo++;G.ct=2.5;perkKill(e,col);G.score+=Math.round(e.max*(1+G.combo*.1));burst(e.x,e.y,col,28);
 const big=has('Explosion')||has('Lightning Burst');G.rg.push({x:e.x,y:e.y,r:0,max:big?130:e.k==='boss'?220:55,col,t:.45});
 G.shake=Math.max(G.shake,e.k==='boss'?20:4);G.stop=e.k==='boss'?.15:.03;sfx(150,.2,'sawtooth',.05,-90);
 const n=e.k==='boss'?6:1;for(let i=0;i<n;i++){const r=Math.random();if(r<.5||n>1)G.pk.push({x:e.x,y:e.y,k:'c',vx:R(-90,90),vy:R(-90,90)});else if(r<.65)G.pk.push({x:e.x,y:e.y,k:'h',vx:0,vy:0});else if(r<.85)G.pk.push({x:e.x,y:e.y,k:'m',vx:0,vy:0})}
 if(e.k==='boss'){S.gems++;toast('+1 EGem');G.pk.push({x:e.x,y:e.y,k:'h',vx:0,vy:0})}
 if(!G.en.length)clear()}
function clear(){if(G.end||G.over)return;G.end=1;
 if(G.d==='Endless'){S.coins+=Math.round(10*(1+S.ml*.1));S.gems++}
 else if(G.w>=G.L){const r={Easy:[200,0],Normal:[500,0],Hard:[1000,10]}[G.d];S.coins+=Math.round(r[0]*(1+S.ml*.1));S.gems+=r[1];G.won=1;return finish()}
 G.ban='WAVE CLEARED';G.bt=1.2;G.lt.push({t:1.4,f:()=>{G.w++;G.mp=Math.min(G.mmp,G.mp+30);G.hp=Math.min(G.mhp,G.hp+8);wave()}})}
function finish(){G.over=1;G.pick=null;if(G.mode!=='duel'&&!NET.on)S.coins+=(G.lv||1)*5;S.best=Math.max(S.best,G.score);save();setTimeout(()=>page('result'),G.won?900:800)}
function hurtP(d){const p=G.p;if(p.hit>0||G.over)return;G.hp-=d;p.hit=.7;G.shake=12;G.red=.5;G.combo=0;burst(p.x,p.y,'#ff5668',12);sfx(90,.25,'sawtooth',.06,-40);if(G.hp<=0){if(G.u.rev>0){G.u.rev--;G.hp=G.mhp*.6;p.hit=2;G.rg.push({x:p.x,y:p.y,r:0,max:320,col:'#ffb84a',t:.6});toast('Phoenix Heart! Revived')}else{G.hp=0;G.dn=1}}}
function proj(a,dmg,r,col,o={}){const s=o.spd||600;G.sh.push({x:G.p.x,y:G.p.y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,dmg,r,col,l:1.3,pierce:o.pierce||0,aoe:o.aoe||0,burn:o.burn,hl:[],o:G.isq|0})}
const tgt=o=>o?(G.isq?G.sv:G):G.q;
function dmgP(t,d,x,y,r){if(t.dn||t.p.hit>0||H(t.p.x-x,t.p.y-y)>r+t.p.r)return 0;t.hp-=d;t.p.hit=.5;burst(t.p.x,t.p.y,'#ff5668',10);sfx(110,.2,'sawtooth',.05,-50);G.shake=Math.max(G.shake,6);if(t.hp<=0){t.hp=0;t.dn=1}return 1}
function ring(x,y,r,D,col,fx,o=G.isq|0){G.rg.push({x,y,r:0,max:r,col,t:.45});for(const e of [...G.en])if(H(e.x-x,e.y-y)<r+e.r){hit(e,D,col);if(fx==='slow')e.slow=2.5;if(fx==='heal')G.hp=Math.min(G.mhp,G.hp+4)}if(G.mode==='duel'&&D)dmgP(tgt(o),D,x,y,r)}
function beam(x1,y1,x2,y2,col,w,D,zig){G.bm.push({x1,y1,x2,y2,col,w,t:.25,zig});if(!D)return;const l=(x2-x1)**2+(y2-y1)**2,d=e=>{const u=Math.max(0,Math.min(1,((e.x-x1)*(x2-x1)+(e.y-y1)*(y2-y1))/l));return H(e.x-x1-u*(x2-x1),e.y-y1-u*(y2-y1))};
 for(const e of [...G.en])if(d(e)<w+e.r)hit(e,D,col);if(G.mode==='duel'){const t=tgt(G.isq|0);if(d(t.p)<w+t.p.r)dmgP(t,D,t.p.x,t.p.y,99)}}
