# OTAK DUIT Character Design — Stage 2

Status: approved visual direction; sprite preparation progressed; Remotion integration and animation validation remain pending.

## Character identity
- Original young male chibi/anime presenter.
- Tousled dark-brown hair; large expressive brown eyes.
- Black hoodie with yellow hood lining, drawstrings and sleeve accents.
- Yellow brain emblem centered on the chest.
- Dark cargo trousers and black/white/yellow sneakers.
- Friendly, energetic, approachable educational presenter.

## Approved visual references
The approved model sheet is the source of truth for proportions, silhouette, outfit and palette. It contains front, side and back views, multiple poses, and expression references.

## Prepared sprite inventory
- Four turnaround sprites: front, front thumbs-up, side and back.
- Six expression portrait sprites: neutral, happy, surprised, angry, wink and shout.
- Five full-body pose sprites: cheer, point, present, laptop and thinking.
- Thirty-seven additional isolated atlas components retained as numbered, unclassified PNGs.
- Transparent PNG crops and a manifest/contact sheet are included in the prepared asset package.

## Important technical limitation
These are separated image sprites cropped from a generated atlas. They are not a skeletal rig, layered PSD, or independently animated face/body parts. The individual eye, eyebrow, mouth and hand components are retained but are not yet semantically mapped or registered to a face rig. Do not claim lip-sync or joint animation is implemented.

## Consistency rules
- Keep hairstyle, face shape, eye style, hoodie, emblem placement and palette consistent in every scene.
- Do not replace the character with the old SVG approximation.
- Expressions may change, but identity and proportions must not.
- Use the model sheet as reference when preparing separate animation assets.

## Production requirements still pending
- Add the prepared PNG sprites to the Remotion project assets.
- Replace the old SVG presenter only after confirming sprite sizing and scene framing.
- Map face components or create a suitable mouth/expression switching method.
- Validate expression changes and mouth movement against audio.
- Render and inspect a short test before marking Stage 2 complete.

## Scope
This document records the approved character design and current sprite-preparation state. It does not change the renderer, scene engine, camera engine, audio pipeline or other project architecture.
