// The tool list of a job, with a real mouse and keyboard: APP=app node scripts/test-tool-list.mjs OUT
import fs from 'fs';import {start} from './serve.mjs';
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const {g,end}=await start(1440,820,process.env.DARK==='1',{dpr:+process.env.DPR||1});let bad=0;
const ok=(n,v,x='')=>{if(!v)bad++;console.log(v?'ok  ':'FAIL',n,x)},W=ms=>new Promise(r=>setTimeout(r,ms));
const pic=async n=>{await g.evaluate(()=>garage.debug.set(2.6));await g.screenshot({path:`${out}/${n}.png`})};
await g.evaluate(()=>garage.debug.stop());await g.waitForFunction('garage.ready()',{timeout:60000});await g.evaluate(()=>{garage.debug.stop();garage.openJob('bypassHose')});await W(400);
const st=()=>g.evaluate(()=>{const b=document.querySelector('.needs:not([hidden])'),r=b?.getBoundingClientRect(),s=document.getElementById('side').getBoundingClientRect();return{open:document.querySelectorAll('.needs:not([hidden])').length,tool:b?.parentNode.querySelector('.row span').textContent,lines:b?[...b.querySelectorAll('li')].map(x=>x.textContent):[],inside:!!b&&r.top>=0&&r.bottom<=innerHeight&&r.right<=innerWidth,beside:!!b&&r.left>=s.right-9,count:document.getElementById('count').textContent,mode:document.body.dataset.mode}});
const spot=name=>g.evaluate(n=>{const b=[...document.querySelectorAll('li:has(>.needs)>.row')].find(x=>x.textContent.startsWith(n));b.scrollIntoView({block:'nearest'});const r=b.getBoundingClientRect();return[r.left+r.width/3,r.top+r.height/2]},name);
let s=await st();ok('list is open, no box yet',await g.evaluate(()=>document.querySelectorAll('.needs').length>3)&&!s.open);
await g.mouse.move(...await spot('Hose clamp pliers'));await W(400);s=await st();ok('hover shows the steps',s.open===1&&s.lines.length>3&&s.inside&&s.beside,s.lines.join(' | '));await pic('hover');
await g.mouse.move(...await spot('Clean rags'));await W(400);s=await st();ok('the next tool replaces it',s.open===1&&s.tool.startsWith('Clean rags'));
await g.mouse.move(900,700);await W(500);s=await st();ok('leaving hides it',!s.open);
const over=await spot('Hose clamp pliers');await g.mouse.move(...over);await W(400);const go=await g.evaluate(()=>{const r=document.querySelector('.needs:not([hidden]) li:nth-child(2) button').getBoundingClientRect();return[r.left+60,r.top+r.height/2]});for(let i=1;i<=6;i++){await g.mouse.move(over[0]+(go[0]-over[0])*i/6,over[1]+(go[1]-over[1])*i/6);await W(25)};await W(300);s=await st();ok('the pointer can move into the box',s.open===1);
const want=s.lines[1].match(/^\d+/)[0];await g.mouse.click(...go);await W(300);s=await st();ok('a click opens that step',s.count.startsWith(`Step ${want} of`),s.count);await pic('step');
await g.evaluate(()=>garage.openJob('bypassHose'));await W(200);const at=await spot('Hose clamp pliers');await g.mouse.click(...at);await g.mouse.move(900,700);await W(500);s=await st();ok('a click keeps it open',s.open===1);await g.keyboard.press('Escape');s=await st();ok('Esc closes it',!s.open&&s.mode==='job');
await g.keyboard.press('Tab');await W(100);s=await st();ok('Tab shows the next tool, inside the window',s.open===1&&s.inside,s.tool);
const t0=s.tool;await g.keyboard.press('Tab');s=await st();ok('Tab goes into the box',s.open===1&&await g.evaluate(()=>!!document.activeElement.closest('.needs')),t0);await g.keyboard.press('Enter');await W(200);s=await st();ok('Enter opens the step',s.mode==='guide',s.count);
await g.evaluate(()=>garage.openJob('centralLocking'));await W(300);await g.mouse.move(...await spot('Multimeter'));await W(400);s=await st();ok('a job with checks lists them',s.open===1&&s.lines.length>0,s.lines.join(' | '));await pic('checks');
await end();console.log(bad?bad+' failed':'all right');process.exit(bad?1:0);
