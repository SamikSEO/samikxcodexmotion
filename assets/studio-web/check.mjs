import {Finish,StudioPhysics,physicsWorld} from './studio.mjs'
import {readFileSync} from 'node:fs'
import {strict as assert} from 'node:assert'
const {R,world}=await physicsWorld()
let body=world.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(0,2,0))
world.createCollider(R.ColliderDesc.ball(.2),body)
for(let i=0;i<60;i++)world.step()
assert(body.translation().y>.70 && body.translation().y<.83)
assert(Finish({focus:.04}).props.children.length===3 && StudioPhysics({}).props.timeStep===1/120)
console.log('Physics and effect bindings OK')
world.free()

