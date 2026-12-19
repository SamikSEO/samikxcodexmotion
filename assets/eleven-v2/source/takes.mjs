// Sample one camera pose from the baked export. The caller controls its own render pass.
export function applyTake(camera, frames, index) {
  if (!Number.isInteger(index) || index < 0 || index >= frames.length) throw new RangeError('Frame outside the take')
  const sample = frames[index]
  camera.position.fromArray(sample.position)
  camera.quaternion.fromArray(sample.q).normalize()
  camera.fov = sample.vfov
  camera.updateProjectionMatrix()
  camera.updateMatrixWorld()
  return { focus: sample.focus, strength: sample.defocus, target: sample.target }
}
