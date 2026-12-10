# ============================================================
#  100 КОМНАТ — Pydroid 3 Edition
#  Привет от Максима!!!!
# ============================================================

import os
import webbrowser
import tempfile

HTML_GAME = r"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<title>100 Комнат</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent;-webkit-user-select:none;user-select:none}
html,body{height:100%;overflow:hidden;background:#0a0a0f;color:#e5e5ee;font-family:-apple-system,Roboto,sans-serif;touch-action:manipulation}
#app{height:100vh;height:100dvh;display:flex;flex-direction:column;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
.screen{flex:1;display:none;flex-direction:column;padding:16px;overflow:hidden;min-height:0}
.screen.active{display:flex}
#start-screen{justify-content:center;align-items:center;text-align:center;gap:16px;background:radial-gradient(circle at 50% 30%,#1a1a2e 0%,#0a0a0f 70%)}
.logo{font-size:clamp(36px,12vw,64px);font-weight:900;color:#00ff99;letter-spacing:2px;text-shadow:0 0 30px rgba(0,255,153,0.5);animation:pulse 2s infinite}
@keyframes pulse{0%,100%{text-shadow:0 0 30px rgba(0,255,153,0.5)}50%{text-shadow:0 0 50px rgba(0,255,153,0.9)}}
.subtitle{font-size:clamp(14px,4.5vw,20px);color:#ffd93d;font-weight:700;letter-spacing:4px;margin-bottom:8px}
.tagline{font-size:clamp(12px,3.5vw,15px);color:#8a8a99;margin-bottom:24px;max-width:340px;line-height:1.5}
.btn{width:100%;max-width:380px;min-height:60px;padding:16px 20px;border:none;border-radius:14px;font-size:clamp(15px,4.5vw,18px);font-weight:800;color:white;cursor:pointer;font-family:inherit;line-height:1.2;transition:transform 0.1s}
.btn:active{transform:scale(0.97);filter:brightness(0.85)}
.btn-primary{background:linear-gradient(135deg,#3366ff,#00aaff);box-shadow:0 6px 24px rgba(51,102,255,0.4)}
.btn-accent{background:linear-gradient(135deg,#00cc77,#00ff99);color:#001a0d;box-shadow:0 6px 24px rgba(0,255,153,0.35)}
.btn-danger{background:linear-gradient(135deg,#cc2244,#ff3366);box-shadow:0 6px 24px rgba(255,51,102,0.4)}
.btn-gold{background:linear-gradient(135deg,#e6b800,#ffd93d);color:#1a1300;box-shadow:0 6px 24px rgba(255,217,61,0.35)}
.btn-purple{background:linear-gradient(135deg,#7c3aed,#a855f7);box-shadow:0 6px 24px rgba(168,85,247,0.4)}
.btn-gray{background:#1f1f2e;border:1px solid #33334a}
.btn-small{min-height:48px;padding:10px 14px;font-size:clamp(12px,3.5vw,14px)}
#game-screen{gap:10px}
.top-bar{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:12px 14px;background:#16161f;border-radius:14px;border:1px solid #22222f;flex-shrink:0}
.room-title{font-size:clamp(18px,5.5vw,24px);font-weight:900;color:#00ff99;line-height:1}
.room-title small{display:block;font-size:clamp(10px,3vw,12px);color:#8a8a99;font-weight:600;margin-top:4px;letter-spacing:1px}
.stats{display:flex;gap:10px;font-weight:700;text-align:right}
.stat-item{display:flex;flex-direction:column;align-items:center}
.stat-val{color:#e5e5ee;font-size:clamp(13px,3.8vw,16px)}
.stat-lbl{color:#8a8a99;font-size:clamp(9px,2.6vw,10px);margin-top:2px}
.hp-wrap{display:flex;align-items:center;gap:10px;padding:0 4px;flex-shrink:0}
.hp-icon{font-size:clamp(18px,5vw,22px)}
.hp-bar{flex:1;height:22px;background:#2a1015;border-radius:11px;overflow:hidden;border:1px solid #3a1520;position:relative}
.hp-fill{height:100%;width:100%;background:linear-gradient(90deg,#ff3366,#ff6644);border-radius:11px;transition:width 0.4s;box-shadow:0 0 12px rgba(255,51,102,0.6)}
.hp-fill.medium{background:linear-gradient(90deg,#ffaa00,#ffd93d)}
.hp-fill.low{background:linear-gradient(90deg,#ff2244,#ff0000);animation:hpPulse 0.8s infinite}
@keyframes hpPulse{0%,100%{opacity:1}50%{opacity:0.65}}
.hp-text{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);font-size:clamp(11px,3vw,13px);font-weight:800;color:white;text-shadow:0 1px 3px black}
.log-box{padding:12px 14px;background:#16161f;border-radius:12px;border-left:3px solid #00ff99;font-size:clamp(12px,3.5vw,14px);line-height:1.5;color:#e5e5ee;min-height:60px;max-height:100px;overflow-y:auto;flex-shrink:0}
.log-box .warn{color:#ff4422;font-weight:700}
.log-box .good{color:#00ff99;font-weight:700}
.log-box .gold{color:#ffd93d;font-weight:700}
.actions{flex:1;overflow-y:auto;display:flex;flex-direction:column;gap:8px;padding:4px 0;-webkit-overflow-scrolling:touch;min-height:0}
.actions::-webkit-scrollbar{width:4px}
.actions::-webkit-scrollbar-thumb{background:#33334a;border-radius:2px}
.bottom-bar{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;flex-shrink:0}
#black-screen{background:#000;justify-content:center;align-items:center;text-align:center;gap:24px}
.black-title{font-size:clamp(28px,9vw,44px);font-weight:900;color:#ff0000;letter-spacing:2px;animation:blinkRed 0.9s infinite;text-shadow:0 0 40px rgba(255,0,0,0.8);line-height:1.3}
@keyframes blinkRed{0%,100%{color:#ff0000;text-shadow:0 0 40px rgba(255,0,0,0.8)}50%{color:#440000;text-shadow:0 0 10px rgba(255,0,0,0.2)}}
.black-sub{font-size:clamp(18px,6vw,28px);font-weight:900;color:#ff3366;letter-spacing:3px;animation:blinkRed 0.9s infinite reverse}
.final-stats{padding:20px;background:#0a0a0a;border:1px solid #330000;border-radius:14px;font-size:clamp(13px,3.8vw,15px);line-height:2;color:#cc8888;max-width:380px;width:100%}
.final-stats b{color:#00ff99}
.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,0.85);display:none;justify-content:center;align-items:center;z-index:1000;padding:20px}
.modal-overlay.active{display:flex}
.modal{background:#16161f;border-radius:18px;padding:20px;width:100%;max-width:440px;max-height:85vh;overflow-y:auto;border:1px solid #2a2a3a}
.modal h2{font-size:clamp(18px,5.5vw,22px);color:#00ff99;margin-bottom:16px;text-align:center}
.modal p,.modal li{font-size:clamp(13px,3.8vw,15px);line-height:1.6;color:#e5e5ee;margin-bottom:10px}
.modal ul{list-style:none;padding-left:0}
.modal li{padding:10px 12px;background:#1f1f2e;border-radius:10px;margin-bottom:8px;display:flex;gap:10px;align-items:flex-start}
.modal .item-icon{font-size:22px;flex-shrink:0}
.modal input{width:100%;padding:14px;font-size:clamp(15px,4.5vw,17px);background:#1f1f2e;border:1px solid #33334a;border-radius:12px;color:#e5e5ee;font-family:inherit;margin-bottom:12px;outline:none}
.modal input:focus{border-color:#00ff99}
.inv-list{display:flex;flex-direction:column;gap:8px;margin-bottom:16px}
.inv-item{padding:12px;background:#1f1f2e;border-radius:10px;display:flex;gap:12px;align-items:center}
.inv-item .icon{font-size:28px}
.inv-item .info{flex:1}
.inv-item .name{font-weight:800;font-size:clamp(13px,3.8vw,15px);margin-bottom:2px}
.inv-item .desc{font-size:clamp(11px,3vw,12px);color:#8a8a99}
.map-grid{display:grid;grid-template-columns:repeat(10,1fr);gap:2px;margin-bottom:16px}
.map-cell{aspect-ratio:1;background:#1f1f2e;border-radius:3px;display:flex;align-items:center;justify-content:center;font-size:clamp(7px,1.8vw,9px);color:#8a8a99;font-weight:700}
.map-cell.visited{background:#2a3a5a;color:#88aaff}
.map-cell.current{background:#00ff99;color:#001a0d;animation:pulseCell 1s infinite}
.map-cell.exit-cell{background:#ff3366;color:white}
@keyframes pulseCell{0%,100%{box-shadow:0 0 0 0 rgba(0,255,153,0.7)}50%{box-shadow:0 0 0 6px rgba(0,255,153,0)}}
.toast{position:fixed;top:calc(20px + env(safe-area-inset-top,0px));left:50%;transform:translateX(-50%);background:#1f1f2e;color:#e5e5ee;padding:12px 20px;border-radius:12px;font-size:clamp(13px,3.8vw,15px);font-weight:700;box-shadow:0 8px 24px rgba(0,0,0,0.6);z-index:2000;animation:toastIn 0.3s ease;border-left:4px solid #00ff99;max-width:90vw}
.toast.danger{border-left-color:#ff4422}
.toast.gold{border-left-color:#ffd93d}
@keyframes toastIn{from{opacity:0;transform:translate(-50%,-20px)}to{opacity:1;transform:translate(-50%,0)}}
@media (orientation:landscape) and (max-height:500px){
.screen{padding:8px}#game-screen{gap:6px}
.log-box{min-height:40px;max-height:60px;padding:8px 12px}
.top-bar{padding:8px 12px}.btn{min-height:48px;padding:10px 16px}
}
</style>
</head>
<body>
<div id="app">
<div id="start-screen" class="screen active">
<div class="logo">100 КОМНАТ</div>
<div class="subtitle">П О Б Е Г</div>
<div class="tagline">Лабиринт из 100 комнат. Враги, сокровища,<br>головоломки. Найди выход.</div>
<button class="btn btn-primary" onclick="Game.start()">🚀 ПОПРОБОВАТЬ СБЕЖАТЬ</button>
<button class="btn btn-accent" id="btn-continue" onclick="Game.load()" style="display:none">💾 ПРОДОЛЖИТЬ</button>
<button class="btn btn-gray btn-small" onclick="UI.showHelp()">📖 КАК ИГРАТЬ</button>
</div>
<div id="game-screen" class="screen">
<div class="top-bar">
<div class="room-title">Комната №<span id="room-num">1</span>
<small>ПОСЕЩЕНО <span id="visited">1</span>/100</small></div>
<div class="stats">
<div class="stat-item"><span class="stat-val" id="stat-atk">1</span><span class="stat-lbl">АТК</span></div>
<div class="stat-item"><span class="stat-val" id="stat-def">0</span><span class="stat-lbl">ЗАЩ</span></div>
<div class="stat-item"><span class="stat-val" id="stat-steps">0</span><span class="stat-lbl">ШАГИ</span></div>
</div>
</div>
<div class="hp-wrap">
<span class="hp-icon">❤️</span>
<div class="hp-bar"><div class="hp-fill" id="hp-fill" style="width:100%"></div>
<div class="hp-text" id="hp-text">100 / 100</div></div>
</div>
<div class="log-box" id="log-box">Пустая комната. Тишина...</div>
<div class="actions" id="actions"></div>
<div class="bottom-bar">
<button class="btn btn-small btn-purple" onclick="UI.showInventory()">🎒<br>Инвентарь</button>
<button class="btn btn-small btn-primary" onclick="UI.showMap()">🗺️<br>Карта</button>
<button class="btn btn-small btn-gray" onclick="Game.save()">💾<br>Сохранить</button>
</div>
</div>
<div id="black-screen" class="screen">
<div class="black-title">СКОРО<br>КОНЕЦ!!!!</div>
<div class="black-sub">ПРИВЕТ ОТ МАКСИМА!!!!</div>
<div class="final-stats" id="final-stats"></div>
<button class="btn btn-danger" onclick="Game.start()">🔁 НАЧАТЬ ЗАНОВО</button>
</div>
</div>
<div class="modal-overlay" id="modal" onclick="if(event.target===this)UI.closeModal()">
<div class="modal" id="modal-content"></div>
</div>
<script>
const ITEMS={
key:{icon:"🔑",name:"Ключ",desc:"Открывает запертые двери"},
lamp:{icon:"🔦",name:"Фонарь",desc:"Освещает тёмные комнаты"},
sword:{icon:"⚔️",name:"Меч",desc:"+2 к атаке"},
shield:{icon:"🛡️",name:"Щит",desc:"+2 к защите"},
potion:{icon:"🧪",name:"Зелье",desc:"Восстанавливает 30 HP"},
map:{icon:"🗺️",name:"Карта",desc:"Показывает путь к выходу"},
medal:{icon:"🏅",name:"Медаль",desc:"Символ победы"}
};
const RIDDLES=[
{q:"Сколько будет 7 × 8?",a:"56"},
{q:"Что тяжелее: 1 кг ваты или 1 кг железа?",a:"одинаково"},
{q:"Сколько комнат в этом лабиринте?",a:"100"},
{q:"Как зовут того, кто оставил привет?",a:"максим"},
{q:"2, 4, 8, 16, ?",a:"32"},
{q:"Сколько ног у паука?",a:"8"},
{q:"5 + 5 × 2 = ?",a:"15"},
{q:"Столица России?",a:"москва"},
{q:"Сколько цветов в радуге?",a:"7"}
];
const SAVE_KEY="escape100_save_v1";
const Game={
rooms:[],current:1,hp:100,maxHp:100,attack:1,defense:0,
inventory:[],visited:new Set(),steps:0,achievements:new Set(),
build(){
this.rooms=[];
for(let i=1;i<=100;i++){this.rooms.push({number:i,exits:[],visited:false,danger:0,item:null,locked:false,riddle:null})}
for(let i=0;i<100;i++){
this.rooms[i].exits.push(this.rooms[(i+1)%100].number);
this.rooms[i].exits.push(this.rooms[(i-1+100)%100].number);
}
for(let k=0;k<60;k++){
const a=Math.floor(Math.random()*100)+1;
const b=Math.floor(Math.random()*100)+1;
if(a!==b&&!this.rooms[a-1].exits.includes(b))this.rooms[a-1].exits.push(b);
}
this.rooms[99].exits.push(0);
this.populate();
},
populate(){
const used=new Set([1,100]);
const pick=(count)=>{
const result=[];
while(result.length<count){
const n=Math.floor(Math.random()*98)+2;
if(!used.has(n)){used.add(n);result.push(n)}
}
return result;
};
for(const i of pick(30))this.rooms[i-1].danger=Math.floor(Math.random()*3)+1;
const itemPool=["key","lamp","sword","shield","potion","potion","key","potion","map"];
for(const i of pick(20))this.rooms[i-1].item=itemPool[Math.floor(Math.random()*itemPool.length)];
for(const i of pick(10))this.rooms[i-1].locked=true;
for(const i of pick(15))this.rooms[i-1].riddle=RIDDLES[Math.floor(Math.random()*RIDDLES.length)];
this.rooms[99].item="medal";
},
reset(){
this.current=1;this.hp=100;this.attack=1;this.defense=0;
this.inventory=[];this.visited=new Set([1]);this.steps=0;
this.achievements=new Set();this.build();
},
has(item){return this.inventory.includes(item)},
addItem(item){
this.inventory.push(item);
if(item==="sword")this.attack+=2;
else if(item==="shield")this.defense+=2;
else if(item==="potion")this.hp=Math.min(this.maxHp,this.hp+30);
},
save(){
const data={
current:this.current,hp:this.hp,attack:this.attack,
defense:this.defense,inventory:this.inventory,visited:[...this.visited],
steps:this.steps,achievements:[...this.achievements],
roomsData:this.rooms.map(r=>({danger:r.danger,item:r.item,locked:r.locked,riddle:r.riddle}))
};
try{localStorage.setItem(SAVE_KEY,JSON.stringify(data));UI.toast("💾 Игра сохранена!","good")}
catch(e){UI.toast("Ошибка сохранения","danger")}
},
load(){
try{
const raw=localStorage.getItem(SAVE_KEY);
if(!raw)return this.start();
const data=JSON.parse(raw);
this.reset();
this.current=data.current;this.hp=data.hp;this.attack=data.attack;
this.defense=data.defense;this.inventory=data.inventory;
this.visited=new Set(data.visited);this.steps=data.steps;
this.achievements=new Set(data.achievements);
if(data.roomsData)data.roomsData.forEach((rd,i)=>{
this.rooms[i].danger=rd.danger;this.rooms[i].item=rd.item;
this.rooms[i].locked=rd.locked;this.rooms[i].riddle=rd.riddle;
});
UI.showScreen("game-screen");UI.refresh();
}catch(e){this.start()}
},
hasSave(){return!!localStorage.getItem(SAVE_KEY)},
start(){this.reset();UI.showScreen("game-screen");UI.refresh();UI.toast("Вход в лабиринт... Удачи!")},
go(target){
const room=this.rooms[this.current-1];
if(room.locked&&!this.has("key")&&target!==0){UI.toast("🔒 Дверь заперта! Нужен ключ","danger");return}
this.steps++;
if(target===0)UI.showBlackRoom();
else{this.current=target;this.visited.add(target);UI.refresh()}
},
fight(){
const room=this.rooms[this.current-1];
if(room.danger<=0)return;
const damage=Math.max(1,room.danger-this.defense);
this.hp=Math.max(0,this.hp-damage);
if(this.hp<=0){UI.gameOver();return}
if(Math.random()<0.5+this.attack*0.1){
room.danger=0;this.achievements.add("first_blood");
UI.toast(`⚔ Победа! -${damage} HP`,"good");
if(Math.random()<0.4){this.addItem("potion");UI.toast("🎁 Найдено зелье!","gold")}
}else{UI.toast(`⚔ Схватка! -${damage} HP`,"danger")}
UI.refresh();
},
takeItem(){
const room=this.rooms[this.current-1];
if(!room.item)return;
const item=room.item;room.item=null;this.inventory.push(item);
if(item==="sword")this.attack+=2;
else if(item==="shield")this.defense+=2;
else if(item==="potion")this.hp=Math.min(this.maxHp,this.hp+30);
UI.toast(`💎 ${ITEMS[item].name}: ${ITEMS[item].desc}`,"gold");
UI.refresh();
},
unlock(){
const room=this.rooms[this.current-1];
if(room.locked&&this.has("key")){
room.locked=false;
this.inventory.splice(this.inventory.indexOf("key"),1);
UI.toast("🔑 Дверь открыта!","good");UI.refresh();
}
},
solveRiddle(){
const room=this.rooms[this.current-1];
if(room.riddle)UI.showRiddle(room);
}
};