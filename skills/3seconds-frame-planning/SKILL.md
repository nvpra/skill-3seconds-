---
name: 3seconds-frame-planning
description: Convert a voiceover and storyboard into timed visual events, camera framing and transitions for each scene.
---

# 3Seconds Frame Planning

## Timing first
- Use the final narration/audio duration as the source of truth.
- Split scenes on idea changes and natural pauses, never in the middle of a spoken word.
- Give each scene one clear visual message and one focal subject.
- Place important visual events on stressed words or meaningful audio beats.
- Keep the presenter visible when they are speaking; move supporting graphics around the presenter, not over them.

## Event density
- Plan roughly 2–4 readable visual events per short scene, plus subtle idle motion when appropriate.
- A meaningful event can be a prop entrance, expression change, gesture, number reveal, chart change or camera move.
- Avoid changing every element at once. Let the viewer understand each event.
- Give major movement anticipation, a clear action and a small follow-through.

## Camera plan
For every scene specify:
1. Shot size: wide, medium or close-up.
2. Angle: front, left three-quarter or right three-quarter.
3. Movement: static, slow push, pan, tilt or pull-back.
4. Focal subject and safe caption area.
5. The audio cue that triggers the change.

Vary angles only when the narration changes thought or emphasis. Keep the direction and screen position continuous when cutting between related shots.

## Transition plan
- Prefer clean cuts for ordinary idea changes.
- Use slide, paper wipe, zoom or whip only when the movement supports the narration.
- Keep transitions short and do not cut off speech.
- Preserve audio continuity and keep subtitles timed to the original voice track.

## Frame sheet
For each scene record:
- start/end time
- narration phrase
- shot size and camera angle
- presenter pose/expression
- supporting prop/action
- visual event timestamps
- caption safe zone
- transition in/out
- sound effect cue, if needed

## QA
Check the first frame, every cut, each major event and the last frame. Verify no blank gaps, no sudden crop, no presenter obstruction, no text collision and no timing drift.

Adapted from Papercut Explainer's storyboard and frame-breakdown practices (MIT); renderer-specific implementation remains Python/Pillow/FFmpeg.