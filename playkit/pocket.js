global.swim=async (x,z,limit=16000)=>{let start=Date.now();try{while(Date.now()-start<limit&&Math.hypot(x-p().x,z-p().z)>1.4){await b.lookAt(v(x,b.entity.position.y+1.67,z),true);b.setControlState('forward',true);b.setControlState('sprint',true);b.setControlState('jump',b.entity.isInWater||b.entity.isCollidedHorizontally);await wait(100)}}finally{b.clearControlStates()}}
global.jog=async(points)=>{for(const [x,z,t] of points)await swim(x+.5,z+.5,t||5500)}
global.wand=async(q,menu=false)=>{await hand('breeze_rod');b.setControlState('sneak',menu);await wait(240);await b.lookAt(q.offset(.5,1,.5),true);await b.activateBlock(at(q),up);await wait(400);b.setControlState('sneak',false)}
global.desc=(i)=>Array.from(JSON.stringify(i?.components||[]).matchAll(/"text":\{"type":"string","value":"([^"]+)"/g),m=>m[1])
global.menu=()=>{let ar=b.currentWindow.slots.slice(0,b.currentWindow.inventoryStart).map((i,j)=>j+' '+(desc(i)[0]||'-'));for(let i=0;i<ar.length;i+=6)log(ar.slice(i,i+6).join('|'))}
global.openAt=async(q)=>{if(d(q)>4.2)throw Error('远');await b.lookAt(q.offset(.5,.5,.5),true);let c=await b.openContainer(at(q));log('箱子',fmt(q),c.containerItems().map(i=>i.name+'*'+i.count).join(' '));return c}
global.box=v(2,63,66);global.tb=v(0,63,64);global.site=v(16,62,66)
global.take=async(k,num=1,q=box)=>{const c=await openAt(q);try{await c.withdraw(md().itemsByName[k].id,null,num)}finally{c.close()}}
global.stash=async(re,q=box)=>{let c=await openAt(q);try{for(const i of inv().filter(i=>re.test(i.name))){await c.deposit(i.type,null,i.count)}}finally{c.close()}}
global.mk=async(k,t=1,table=false)=>{for(let i=0;i<t;i++){let prev=n(k);await make(k,1,table);await wait(325);if(n(k)<=prev)throw Error('没搓出'+k)}}
global.smith=async(k,t=1,craft=true)=>{for(let j=0;j<t;j++){let done=false;for(let i=0;i<3&&!done;i++){try{if(craft)await b.lookAt(tb.offset(.5,.5,.5),true);await mk(k,1,craft?at(tb):false);done=true}catch(e){log(k,e.message);await wait(300)}}if(!done)break}}
global.place=async(k,x,y,z)=>{let q=v(x,y,z);if(at(q).name===k)return;await hand(k);await wait(160);await b.lookAt(q.offset(.5,0,.5),true);await put(k,q);log('放好',k,fmt(q))}
global.chip=async(x,y,z)=>{const o=at(x,y,z);if(o.boundingBox==='empty')return;if(d(o)>5)throw Error('远');if(/stone|_ore|andesite|diorite/.test(o.name))await hand(/pickaxe$/);await b.dig(o,true);await wait(210)}
global.animals=()=>see(/sheep|cow|pig|chicken|horse|wolf|donkey|rabbit|llama|villager|goat|player/,100)
global.danger=()=>see(/creeper|zombie|skeleton|spider|witch|pillager|player|drowned|phantom|enderman/,28)
global.oven=v(0,63,65)
global.cook=async(k,c,fuel,fc)=>{const f=await b.openFurnace(at(oven));try{await f.putFuel(md().itemsByName[fuel].id,null,fc);await f.putInput(md().itemsByName[k].id,null,c)}finally{f.close()}}
global.supper=async()=>{let f=await b.openFurnace(at(oven));try{log('炖',f.outputItem()?.name,f.outputItem()?.count);if(f.outputItem())await f.takeOutput()}finally{f.close()}}
b.on('blockUpdate',(o,k)=>{if(k?.name.endsWith('_bed')&&k.getProperties().occupied)log('躺着',k.name,fmt(k))})
b.on('playerCollect',(a,e)=>{if(e?.name==='item'&&/log|apple|beef|cod|chest|iron|torch|bread|cooked/.test(e.getDroppedItem()?.name))log('接到',a.username,e.getDroppedItem()?.name,e.getDroppedItem()?.count,fmt(e))})
b.on('sleep',()=>log('入睡'));b.on('wake',()=>log('醒了'))
