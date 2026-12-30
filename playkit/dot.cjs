const {createRequire}=require("module"),dep=createRequire(require('path').resolve("journey/bot/package.json"))
const mf=dep("mineflayer"), {pathfinder,Movements,goals:g}=dep("mineflayer-pathfinder"), {Vec3}=dep("vec3")
const b=mf.createBot({host:'127.0.0.1',port:25565,username:'Dot',auth:'offline',version:'1.21.11'})
b.loadPlugin(pathfinder)
const v=(x,y,z)=>new Vec3(x,y,z), p=()=>b.entity.position.floored(), md=()=>b.registry, f=a=>a?.position||a, d=a=>b.entity.position.distanceTo(f(a)), fmt=a=>f(a)?.floored().toArray().join(','), at=(...a)=>b.blockAt(a.length===1?f(a[0]):v(...a)), wait=t=>new Promise(r=>setTimeout(r,t))
const log=(...q)=>console.log(new Date().toISOString().slice(11,19),...q), inv=()=>b.inventory.items(), sel=k=>inv().find(i=>typeof k==='string'?i.name===k:k.test(i.name)), n=k=>inv().filter(i=>i.name===k).reduce((s,i)=>s+i.count,0)
const bag=()=>log('包',inv().map(i=>i.name+(i.count>1?'*'+i.count:'')).join(' ')), loc=()=>log('我',fmt(p()),at(p())?.biome?.name,'血',b.health,'饱',b.food,'时间',b.time.timeOfDay,b.isRaining?'雨':'','手',b.heldItem?.name,'猫',fmt(b.players.GeminiCat?.entity),b.players.GeminiCat?.entity?.heldItem?.name)
const mobs=(re=/.*/,r=70)=>Object.values(b.entities).filter(e=>e!==b.entity&&e.position&&d(e)<=r&&re.test(e.name)).sort((a,c)=>d(a)-d(c)), see=(re=/^(?!bat|experience_orb|squid|salmon|cod|tropical_fish|glow_squid)/,r=60)=>log('周围',mobs(re,r).slice(0,22).map(e=>(e.username||e.getDroppedItem?.()?.name||e.name)+'@'+fmt(e)).join(' '))
const ids=k=>typeof k==='string'?[md().blocksByName[k]?.id]:Object.values(md().blocksByName).filter(o=>k.test(o.name)).map(o=>o.id)
const find=(k,r=30,count=5,point=p())=>b.findBlocks({point,matching:ids(k),maxDistance:r,count}).map(pos=>at(pos)), look=(k,r=30,count=5,point=p())=>log('看',find(k,r,count,point).map(o=>o.name+'@'+fmt(o)).join(' '))
const say=s=>b.chat(s), hand=async k=>{if(k===null)return b.unequip('hand');const i=k.type?k:sel(k); if(!i)throw Error('没带 '+k);if(b.heldItem?.name!==i.name)await b.equip(i,'hand')}
const nav=async(goal,t=19000)=>{let timer=setTimeout(()=>b.pathfinder.setGoal(null),t);try{await b.pathfinder.goto(goal)}finally{clearTimeout(timer)}}
const go=async(x,y,z,r=1,t)=>{if(typeof x==='object'){let a=f(x).floored();return go(a.x,a.y,a.z,y??1,z)}await nav(r===0?new g.GoalBlock(x,y,z):new g.GoalNear(x,y,z,r),t)}
const walk=(x,z,r=1,t=35000)=>nav(new g.GoalNearXZ(x,z,r),t)
const reach=async q=>{if(d(q)>4.1||!b.canSeeBlock(at(q)))await go(f(q),2,14000)}
const dig=async(q,tool)=>{const a=at(q);await reach(a);if(tool)await hand(tool);if(a.name==='air')return;await b.dig(at(a),true);await wait(170)}
const drop=async(k,count=1)=>{const i=sel(k);await b.toss(i.type,null,count)}
const make=async(k,times=1,tb)=>{const table=tb===false?null:(tb||find('crafting_table',5,1)[0]);const r=b.recipesFor(md().itemsByName[k].id,null,1,table)[0];if(!r)throw Error('暂时做不了 '+k);await b.craft(r,times,table);await wait(180)}
const up=v(0,1,0),down=v(0,-1,0),dirs=[up,v(1,0,0),v(-1,0,0),v(0,0,1),v(0,0,-1),down]
const put=async(k,q,face)=>{q=f(q);if(d(q)>4.3)await go(q,3);const dir=face||dirs.find(dir=>at(q.minus(dir))?.boundingBox==='block');if(!dir)throw Error('没有着力点 '+fmt(q));await hand(k);await b.placeBlock(at(q.minus(dir)),dir);await wait(135)}
const step=x=>x===0?0:x<0?-1:1
const get=async(re=/.*/,r=7)=>{for(const m of mobs(/^item$/,r).filter(m=>re.test(m.getDroppedItem()?.name)).slice(0,10))if(m.isValid&&d(m)>1.2){await go(m,0,5000).catch(()=>{});await wait(200)}}
const eat=async k=>{await hand(k);await b.consume()}
const hunt=async (who,wp=/sword|axe/)=>{let e=typeof who==='object'&&who.id?who:mobs(who)[0];if(!e)throw Error('没找到');if(wp)await hand(wp);for(let i=0;e.isValid&&i<9;i++){if(d(e)>2.85)await nav(new g.GoalFollow(e,2),9000).catch(()=>{});if(!e.isValid)break;if(d(e)<3.2){await b.lookAt(e.position.offset(0,e.height*.65,0),true);b.attack(e);await wait(1020)}}if(!e.isValid)await go(e,1,6000).catch(()=>{})}
const view=(r=7,base=p())=>{let a=[];for(let z=-r;z<=r;z++){let row=[];for(let x=-r;x<=r;x++){let po=base.offset(x,0,z),o=at(po);for(let y=6;y>=-9;y--){o=at(po.offset(0,y,0));if(!o||o.boundingBox==='block'||['water','lava'].includes(o.name))break}let nm=o?.name||'';row.push(x===0&&z===0?'@':nm==='water'?'~':nm==='lava'?'!':nm.includes('leaves')?'♣':nm.includes('log')?'T':nm==='sand'?':':nm==='grass_block'?'.':nm.includes('stone')?'#':nm==='air'?' ':nm[0])}a.push(row.join(''))}log('北↑',fmt(base),'\n'+a.join('\n'))}
let mv,last=20
b.on('messagestr',m=>{if(!m.startsWith('[GC_'))log(m.slice(0,210))})
b.on('kicked',j=>log('踢',JSON.stringify(j).slice(0,220)));b.on('error',e=>log('err',e.message));b.on('end',m=>log('end',m))
b.once('spawn',()=>{mv=new Movements(b);mv.canDig=false;mv.allow1by1towers=false;mv.allowParkour=false;mv.scafoldingBlocks=[];b.pathfinder.setMovements(mv);b.pathfinder.thinkTimeout=3000;log('到啦');setTimeout(()=>{loc();bag();see();view()},2000)})
b.on('health',()=>{if(b.health<last)log('受伤',b.health,fmt(p()));last=b.health})
b.on('death',()=>log('GG',fmt(p())));b.on('respawn',()=>log('重生'))
require('readline').createInterface({input:process.stdin}).on('line',async s=>{try{if(s==='quit'){b.quit();return}if(s[0]===':')say(s.slice(1));else{await eval('(async()=>{'+s+'})()');loc()}}catch(e){log('Oops',e.message,fmt(p()))}})
eval(require('fs').readFileSync('trail/pocket.js','utf8'))
