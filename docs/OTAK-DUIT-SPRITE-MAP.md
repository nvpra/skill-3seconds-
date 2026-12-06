# OTAK DUIT Sprite Mapping — Stage 2

Status: preliminary visual classification; not yet approved as an animation rig.

## Source and constraints
- Source branch: `remotion-migration`
- Source folder: `public/character/`
- Keep every original PNG and the ZIP archive unchanged.
- The sprites are 2D image crops. They are not a 3D model, skeletal rig, or complete layered character file.
- Numbered files remain named `part-00.png` through `part-36.png`; do not rename them until the mapping is validated.

## Preliminary component map

| Files | Visual identification | Confidence / intended use |
|---|---|---|
| part-00 | Curved eyebrow | High; face component |
| part-01, part-02 | Large eye variants | High; face component |
| part-03, part-07, part-08, part-15 | Eye variants | High; face component |
| part-04, part-05, part-06 | Eyebrow variants | High; face component |
| part-11, part-13 | Narrow/angled eye variants | High; face component |
| part-09, part-10, part-12, part-22 | Open mouth variants | High; mouth switching candidates |
| part-14 | Closed mouth | High; mouth switching candidate |
| part-16 | Small skin-tone shape; exact role unclear | Low; leave unassigned |
| part-17, part-19 | Hand gestures | High; hand overlay candidates |
| part-18 | Pointing hand | High; hand overlay candidate |
| part-20 | Open/presenting hand | High; hand overlay candidate |
| part-21, part-23 | Thumbs-up hands | High; hand overlay candidates |
| part-24 | V-sign hand | High; hand overlay candidate |
| part-25 | Closed fist | High; hand overlay candidate |
| part-26 | Pointing hand | High; hand overlay candidate |
| part-27 | Raised/open hand | High; hand overlay candidate |
| part-28, part-30 | Full-body seated illustrations | High; fixed-pose sprites, not joint-rig parts |
| part-29, part-31, part-32, part-33, part-34, part-36 | Sleeve/arm/clothing fragments | Medium; context-dependent, do not assemble yet |
| part-35 | Arm/sleeve with hand fragment | Medium; context-dependent |

## Existing complete sprites
- Turnarounds: front, front thumbs-up, side, back.
- Expressions: neutral, happy, surprised, angry, wink, shout.
- Poses: cheer, point, present, laptop, thinking.

## Safe implementation direction
1. Use complete pose/turnaround sprites for initial scene blocking.
2. Use expression portraits as whole-face swaps until alignment is measured.
3. Test mouth variants as discrete swaps only after checking identical face scale and mouth placement.
4. Do not animate individual limbs by guessing pivot points from these crops.
5. Build a proper layered character asset or manually prepare a measured 2D puppet rig if joint animation is required.
6. Preserve the existing character identity, clothing, proportions and color palette.

## Validation still required
- Inspect alpha/transparency and image dimensions for every crop.
- Measure face landmarks and confirm mouth/eye alignment across variants.
- Identify the exact role of part-16 and the sleeve fragments.
- Verify sprite framing in Remotion with a short visual test.
- Do not mark Stage 2 complete until visual consistency and required animation behavior have been tested.
