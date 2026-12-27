// views.mjs OUT "name:fx,fy,fz:ax,ay,az;..." : the whole car from given places
import fs from 'fs';import {start} from './serve.mjs';const [out,list]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});const [w,h]=(process.env.SIZE||'1000x700').split('x').map(Number);const {g,end}=await start(w,h,process.env.DARK==='1');await g.evaluate(()=>garage.debug.stop());
await g.waitForFunction("garage.hasNode('door_shell_r')&&garage.hasNode('roof_fabric')&&garage.hasNode('lock_trunk_lid')&&garage.hasNode('front_bumper_cover')&&garage.hasNode('wire_loom_front')&&garage.ready()",{timeout:90000}).catch(()=>console.log('files not all in'));
console.log(await g.evaluate(()=>Object.keys(garage.debug).join(' ')));
for(const v of list.split(';')){const [n,f,a]=v.split(':');const u=await g.evaluate((f,a)=>{const d=garage.debug;d.camera.position.set(...f);d.controls.target.set(...a);d.draw(1000,true);d.draw(1001,true);return d.renderer.domElement.toDataURL('image/jpeg',.9)},f.split(',').map(Number),a.split(',').map(Number));fs.writeFileSync(`${out}/${n}.jpg`,Buffer.from(u.split(',')[1],'base64'))}
await end();
