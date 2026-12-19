import fs from 'node:fs'
import path from 'node:path'
import {fileURLToPath} from 'node:url'
const folder = process.argv[2] || fileURLToPath(new URL('../assets/eleven-v2/',import.meta.url))
const load = name => JSON.parse(fs.readFileSync(path.join(folder,name),'utf8'))
const plan = load('shots.json'), poses=load('camera-takes.json')
let next = 0
for (const s of plan.shots) {
  if(s.first!==next || !Number.isInteger(s.until) || s.until<=s.first) throw Error('Cut gap or overlap at '+next)
  next=s.until
}
if(next!==plan.frames || next!==poses.length || plan.fps*plan.seconds!==next) throw Error('Duration mismatch')
for (const [i,p] of poses.entries()){
 if(p.frame!==i || p.position.length!==3 || p.target.length!==3 || p.q.length!==4 ||
   ![...p.position,...p.target,...p.q,p.vfov,p.focus,p.defocus].every(Number.isFinite) ||
   Math.abs(Math.hypot(...p.q)-1)>.0001 || p.vfov<=0 || p.vfov>=170 || p.focus<=0 || p.defocus<0) throw Error('Invalid camera at '+i)
}
console.log(plan.shots.length+' shots, '+next+' camera samples, '+plan.seconds+' seconds. OK')
