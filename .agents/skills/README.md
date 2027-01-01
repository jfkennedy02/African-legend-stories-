# Installed production skills

These project-local Agent Skills were curated for African Legends: Storybook 3D and installed under `.agents/skills/`.

| Skill | Source | Purpose in this project |
|---|---|---|
| procedural-blender-animation | [remi-kailli/blender-procedural-animation-skill](https://github.com/remi-kailli/blender-procedural-animation-skill) | Main Blender film workflow, Python scene assembly, render gates, resumable renders and quality contracts. |
| three-d-body-animation | Same repository | Character locomotion, mocap retargeting, timing, weight, pose fidelity and golden poses. |
| three-d-motion-principles | Same repository | Acting, stops, laughter, head turns, hand gestures, contacts and readable action. |
| three-d-quality-review | Same repository | Independent motion, look, technical and artistic QA. |
| shorts-story-script | [ANVEAI/motion-pack](https://github.com/ANVEAI/motion-pack) | Short-form screenplay structure, beat timing, shot-list linting and narrative review. |
| shorts-frame-design | Same repository | Vertical frame composition, colour, typography, safe zones and design specifications. |
| video-editing | [kmilo93sd/agent-video-editor](https://github.com/kmilo93sd/agent-video-editor) | Hook/retention, pacing, transitions, sound effects, audio levels, colour and final review. |

## Installation and licence notes
- Canonical skill content and supporting references are stored under `.agents/skills/`. Seven Claude Code entry points are also installed under `.claude/skills/`; each points to the canonical skill so Claude Code can discover it natively. `AGENTS.md` and `CLAUDE.md` explain the project-specific loading order.
- MIT licence texts are preserved in `THIRD_PARTY_LICENSES/`.
- The skill documentation and helper scripts were copied selectively; the source repositories' media, sample characters, private reference videos and unrelated engine projects were not copied.
- No third-party npm/Python packages, cloud services or paid subscriptions were installed by this commit. Helper scripts still require dependency review and testing before production use.
- The separate `fahniazz/shorts-studio-skills` collection was reviewed but not installed wholesale: its main cartoon-short engine is tightly coupled to Three.js/Remotion and has project-specific rules that conflict with our Blender pipeline and approved story format. Its relevant portable ideas can be consulted, but we avoid adding a second competing animation engine.
- All generic skill guidance is subordinate to this project's constraints: no custom modelling, existing licensed assets first, Yoruba-specific research, stable characters, and actual animation verified in playback.
