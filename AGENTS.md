# Agent instructions — African Legends Animation Studio

## Approved production workflow
The user supplies an episode topic. Draft the screenplay. The user edits/approves the screenplay. After approval, take responsibility for production: research culturally specific details, source and verify free licensed assets, create the shot plan, prepare rigs and animation, build scenes in Blender through Python, render through Modal where configured, edit and quality-check the finished vertical short. Do not repeatedly ask the user to manage technical tasks or approve routine shot-level decisions.

## Project-specific constraints
- Use existing free third-party assets; no custom modelling unless the user changes this rule.
- Preserve the approved African Legends: Storybook 3D style and character continuity.
- Do not use mannequin/T-pose characters or camera-only movement as animation.
- Do not claim a render, asset, animation or QA step succeeded without checking its output.
- Treat historical, religious and oral-tradition claims carefully; distinguish sources, regional variants and fictional dramatisation.
- Use the installed skills under `.agents/skills/` as craft guidance. The project brief and user-approved creative decisions override generic skill defaults.
- The installed helper scripts are third-party starting points, not production-ready by assumption. Check dependencies and run tests/preflight before integrating them into the Modal pipeline.
- Never commit secrets or request credentials in chat. Use configured GitHub/Modal secrets.
- Render low-cost previews first; use GPU only when needed and cost is understood.
- Deliver an MP4 plus project sources, asset credits and a concise QA report.

## Skill loading order for this project
1. `.agents/skills/procedural-blender-animation/SKILL.md` — overall Blender production gates.
2. `.agents/skills/three-d-body-animation/SKILL.md` and `.agents/skills/three-d-motion-principles/SKILL.md` — body performance, weight, timing, acting.
3. `.agents/skills/three-d-quality-review/SKILL.md` — independent visual and technical review.
4. `.agents/skills/shorts-story-script/SKILL.md` — short-form story and shot-list structure.
5. `.agents/skills/shorts-frame-design/SKILL.md` — vertical composition, typography and visual design.
6. `.agents/skills/video-editing/SKILL.md` — pacing, hooks, sound mix, finishing and export checks.

Use only the references relevant to the current production stage. Avoid importing unrelated engine stacks or assets without a specific need.
