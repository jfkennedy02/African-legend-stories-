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

## Agent skills

Curated project-local production skills are installed in `.agents/skills/`. See `.agents/skills/README.md` for the catalogue and licence notes. `AGENTS.md` defines the project-specific rules and the order in which compatible coding agents should use them. These are workflow instructions and helper scripts; they do not automatically install Blender, npm packages, Modal services, or third-party software.

## Current status

Episode 01 screenplay and shot breakdown are approved and committed. A public CC0 animated child-character GLB has been downloaded and structurally verified (one skinned mesh, 17 joints, 16 animation clips). A Modal CPU character-motion test has now rendered and been visually inspected: two imported skinned characters perform embedded running, idle and greeting clips in a 5-second vertical MP4. This is a technical proof only, not approved episode footage. The temporary performers wear modern clothing and are duplicate instances of one CC0 child asset; the environment and character designs still need substantial work. The previous mannequin-based smoke-test render remains rejected.
