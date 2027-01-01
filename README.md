# African Legends Animation Studio

A phone-friendly, open-source production workspace for a cinematic African legends storytelling series.

## Production direction

- Vertical 9:16 YouTube Shorts.
- Stylised, expressive storybook 3D rather than photorealism.
- Culturally grounded settings, clothing, props, and character design.
- Character continuity across childhood and adult versions.
- Natural body mechanics, grounded foot contact, expressive faces, secondary motion, cinematic camera movement, and layered sound.
- Clearly distinguish documented tradition, regional variants, and fictional dramatic choices.

## Episode 01: My Brother Was Ṣàngó

A fictional first-person narrator, Akin, remembers growing up alongside Ṣàngó. The brother relationship is a dramatic adaptation and must not be presented as documented history without supporting tradition-specific research.

## Technical approach

- Blender for 3D scene construction, rigging, animation, and rendering.
- Modal for optional cloud rendering and pipeline jobs.
- GitHub for source scripts, production documentation, and asset manifests.

Start with a low-cost CPU pipeline smoke test. Benchmark GPU rendering only after reviewing the expected cost. Never commit API tokens, passwords, or other secrets.

## Repository layout

- `blender/`: Blender Python scene and pipeline scripts.
- `docs/`: production brief and continuity decisions.
- `assets/ASSET_MANIFEST.md`: asset sources, licence evidence, and adaptation notes.
- `modal_app.py`: optional cloud-rendering entry point.

## Current status

The initial repository scaffold is being established. The first scene test is a technical blockout, not a final character animation or culturally approved environment.
