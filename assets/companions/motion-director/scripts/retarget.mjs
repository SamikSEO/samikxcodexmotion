// Studio52 bone directions from hip-centred MediaPipe landmarks. Call after setting the base pose.
export function applyBody(T,actor,row,mirror=false){
 if(!row)return 0
 const pt=i=>new T.Vector3(row[i][0]*(mirror?-1:1),row[i][1],row[i][2])
 let count=0
 actor.root.updateMatrixWorld(true)
 const worldQ=actor.root.getWorldQuaternion(new T.Quaternion())
 for(const [side,i] of [['Left',0],['Right',1]]){
  for(const [bone,end,a,b] of [['Arm','ForeArm',11,13],['ForeArm','Hand',13,15],['UpLeg','Leg',23,25],['Leg','Foot',25,27]]){
   if(Math.min(row[a+i][3],row[b+i][3])<.6)continue
   const joint=actor.bones.get(side+bone),tip=actor.bones.get(side+end)
   if(!joint||!tip)continue
   const q=joint.parent.getWorldQuaternion(new T.Quaternion()).invert()
   const direction=pt(b+i).sub(pt(a+i)).normalize().applyQuaternion(worldQ).applyQuaternion(q)
   const rest=tip.position.clone().normalize().applyQuaternion(joint.quaternion)
   if(direction.lengthSq()<.9)continue
   joint.quaternion.premultiply(new T.Quaternion().setFromUnitVectors(rest,direction))
   joint.updateMatrixWorld(true);count++
  }
 }
 return count
}
