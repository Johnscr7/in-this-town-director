# Build cast, place and action for the selected shots

## Cast sheet

For each character specify height and proportions, front axis, resting weight, dominant hand, eye line, silhouette, recurring color and prop, normal expression, private want, what breaks the default, and which body parts must articulate in the tightest shot. Keep IDs across versions. Change only what the story changes.

**Choose the rig.** Inspect the supplied GLB before building a replacement. List node names, unit scale, skeleton, bind pose, morph targets and existing clips. In the source project the lead is a dense mesh skinned by its loader, while supporting players use joint groups. Preserve the established lead and use a lightweight body to block a new supporting player. A fused mesh needs segmentation and weights or a supported deformation path. Adding a bone object alone cannot bend it.

**Build in local space.** Put the root between the feet. A pelvis pivot carries the torso. Parent a neck and head, shoulder → elbow → hand sockets and hip → knee → foot. Offset each mesh below its joint so it turns at the shoulder or hip. Parent eyes and brows to the head. Put a held prop in the hand's socket. On release, save its world transform and convert into the new parent's local coordinates. Sample its world velocity for the first airborne frame.

[three-direction.mjs](../assets/three-direction.mjs) is original blocking code for a small articulated figure, gaze, rotation poses, camera sampling and reflection math. It takes the host's Three.js instance. Example, with paths adapted to the renderer:

```js
import * as T from 'three'
import {makeActor, pose, applyCamera, reflectedPoint} from './three-direction.mjs'
const girl = makeActor(T, {coat:0x286a77, height:1.55})
scene.add(girl.root)
girl.root.position.set(-0.5, 0, 1.0)
pose(girl, {head:[0,0,0], shoulderR:[0,0,0]},
     {head:[6,18,0], shoulderR:[-38,0,-8], elbowR:[-33,0,0]}, 0.6)
applyCamera(camera, board.shots[0], 8)
const virtualEye = reflectedPoint(camera.position, new T.Vector3(), new T.Vector3(0,0,1))
```

Angles for this helper are local XYZ degrees, converted to normalized quaternions for shortest-arc interpolation. For a full spin author intermediate keys less than 180° apart or use an unwrapped scalar angle. Do not linearly blend rotation matrices. Scale uniformly about the floor root to change height. For a growth effect, move the pivot to the planted contact and maintain its world position as the scale changes.

## Acting is thought, preparation, action and consequence

| Unit | Give explicit direction | Inspect |
|---|---|---|
| Thought | Eyes find the target, blink finishes, lower lip stops | Can a viewer name what changed before the move? |
| Preparation | Weight settles over the planted foot. The free hand opens. | Root stays supported. The object is reachable. |
| Action | Shoulder leads, elbow unfolds, hand follows a curved path | Palm meets the prop on the declared contact frame. Fingers do not pass through it. |
| Consequence | Prop reacts, sleeve follows, wrist relaxes, gaze changes last | No double impact, teleport, foot slide or return to a generic idle. |

As a starting rehearsal for a hesitant touch at frame 60, look at 42, shift weight at 48, start to reach at 51, slow near 57, touch at 60, compress at 62 and release tension at 69. For a flinch, shorten preparation and lengthen recovery. For shock, finish the interrupted action incompletely. For grief, a hand continuing its familiar task after the eyes stop can be enough. These times are examples.

**Locomotion.** Mark heel strike, loading, passing, lift and next plant. Cache the planted sole's world transform and solve the pelvis and leg toward it until lift. Blend from a run clip into a reach using the pose sampled at the transition. Inspect feet as well as the face. A rigid block limb can sell a step through root transfer and heel rotation. It cannot bend where no joint exists.

**Two-person contact.** Choose one master contact marker. Drive both wrists or hand and surface from it. Keep a two-shot through first contact when ownership could be mistaken. For a push, distinguish approach, compression, transfer and independent recovery. Add secondary hair and cloth drag after the primary motion, then settle. No idle loop should overwrite a keyed hold.

**Facial performance.** Use independent lids, brow angle, pupil direction and mouth. Change one or two reads at a time. Drive lip shapes from the actual speaker's phonemes when available. Voice-over is not a reason to animate every visible mouth. For a narrator remembering an event, let the on-screen child listen silently.

## Spend detail where the lens can use it

| Layer | Build | Suppress |
|---|---|---|
| Contact and clue | Readable edges, material wear on the handled side, working hinge, accurate shadow, reflection if needed | Decals that compete with the clue |
| Actor plane | Recognizable role, eye glints, separated fingers or clear mitten silhouettes, reachable height | Repetitive blinking and symmetrical posing |
| Lived middle distance | A shop with a working counter, one person doing a specific job, evidence of weather and use | A crowd reacting before they notice the event |
| Far distance | Skyline, simplified roofs, restrained contrast, repeated or instanced geometry | Legible filler text, equally sharp distant faces and unnecessary motion |

For a fictional Kathmandu lane, choose a specific route rather than a collage. Establish which side has the tea counter, where a scooter can pass and which shutter casts the shade. Verify script on signs and create visual separation between decorative strings, overhead lines and the hero's eyes. Use a locally grounded reference when available. Treat a recognizable real landmark accurately or make the setting explicitly fictional.

Light from a motivated source. Give the subject separation from its background and one stable shadow direction. Stage an establishing wide, a medium with the actual contact, a close-up that tests the facial rig and a reverse that tests the unseen wall. Screen the frames at phone size. If viewers name the decoration before the important action, lower local contrast or simplify the layer. Seed randomness, evaluate poses from absolute time, and compare the same frame after a backward seek.
