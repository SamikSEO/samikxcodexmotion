# Zelva Studio · 3D asset library

This is an offline collection of 10,000 indexed GLB variants. Search catalog.csv, or use the Python 3.10+ tools below. Keep shelf.sqlite, characters, environments and props together. Each record stores a compressed glTF scene and links to its matching geometry. Exporting combines these into one portable GLB. Edit a copy, since changing a master breaks its checksum.

| IDs | Contents |
| --- | --- |
| C0001–C2400 | Six rigged adult bases × five accessory combinations × twenty clothing palettes × four build scales. Each uses 52 bones, 8 face controls and four clips. |
| E0001–E1600 | Café, classroom, apartment and shopping street. Each has 10 palettes, 4 lighting settings and 10 related furniture arrangements. The walls and architecture are shared within each family. |
| P0001–P0600 | 15 sourced prop families × five size profiles × eight tints. |
| P0601–P6000 | 18 turned object types × fifteen profile, scale and fluting combinations × twenty finish palettes. Includes bottles, vases, furniture, cups, bowls, pedestals and small objects. |

The count is variations. Six actors share a rig family, palettes repeat, and the turned objects share rotational construction. These are editable starting points. Review fingertips, grip, silhouette, mouth shapes, clothing intersections and material response before using a close-up. No Gemini imagery or paid generation is included. There are no walking or running clips in this collection.

## Find, extract and extend

Run these in the library directory. Substitute a full Python path if needed.

```text
python shelf.py find character teal glasses
python shelf.py find environment street evening
python shelf.py find prop vase ribbed
python shelf.py export C0085 actor.glb
python shelf.py export E1205 location.glb
python shelf.py export P1207 bottle.glb
python shelf.py check
```

Use File → Import → glTF 2.0 in Blender, or load the GLB in Three.js. Source .blend files live alongside the six base characters and four environments. The optional character meshes are hidden in the native files. Use the Outliner to enable only the chosen accessories. The GLB variants already have their accessory selection applied. Dimensions are metres. In Three.js the vertical axis is Y, the character front is +Z and the feet start near the floor. The Blender lighting and exported GLB light intensities are tuned separately.

To preserve a newly built original GLB across stories, use a new identifier and provide descriptive tags and provenance.

```text
python shelf.py keep U-NEIGHBOR-01 neighbor.glb "adult neighbor wool scarf" --source "Original Blender asset"
python shelf.py find neighbor
```

The custom store defaults to the user's Documents/Codex/Zelva custom assets folder. Set ZELVA_CUSTOM to change it. Existing files are protected from overwrites. The CSV lists the original 10,000 records. The find command includes custom records. Keep a story's chosen IDs and any edits with its project to preserve continuity.

## Three.js

Copy zelva.mjs to the project. Provide a Three.js module and a GLTFLoader from the same release. Serve assets over a local static server. Call pose with absolute clip seconds after loading and on every frame. Clip names are Idle, Nod, Look and Greet. The eight weights are blinkL, blinkR, jawOpen, smile, purse, frown, browUp and browDown. Omitted weights reset to zero. For the optional inked look call inkWardrobe once after import. Render with your own lighting and shadows.

```js
import {loadAsset, inkWardrobe} from './zelva.mjs'
const actor = await loadAsset(THREE, new GLTFLoader(), './actor.glb')
scene.add(actor.root)
inkWardrobe(THREE, actor.root)
actor.pose('Look', 0.7, {smile: 0.34, browUp: 0.22})
const grip = actor.bones.get('RightHand')
```

Use lighting/*.hdr with an HDR loader and a prefiltered environment. For surfaces use base.jpg as sRGB and normal.jpg and rough.jpg as non-color data. The supplied normal maps use OpenGL convention. Seven surfaces and six HDR skies are included. Check exposure before adding punctual lights.

## New designs

Copy source into a project-local working folder. The cast generator uses the included CC0 mesh, rig and morphs with Blender's Python. Adjust the cast list in cast.py and its grooming or wardrobe functions, then run Blender in background mode with the script and the desired case-sensitive actor name after a double hyphen. For example, with Blender on PATH run `blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python cast.py -- Mira`. Outputs are under the working folder's library directory. In new character exports disable unneeded Optic, Hat or Scarf meshes before the final GLB handoff. For room generation copy the props and surfaces folders into the working folder's library directory, edit rooms.py, run the same Blender command with rooms.py, then run lit.py from the working folder to adjust the glTF lights. The original shape definitions for turned objects are in pottery.py.

The optional discover.py tool performs public catalog queries. Its only input to the providers is an asset name or a search phrase. Never put confidential text or credentials in a search. Examples are `python discover.py poly "street lamp" --type model`, `python discover.py poly venice_sunset --files`, and `python discover.py ambient brick --files`. Save the chosen source, creator where available, and license alongside imported assets.

## Provenance

- Character mesh, targets and rig data from [MakeHuman MPFB](https://github.com/makehumancommunity/mpfb2/blob/232321450cb8f1090efb30dd70465c6749dc94d6/LICENSE.md), bundled assets under CC0. The Python builder here uses the asset data. It does not require the MPFB add-on.
- Powered by [Poly Haven](https://polyhaven.com/our-api). Props, six surface sets and six HDRIs are [CC0 assets](https://polyhaven.com/license). Each master has its source URL in sources.csv.
- [ambientCG Ground111](https://ambientcg.com/view?id=Ground111) provided the café floor under [CC0](https://docs.ambientcg.com/license/). See the [v3 API](https://docs.ambientcg.com/api/v3/assets/).
- Blender-built wardrobe, grooming, lighting, sets, poses and original turned profiles were created for this library. Three.js testing used [r170](https://github.com/mrdoob/three.js/tree/r170). The runtime helper accepts your project's Three.js instance.

