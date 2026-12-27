// unowned.mjs APP: objects of every model file that no app part names, and nodes of parts that exist in no file
import fs from 'fs';const A=process.argv[2],parts=(await import(A+'/data/parts.js')).default,own=new Set(Object.values(parts).flatMap(p=>p.nodes)),all=new Set;
for(const f of fs.readdirSync(A+'/model').filter(f=>f.endsWith('.glb.txt'))){const b=Buffer.from(fs.readFileSync(A+'/model/'+f,'utf8'),'base64'),j=JSON.parse(b.subarray(20,20+b.readUInt32LE(12)));const L=j.nodes.map(n=>n.name);L.forEach(n=>all.add(n));const m=L.filter(n=>!own.has(n)&&!own.has(n?.replace(/_r$/,'')));if(m.length)console.log(f,'without a part:',m.join(' '))}
console.log('nodes in no file:',[...own].filter(n=>!all.has(n)).join(' '))
