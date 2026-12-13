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
