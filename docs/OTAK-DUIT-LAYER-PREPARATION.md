# OTAK DUIT Character Layer Preparation — Stage 2

Status: preparation blocked by source-art limitations. No animation code changed.

## Repository inspection
- Remotion entry: `src/index.ts`
- Composition root: `src/Root.tsx`
- Main video: `src/Video.tsx`
- Character source assets: `public/character/`
- Remotion 4 and React 18 are already declared in `package.json`.

## Current presenter implementation
`src/Video.tsx` currently defines `Presenter` as an inline SVG illustration. It draws a generic presenter with gradients and a mouth ellipse whose height follows `mouthLevel`. It does not use the approved character sprites. Its apparent depth comes from SVG gradients and CSS transforms; it is not a real 3D model. This must not be presented as the approved 3D character.

## Layer-preparation findings
- The complete front/side/back and pose images are useful as finished 2D pose sprites.
- The six expression portraits are suitable candidates for whole-face expression swaps after scale/framing checks.
- The 37 numbered PNG components were inspected at the PNG-header level: all are RGBA PNGs (color type 6) and therefore contain an alpha channel. This confirms alpha-channel support, **not** that every background pixel is transparent or that edges are halo-free; pixel-level alpha/background inspection is still required before compositing.
- The 37 numbered components do not provide a complete, independently separated body. There are no reliable shoulder, elbow, wrist, hip, knee or ankle pivot coordinates.
- The source package is not a layered PSD/Krita project and does not include a bone/skeleton rig.

## Safe layered-character plan
1. Preserve all source files unchanged.
2. Obtain or create a clean layered master with separate transparent layers: rear hair, head/face base, left/right eyes, brows, mouth shapes, torso/hoodie, upper/lower arms, hands, upper/lower legs, shoes and front hair.
3. Keep all layers in one shared canvas with identical dimensions and documented pivot/anchor coordinates.
4. Create a simple 2D puppet rig from that master; do not guess pivots from the current cropped components.
5. Use existing complete pose sprites as temporary scene-blocking assets only, clearly identified as static 2D poses.
6. Once clean layers exist, integrate the character in a separate component and verify framing, expression swaps and mouth swaps in Remotion.
7. Only then proceed to motion/lip-sync validation.

## Acceptance checks before Stage 2 can pass
- Clean alpha edges, no brown rectangular backgrounds or halos.
- Matching head/body scale and stable identity across views.
- Layer alignment verified on a common canvas.
- All limb pivots explicitly measured.
- Expression and mouth swaps do not shift facial landmarks.
- Preview rendered and inspected in Remotion.
- No replacement or deletion of existing features before approval.

## Explicitly out of scope for this preparation
- No environment, camera, audio, subtitle or production-stage changes.
- No edits to `src/Video.tsx` yet.
- No claim of real 3D, skeletal animation or working lip-sync.
