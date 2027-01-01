# Claude Code project instructions

Read `AGENTS.md` first. This repository contains Claude Code skill entry points under `.claude/skills/` and canonical skill content plus references under `.agents/skills/`. Load the relevant skill and its references before planning or executing production work. The Claude entry points point to the canonical files; do not treat them as separate implementations.

For African Legends animation, use this order:
1. `.agents/skills/procedural-blender-animation/SKILL.md`
2. `.agents/skills/three-d-body-animation/SKILL.md`
3. `.agents/skills/three-d-motion-principles/SKILL.md`
4. `.agents/skills/three-d-quality-review/SKILL.md`
5. `.agents/skills/shorts-story-script/SKILL.md`
6. `.agents/skills/shorts-frame-design/SKILL.md`
7. `.agents/skills/video-editing/SKILL.md`

These skills are guidance and helper code, not a promise that their original dependencies are installed. Audit compatibility with the existing Blender + Modal pipeline before running any helper. Preserve the user's project-specific constraints in `AGENTS.md`; do not follow third-party defaults that conflict with them.
