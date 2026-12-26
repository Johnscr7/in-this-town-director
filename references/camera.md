# Direct a vertical frame in three dimensions

## Draw the floor before choosing lenses

Use metres or declared scene units. The supplied helper uses +Y up, +X screen right from the initial front camera at +Z, actors facing +Z in rest pose. A camera looks down its local −Z. Mark entrances, floor, character feet, eye heights, emitter positions, mirror plane, fixed landmarks and the action line. Use anatomical left and right for rigs. Use screen left and right for composition. Do not substitute one for the other.

For A at (−1,0,0) and B at (+1,0,0), begin on the +Z side. A looks right and B left. On a reverse, move along the same side of the line. To cross it, show the travel, cut through an on-axis view or use a new wide that teaches the new geography. Check a reflection separately. A mirror changes apparent depth and a reverse angle can change apparent screen direction.

Every shot answers one question. Write the input state, new fact, eye target, reason to cut, exit state and what must remain hidden. Preserve the hand, travel direction, light and phase of the action on both sides of a matched cut. Cover the same action from a second angle only when it adds information.

## Coverage options

These are starting points for a perspective camera in portrait. Degrees refer to vertical field of view. Adapt distance to the rig and intended frame occupancy.

| View | What it clarifies | Movement and danger |
|---|---|---|
| High street wide, 55–70° | How an ordinary crowd obeys an extraordinary rule | Descend toward one actor already doing something. Keep signs and overhead cables away from the face. |
| Shoulder-height two-shot, 42–56° | Who can reach whom | Hold through contact. Avoid overlapping hands or a foreground head occupying the whole narrow frame. |
| Over the shoulder, 38–50° | What the watcher knows | Build a shallow foreground shoulder. Cut to the actual point of gaze, preserving height. |
| Low insert, 35–50° | A heel, coin, switch or reflection caused the change | Place the camera above the floor. Stay past the first frame of compression or cut exactly to the consequence. |
| Near overhead, 50–65° | A blocked path or impossible distance | Show the floor landmark again. Keep the view direction away from the camera up vector or supply a different up axis. |
| Tight reaction, 30–48° | A change of mind | Hold framing, shift only gaze or focus. A widening lens near the face can distort it. |
| Profile or silhouette | A distance closing or an irreversible release | Maintain a visible gap before contact. Give limbs a clean background. |
| Reveal through glass or water | The object and its apparent double disagree | Check camera reflection, legibility and reflected occluders at entry, midpoint and exit. |
| Empty matching composition | A person or object is gone | Reuse the earlier position and lens. Allow the viewer to look where the subject used to be. |

For a frontal subject of height H filling fraction q of vertical height at distance d, start with d ≈ H / (2 q tan(vFOV/2)). Convert degrees to radians for trigonometry. This ignores tilt and depth. Check the projected box at the start, midpoint, end and maximum reach. In a portrait frame, horizontal coverage is narrower. Verify against the current platform overlay on a phone.

## Give motion a job

- **Pan / tilt.** Keep the eye position still, move the target. Begin after a look and arrive before the revealed action. A late pan can deliberately miss an event if absence is the point.
- **Dolly / truck / pedestal.** Move toward, sideways or vertically. A dolly changes perspective. Sliding eye and target together preserves orientation. Track a character's torso, not every foot bounce.
- **Zoom / dolly zoom.** Change only FOV for an optical zoom. To keep subject size during a dolly, choose a new vertical FOV of 2 atan(d0 tan(FOV0/2)/d1). Test background motion before using it for realization. A linear field interpolation alone will not maintain scale.
- **Orbit.** For pivot p and radius r, eye = p + (r sin θ, height, r cos θ). Animate unwrapped θ in radians. Name the information newly revealed at the far end. Straight interpolation between endpoints travels a chord, so use an arc in the renderer or split it into shorter planned moves. Check axis crossings and walls.
- **Roll.** Keep the horizon level unless the viewpoint loses balance. Set a peak, recovery and neutral landing. Reset orientation before applying roll each frame. Avoid shake on a fragile confession unless the viewpoint motivates it.
- **Focus.** Use an explicit near and far subject. On a rack, hold the frame and transition the focal plane after the eye cue. Compute depth along the view axis for a depth-based shader. Preserve edge detail on hair and text. A camera target alone does not produce depth of field.

Annotate every move with frames, start and end eye/target, vertical FOV, roll, easing and focus. Avoid starting a push, rack, roll, shout and flash on the same syllable. Select one primary change. Use a lock for uncertainty or a withheld breath. A still camera does not mean the character stops thinking.

## Reflection and transformation checks

1. Identify the physical surface, plane point P, normalized normal n, viewer side, reflected subjects and exclusions. For world point X its virtual location is X − 2n((X−P)·n). Reflect directions without translation. A reflected point alone is insufficient for rendering.
2. Use a planar reflection camera and clip at the surface for a mirror. Exclude the surface from its own pass, limit recursion, handle handedness and test lettering with an asymmetric object. Use the supported renderer's reflected projection. A negative scale on the whole group can reverse winding, labels and anatomy.
3. For still water, begin from a geometrically correct reflection, then distort the sampling coordinates with a subtle normal field. Ripple only after impact. Refraction shows what is beneath the water, reflection shows the environment. Screen-space methods lose offscreen information. If a clue depends on it, render a separate pass.
4. For a supernatural reflection render another cast state at the story's time offset through the same reflected view. Share room landmarks. Exclude today's visitor from yesterday's plate. Confirm which props may appear and whether yesterday loops, freezes or follows the clock. A regular mirror helper alone cannot show a missing person.
5. For a physical change such as a letter becoming a bird, declare the invariant (red seal → red breast), pivot, silhouette before and after, trigger, mass or magical rule, contact shadow and settle. Animate the fold or conceal the mesh swap briefly behind an occluder. Keep the last visible velocity and world anchor. Check one frame on either side for duplicate props and reset shadows.

## Before handing off

Review the opening at quarter-second intervals, every extreme pose, every contact ±1 frame, and both sides of every cut. Label deliberate disorientation. Check that shadow, reflection, typography and out-of-focus background do not disclose the answer ahead of the narrator. The HTML review shows a plan. Actual framing, focus, collisions and reflections must be checked in the renderer.
