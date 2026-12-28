"""Playable original top-down browser prototype template for generated ASTRALIS worlds."""
HTML = """<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ASTRALIS — Dark Realm Prototype</title>
<style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#070a12;color:#e8efff;font:14px system-ui}header{padding:12px 18px;border-bottom:1px solid #26314a;display:flex;justify-content:space-between;gap:12px;align-items:center}main{display:grid;grid-template-columns:1fr 280px;gap:12px;padding:12px;max-width:1500px;margin:auto}canvas{width:100%;height:auto;aspect-ratio:16/9;background:#101827;border:1px solid #34415e;border-radius:12px;display:block}.panel{background:#10182a;border:1px solid #293754;border-radius:12px;padding:14px;margin-bottom:12px}.muted{color:#9baac4;font-size:12px}.bar{height:8px;background:#293754;border-radius:8px;overflow:hidden}.bar i{display:block;height:100%;width:100%;background:#79d8d0}.controls{line-height:1.9}.tag{color:#8ce4df}.feed{font-size:12px;max-height:160px;overflow:auto;line-height:1.6}@media(max-width:850px){main{grid-template-columns:1fr}aside{display:grid;grid-template-columns:1fr 1fr;gap:10px}aside .panel{margin:0}}
</style></head><body>
<header><b>✧ ASTRALIS / DARK REALM — PLAYABLE PROTOTYPE</b><span class="muted" id="district">Loading generated world…</span></header>
<main><section><canvas id="game" width="1280" height="720" aria-label="Top-down fictional city game"></canvas><p class="muted">WASD / Pfeiltasten: bewegen · E: mit NPC interagieren · Leertaste: Impuls auslösen · R: neue Ereignisvariante</p></section>
<aside><div class="panel"><b>Überleben</b><p class="muted">Stabilität</p><div class="bar"><i id="health"></i></div><p class="muted" id="objective">Finde einen sicheren Weg durch den Bezirk.</p></div>
<div class="panel"><b>Begegnung</b><p id="boss">Kein Verfolger in Sicht.</p><p class="muted" id="bossstate">Die Begegnungs-KI reagiert auf deine Bewegungsmuster.</p></div>
<div class="panel"><b>Lokale Kontakte</b><p id="npc">Keine Interaktion.</p><p class="muted" id="npcstate">Nähe dich einem Charakter und drücke E.</p></div>
<div class="panel"><b>Welt-Ereignisse</b><div class="feed" id="feed">Die Stadt erwacht…</div></div>
<div class="panel controls"><b>Steuerung</b><div>Bewegen: <span class="tag">W A S D</span></div><div>Interagieren: <span class="tag">E</span></div><div>Impuls: <span class="tag">SPACE</span></div><div>Ereignis: <span class="tag">R</span></div></div></aside></main>
<script src="game.js"></script></body></html>"""
JS = r"""
const canvas=document.getElementById('game'),ctx=canvas.getContext('2d');
const W=canvas.width,H=canvas.height,keys=new Set(),player={x:W/2,y:H/2,r:13,speed:3.1,stability:100};
let world=null,npcs=[],boss=null,eventIndex=0,lastEvent=0,frame=0,lastMove={x:0,y:0},pulse=0,feed=[];
const $=id=>document.getElementById(id);
function log(s){feed.unshift(s);feed=feed.slice(0,8);$('feed').innerHTML=feed.map(x=>'• '+x).join('<br>')}
function pick(a){return a[Math.floor(Math.random()*a.length)]}
async function loadWorld(){try{world=await (await fetch('world/astralis_world.json')).json();npcs=world.characters.npcs.slice(0,12).map((p,i)=>({...p,x:120+(i%4)*280,y:130+Math.floor(i/4)*210,state:'idle',trust:p.relationship.trust}));boss={...world.characters.pursuer_bosses[0],x:100,y:100,active:false,phase:0};$('district').textContent=world.world.districts[0].name;log('Welt geladen: '+world.world.districts.length+' Bezirke, '+npcs.length+' sichtbare Kontakte.')}catch(e){log('Weltdatei nicht gefunden – Prototyp läuft mit Standarddaten.');world={world:{districts:[{name:'Eclipse Ward'}]},characters:{pursuer_bosses:[{title:'The Hollow Warden',encounter_phases:[{name:'Omen',behavior:'observes'},{name:'Pursuit',behavior:'closes distance'},{name:'Reckoning',behavior:'guards the arena'}]}]},narrative:{quests:[]}};boss={...world.characters.pursuer_bosses[0],x:100,y:100,active:false,phase:0}}}
function drawCity(){ctx.fillStyle='#0b1321';ctx.fillRect(0,0,W,H);ctx.strokeStyle='#1a2a3e';ctx.lineWidth=2;for(let x=30;x<W;x+=80){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke()}for(let y=30;y<H;y+=80){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}
for(let i=0;i<34;i++){let x=(i*173)%W,y=(i*97)%H;ctx.fillStyle=i%3?'#17283a':'#20283d';ctx.fillRect(x,y,48+(i%4)*10,34+(i%3)*12);ctx.strokeStyle='#34415b';ctx.strokeRect(x,y,48+(i%4)*10,34+(i%3)*12)}
ctx.strokeStyle='#4b6275';ctx.setLineDash([8,12]);ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(0,H*.52);ctx.lineTo(W,H*.52);ctx.moveTo(W*.52,0);ctx.lineTo(W*.52,H);ctx.stroke();ctx.setLineDash([])}
function actor(x,y,color,label,r=10){ctx.fillStyle=color;ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fill();ctx.strokeStyle='#e7f2ff';ctx.globalAlpha=.6;ctx.stroke();ctx.globalAlpha=1;ctx.fillStyle='#dce8f8';ctx.font='12px system-ui';ctx.fillText(label,x+14,y-10)}
function update(){let dx=0,dy=0;if(keys.has('w')||keys.has('arrowup'))dy--;if(keys.has('s')||keys.has('arrowdown'))dy++;if(keys.has('a')||keys.has('arrowleft'))dx--;if(keys.has('d')||keys.has('arrowright'))dx++;if(dx||dy){let n=Math.hypot(dx,dy);dx/=n;dy/=n;player.x=Math.max(18,Math.min(W-18,player.x+dx*player.speed));player.y=Math.max(18,Math.min(H-18,player.y+dy*player.speed));lastMove={x:dx,y:dy}}
npcs.forEach(n=>{let d=Math.hypot(player.x-n.x,player.y-n.y);n.state=d<90?'observe':'idle';if(d<90)n.x+=(Math.random()-.5)*.4});
if(boss&&boss.active){let d=Math.hypot(player.x-boss.x,player.y-boss.y);let speed=boss.phase===0?0.65:boss.phase===1?1.05:1.25;if(d>24){boss.x+=(player.x-boss.x)/Math.max(d,1)*speed;boss.y+=(player.y-boss.y)/Math.max(d,1)*speed}if(d<32){player.stability=Math.max(0,player.stability-.04)}if(frame%900===0&&boss.phase<2){boss.phase++;log(boss.title+' wechselt in Phase '+(boss.phase+1))}}
if(frame-lastEvent>1800){triggerEvent();lastEvent=frame}if(pulse>0)pulse--}
function draw(){drawCity();npcs.forEach(n=>actor(n.x,n.y,n.state==='observe'?'#d8b66c':'#70bdb5',n.name.split(' ')[0],8));if(boss&&boss.active){actor(boss.x,boss.y,'#a875ce',boss.title,18);ctx.strokeStyle='#9e78ce';ctx.beginPath();ctx.arc(boss.x,boss.y,30+Math.sin(frame*.08)*5,0,Math.PI*2);ctx.stroke()}
if(pulse>0){ctx.strokeStyle='#83e5dc';ctx.lineWidth=5;ctx.beginPath();ctx.arc(player.x,player.y,50+(20-pulse)*3,0,Math.PI*2);ctx.stroke()}actor(player.x,player.y,'#7fe3de','YOU',13);
ctx.fillStyle='#dbe7f6';ctx.font='18px system-ui';ctx.fillText(world?.world?.districts?.[Math.min(7,Math.floor(player.x/W*8))]?.name||'Eclipse Ward',24,34);
$('health').style.width=player.stability+'%';if(player.stability<=0){$('objective').textContent='Stabilität erschöpft – Prototyp neu starten.'}}
function triggerEvent(){if(!world)return;const e=pick(world.events||[{type:'Stromausfall'}]);eventIndex++;log('Ereignis: '+(e.type||e.title||'Unbekannt')+' · '+(e.district_id||'Stadt'));if(eventIndex%3===0&&boss){boss.active=true;$('boss').textContent=boss.title;$('bossstate').textContent='Phase: '+(boss.encounter_phases?.[boss.phase]?.name||'Omen')+' · '+(boss.signature_behavior||'reagiert auf Bewegung')}}
function interact(){let n=npcs.sort((a,b)=>Math.hypot(player.x-a.x,player.y-a.y)-Math.hypot(player.x-b.x,player.y-b.y))[0];if(n&&Math.hypot(player.x-n.x,player.y-n.y)<100){n.trust=Math.min(100,n.trust+5);$('npc').textContent=n.name+' · '+n.role;$('npcstate').textContent=n.motivation+' · Vertrauen '+n.trust;log(n.name+' erinnert sich an deine Begegnung.')}else log('Niemand in Reichweite.')}
function usePulse(){pulse=20;log('Resonanzimpuls aktiviert – Gegner werden kurz zurückgedrängt.')}
window.addEventListener('keydown',e=>{let k=e.key.toLowerCase();keys.add(k);if(k==='e')interact();if(k===' ')usePulse();if(k==='r')triggerEvent();if([' ','arrowup','arrowdown','arrowleft','arrowright'].includes(k))e.preventDefault()});
window.addEventListener('keyup',e=>keys.delete(e.key.toLowerCase()));
function loop(){frame++;update();draw();requestAnimationFrame(loop)}
loadWorld().then(loop);
"""
def files():
    return {"index.html":HTML,"game.js":JS}
