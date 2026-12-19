// Supply your project's THREE and GLTFLoader so every asset uses a single runtime.
export async function loadAsset(THREE, loader, url) {
 const gltf = await loader.loadAsync(url)
 const root = gltf.scene
 const mixer = new THREE.AnimationMixer(root)
 const faces=[],bones=new Map(),exports=new Map()
 root.traverse(o=>{
   if(o.isBone) bones.set(o.name,o)
   if(o.isMesh&&o.morphTargetDictionary) faces.push(o)
 })
 for(const clip of gltf.animations) exports.set(clip.name,mixer.clipAction(clip))
 let last
 function pose(name='Idle',t=0,expressions={}) {
   if(exports.size) {
     if(!exports.has(name)) throw Error('Unknown clip '+name)
     if(last!==name){mixer.stopAllAction(); exports.get(name).reset().play();last=name}
     mixer.setTime(t)
   }
   for(const mesh of faces) for(const [k,i] of Object.entries(mesh.morphTargetDictionary))
     mesh.morphTargetInfluences[i]=Math.min(1,Math.max(0,expressions[k]||0))
   root.updateMatrixWorld(true)
 }
 pose()
 return {root,pose,bones,clips:[...exports.keys()],mixer}
}
export function inkWardrobe(THREE, root){
 root.traverse(o=>{
   if(!o.isMesh||!o.material || !['Skin','Coat','Trousers','Boots','Hair','Felt','Trim','Placket'].includes(o.material.name))return
   const m=o.material
   o.material=new THREE.MeshToonMaterial({name:m.name,color:m.color.clone(),map:m.map,side:m.side})
 })
}
