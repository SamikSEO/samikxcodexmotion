// Put this module beside a project's package.json, using the web lockfile.
import React from 'react'
import {Physics, RigidBody} from '@react-three/rapier'
import {EffectComposer, Bloom, Vignette, DepthOfField} from '@react-three/postprocessing'
export {Physics,RigidBody}
export async function loadScan(url){
  const {SplatMesh}=await import('@sparkjsdev/spark')
  const scan=new SplatMesh({url})
  await scan.initialized
  return scan
}
export function StudioPhysics({children,paused=false,gravity=[0,-9.81,0]}){
  return React.createElement(Physics,{gravity,paused,timeStep:1/120,interpolate:true},children)
}
export function Finish({bloom=.16,focus=null,vignette=.26}){
  const h=React.createElement
  const effects=[h(Bloom,{key:'light',mipmapBlur:true,luminanceThreshold:1,intensity:bloom})]
  if(focus!==null)effects.push(h(DepthOfField,{key:'lens',focusDistance:focus,focalLength:.023,bokehScale:1.5}))
  effects.push(h(Vignette,{key:'edge',offset:.21,darkness:vignette}))
  return h(EffectComposer,{multisampling:0},...effects)
}
export async function physicsWorld(step=1/120){
 const R=(await import('@dimforge/rapier3d-compat')).default
 await R.init()
 const world=new R.World({x:0,y:-9.81,z:0})
 world.timestep=step
 return {R,world}
}
