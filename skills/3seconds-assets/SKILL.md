---
name: 3seconds-assets
description: Plan consistent reusable characters, backgrounds, props and graphic assets for lightweight 2D explainer videos.
---

# 3Seconds Assets

## Asset decision
- Draw text, captions, labels, charts and UI in the renderer so wording stays exact and editable.
- Keep the presenter and recurring characters as reusable layered assets; do not regenerate them for every scene.
- Use generated still images for detailed backgrounds or complex static props only when they improve the result.
- Avoid text baked into generated images. Add every title, number and subtitle in code.
- Prefer transparent PNG props and separate foreground, middle-ground and background layers.

## Consistency rules
- Lock character identity, clothing, proportions, palette and light direction across scenes.
- Use the same camera perspective for assets that share a scene; prefer flat/front or orthographic views.
- Trim transparent padding and use clear kebab-case filenames.
- Keep important character parts unobstructed and inside the 9:16 safe area.
- Create alternate expressions/poses from the same base character rather than unrelated redesigns.

## Prompt template
Describe: subject + pose/view + materials + palette + lighting + framing + transparent/solid background.
Style direction for paper-cut scenes: layered matte paper shapes, subtle fibre texture, slightly irregular cut edges, soft consistent shadows, restrained palette, clean silhouette, no text, no logo.

## Performance
- Reuse assets between scenes.
- Prefer code-drawn simple shapes over large generated images when quality is comparable.
- Resize assets to the actual render need; avoid unnecessarily huge files.
- Keep a fallback simple shape if an optional asset is missing.

## Final check
Confirm transparent edges, no unwanted text, consistent light/shadow, recognizable character silhouette, correct crop, and no overlap with captions or watermark.

Adapted from the asset-planning guidance in Papercut Explainer (MIT); rewritten for the Python/Pillow/FFmpeg renderer used in this repository.