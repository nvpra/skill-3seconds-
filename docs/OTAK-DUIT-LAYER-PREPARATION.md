# OTAK DUIT Character Layer Preparation — Stage 2

Status: partial integration complete; 2D joint rigging remains blocked by source-art limitations.

## Repository inspection
- Remotion entry: `src/index.ts`
- Composition root: `src/Root.tsx`
- Main video: `src/Video.tsx`
- Character source assets: `public/character/`
- Remotion 4 and React 18 are already declared in `package.json`.

## Current Remotion presenter
- `src/Video.tsx` now uses the existing transparent PNG character sprites through Remotion's `Img` component instead of the old inline SVG presenter.
- `selectCharacterSprite()` chooses an existing full-body pose from Indonesian caption keywords (cheer, point, laptop, thinking, present); otherwise it uses `turnaround-front.png`.
- The complete sprite receives a subtle whole-body bob and tilt. This is 2D sprite motion, **not** independent limb articulation or a completed puppet rig.
- Audio mouth levels are still produced and passed into the presenter, but are intentionally not used to fake lip-sync by moving the whole character. Phoneme/viseme mouth animation remains unfinished and belongs to Stage 4.
- Existing camera, scene, and audio systems were not redesigned in this Stage 2 change.

## Asset inspection findings
- Existing full-body turnaround and pose sprites are usable as finished 2D character images.
- The 15 complete turnaround, pose, and expression PNGs were checked for pixel alpha: each contains fully transparent pixels (alpha 0) and anti-aliased pixels. The rendered preview shows no opaque rectangular source background around the front presenter.
- The six expression portraits are head-and-shoulder crops. Their facial scale and landmarks have not yet been measured against the full-body sprites, so they must not be overlaid as if they were aligned facial layers.
- The 37 numbered PNG components are separate crops, not a complete independently separated body. The preliminary map identifies facial features and hand gestures, but does not provide a verified torso, upper/lower arm, upper/lower leg layer set with common-canvas alignment.
- There are no reliable shoulder, elbow, wrist, hip, knee, or ankle pivot coordinates.
- The source package is not a layered PSD/Krita project and does not include a bone/skeleton rig.

## Completed in this update
1. Integrated existing complete transparent 2D sprites into the Remotion presenter.
2. Added caption-based selection among existing full-body poses without creating replacement artwork.
3. Added subtle whole-sprite movement while preserving the existing scene and camera structure.
4. Rendered a 5-second Remotion test and visually inspected the opening, middle, and ending frames.
5. Kept the previously published `output/OTAK-DUIT-Remotion.mp4` unchanged after the test render; the new test render remains in the GitHub Actions artifact.

## Remaining Stage 2 work
1. Obtain or prepare a clean layered master with separate transparent layers: rear hair, head/face base, eyes, brows, mouth shapes, torso/hoodie, upper/lower arms, hands, upper/lower legs, and shoes.
2. Keep all layers on one shared canvas and document measured pivot/anchor coordinates.
3. Build a simple 2D puppet rig from verified layers; do not guess pivots from the current cropped components.
4. Measure expression and mouth landmarks before implementing swaps.
5. Integrate the rig as a dedicated Remotion character component and validate framing and pose changes.
6. Test the required head, torso, arm, and leg motion before marking Stage 2 complete.

## Test evidence
- GitHub Actions run: [Remotion render test #29](https://github.com/nvpra/skill-3seconds-/actions/runs/47660453563) — completed successfully.
- Test artifact: `OTAK-DUIT-Remotion-test`.
- MP4 probe: H.264, 720×1280, 30 fps, AAC stereo, 5.013 seconds, 1,521,401 bytes.
- Audio probe: mean volume -20.1 dB, peak -5.9 dB.
- Opening, middle, and ending frames were visually inspected. The existing character is visible and framed in the scene; it still uses whole-image sprite movement rather than limb rigging.
- A successful build/render does not mean Stage 2 has passed.

## Stage 2 acceptance checks
- [x] Existing complete sprite assets integrated into Remotion.
- [x] Alpha transparency checked for complete pose/turnaround/expression sprites.
- [x] Five-second preview rendered and inspected.
- [ ] Clean layered body master available.
- [ ] Layer alignment and limb pivots measured.
- [ ] 2D puppet rig implemented and tested.
- [ ] Facial expression and mouth swaps aligned and tested.
- [ ] Natural independent body-part motion validated.

## Explicitly out of scope for this preparation
- No environment, camera, audio, subtitle, or production-stage changes.
- No 3D model or 3D skeletal system.
- No deletion or replacement of original character assets.
