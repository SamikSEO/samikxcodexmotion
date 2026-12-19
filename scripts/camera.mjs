// Camera blocking for a Three.js PerspectiveCamera. Positions in metres.
// Call after posing the actors. sampleAnchor returns a WORLD-space target,
// optional yawDeg for its stage, and optional focus = a WORLD-space point.
const rad=Math.PI/180
const blend=(a,b,u)=>a+(b-a)*u
export function checkScore(score) {
  if (!(Number.isInteger(score.fps)&&score.fps>0&&Number.isInteger(score.frames)&&score.frames>0)) throw Error('Invalid clock')
  let cursor=0
  for(const s of score.shots){
    const [a,b]=s.move
    if(s.first!==cursor||!Number.isInteger(s.until)||s.until<=s.first||
       !(0<s.vfov&&s.vfov<170)||!s.anchor||![a,b].every(Number.isInteger)||
       a<0||a>b||b>=s.until-s.first) throw Error('Invalid interval for '+s.id)
    for(const p of [s.start,s.finish]){
      if(p.length!==3||!p.every(Number.isFinite)||p[0]<=0||Math.abs(p[2])>=89)
        throw Error('Invalid framing for '+s.id)
    }
    if(a===b && s.start.some((v,i)=>v!==s.finish[i])) throw Error('Unresolved hold '+s.id)
    cursor=s.until
  }
  if(cursor!==score.frames)throw Error('Missing tail')
  return score
}
export function poseAt(score,frame,sampleAnchor){
  if(!(Number.isFinite(frame)&&frame>=0&&frame<score.frames))throw RangeError('Frame outside film')
  const shot=score.shots.find(s=>s.until>frame)
  const local=frame-shot.first
  const [a,b]=shot.move
  const t=a===b?0:Math.max(0,Math.min(1,(local-a)/(b-a)))
  const u=t*t*(3-2*t)
  const aim=sampleAnchor(shot.anchor,frame,shot)
  if(!aim||![aim.x,aim.y,aim.z].every(Number.isFinite))throw Error('Missing target '+shot.anchor)
  const [h,yaw,el]=shot.start.map((x,i)=>blend(x,shot.finish[i],u))
  const d=h/(2*Math.tan(shot.vfov*rad/2))
  const y=(yaw+(aim.yawDeg??0))*rad,e=el*rad
  const position=[aim.x+d*Math.cos(e)*Math.sin(y),aim.y+d*Math.sin(e),aim.z+d*Math.cos(e)*Math.cos(y)]
  const focus=aim.focus??aim
  const focusM=Math.hypot(position[0]-focus.x,position[1]-focus.y,position[2]-focus.z)
  if(!Number.isFinite(focusM)||focusM<=0)throw Error('Bad focus for '+shot.id)
  return {shot,local,u,position,target:[aim.x,aim.y,aim.z],focusM,verticalSpanM:h}
}
export function driveCamera(camera,score,frame,sampleAnchor){
  const p=poseAt(score,frame,sampleAnchor)
  camera.aspect=score.aspect[0]/score.aspect[1]
  camera.fov=p.shot.vfov
  camera.zoom=1
  camera.near=0.015
  camera.far=160
  camera.position.set(...p.position)
  camera.up.set(0,1,0)
  camera.lookAt(...p.target)
  camera.updateProjectionMatrix()
  camera.updateMatrixWorld(true)
  // Supply focusM to your depth-of-field pass. A stock perspective camera alone does not blur.
  return p
}
