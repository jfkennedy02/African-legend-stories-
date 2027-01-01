# Episode 01 — Production Breakdown

**Project:** African Legends: Storybook 3D  
**Episode:** My Brother Was Ṣàngó  
**Source screenplay:** `docs/episode01_screenplay.md`  
**Target:** 90-second vertical 9:16 short

## Production approach

Build a repeatable Blender-Python production pipeline, executed in Modal cloud jobs and versioned in GitHub. Use existing licensed assets only. No custom modelling. Every character asset must pass rig, deformation, animation and visual-fit checks before hero use.

## Shot plan

| Shot | Time | Framing / camera | Required action | Environment / effects | Audio |
|---|---:|---|---|---|---|
| 01A | 0–3s | Extreme close-up, low-angle push | Adult Ṣàngó holds a commanding still pose; cloth reacts to wind | Palace balcony, night storm, lightning reveal | Thunder hit, wind, low musical pulse |
| 01B | 3–10s | Medium-wide reveal then close-up | Ṣàngó looks over the people; cut to close face | Palace, distant crowd silhouettes, red textiles | Akin opening narration |
| 02A | 10–14s | Wide establishing tracking shot | Two boys sprint into frame through village lane | Yoruba settlement, huts/compounds, trees, people at work | Birds, market/village ambience |
| 02B | 14–18s | Side tracking medium shot | Young Ṣàngó races ahead, turns and calls back | Same lane; background activity | Dialogue, footsteps, laughter |
| 02C | 18–24s | Low medium two-shot | Ṣàngó clears branch; Akin stumbles; Ṣàngó stops and offers hand; both laugh | Dust and subtle foliage movement | Footsteps, stumble, dialogue |
| 03A | 24–30s | Wide-to-medium slow dolly | Boys sit on large tree roots overlooking village | Large existing tree asset, distant compounds | Ambient birds, soft music |
| 03B | 30–39s | Alternating close-ups / two-shot | Akin asks; Ṣàngó looks to horizon and answers confidently | Warm late-afternoon light | Dialogue and narration |
| 04A | 39–44s | Medium-wide over-the-shoulder | Older boy intimidates smaller child and takes belongings | Village path / market edge | Village ambience, tense music starts |
| 04B | 44–50s | Shot-reverse-shot | Ṣàngó steps between them; Akin warns him; bully shoves Ṣàngó | Keep all characters clearly staged | Dialogue, cloth/body contact |
| 04C | 50–55s | Close-up on Ṣàngó, then sky cutaway | Ṣàngó clenches fists; first subtle thunder; bully drops item and flees | Leaves begin to move, cloud shadow | Low rumble, short silence, running footsteps |
| 05A | 55–62s | Medium close two-shot | Akin looks to sky, then at Ṣàngó; Ṣàngó genuinely confused | Wind increases, dust and leaves | Dialogue, wind |
| 05B | 62–72s | Wide storm reveal then close reaction | Lightning flashes; Akin recoils; Ṣàngó holds his ground | Darkening sky, lightning, controlled rain optional | Thunderclap, narration |
| 06A | 72–80s | Quiet interior close-up | Akin lies awake, turns towards doorway as lightning flickers | Night compound interior, moon/storm spill | Night insects, distant thunder, narration |
| 06B | 80–90s | Silhouette-to-close-up push | Adult/older Ṣàngó stands alone; lightning reveals his face; cut to black | Storm horizon, red cloth in wind | Final narration, musical sting, thunder tail |

## Character and continuity requirements

### Akin
- Child version is the primary on-screen narrator in scenes 2–6.
- Alert, thoughtful, humorous and emotionally expressive.
- Child identity must remain recognisable across shots: face, hair, skin tone, proportions and clothing.
- Narration may be recorded separately; on-screen dialogue requires lip-sync or convincing mouth/face performance.

### Ṣàngó
- Child version in scenes 2–5; adult version in scenes 1 and 6.
- Child version should be recognisably related to adult design.
- Charismatic, athletic, competitive and expressive; early pride and temper should be visible without making him a villain.
- Red is a visual motif, but final royal costume and insignia must be checked against appropriate Yoruba sources.

### Supporting characters
- Older bully and smaller child must be distinct, rigged or animated through suitable existing motion assets.
- Background villagers should be staged with varied, subtle idle actions; avoid duplicated T-pose figures.

## Animation requirements

- Use genuine authored or motion-capture actions and retarget them to compatible rigs.
- Do not animate every bone with arbitrary sine waves as a substitute for locomotion.
- Required motion tests: walk, run, stop, turn, fall/stumble, get-up or hand-help interaction, sit, head/eye direction, talk, laugh, fist clench, recoil and natural idle.
- Check foot contact, sliding, knee/elbow deformation, hand contact and character-to-character spacing.
- Facial acting and dialogue lip-sync should be prioritised for close-ups.
- Use secondary motion only where supported by the rig or a suitable simulation (cloth, hair, leaves).

## Asset and cultural research gates

1. Record source, creator, exact licence, attribution, download version and permitted modifications for every asset.
2. Confirm asset download and inspect the actual file. A product-page claim is not proof that the downloadable file contains a rig or animations.
3. Research Yoruba settlement architecture, clothing, hairstyles, material culture, palace design and Ṣàngó iconography from credible Yoruba-specific sources.
4. Label fictional dramatic elements as dramatisation in production notes; do not invent historical certainty.
5. No custom modelling. If a suitable free asset is unavailable, search further or redesign staging around assets that exist.

## Render and QA gates

### Gate A — character proof
Render a short test showing two distinct child characters running, stopping, turning, interacting and showing facial expressions. Reject T-pose or camera-only motion.

### Gate B — scene proof
Render a 10–15 second continuous or edited test in a complete environment with correct lighting, ground contact, character actions and camera movement.

### Gate C — episode render
Render all six scenes at 9:16. Use low-cost preview settings first; only render final quality after visual QA.

### Gate D — final edit
Combine shots, narration, dialogue, sound effects, music, transitions and end card. Confirm timing, audio levels, no black/frozen frames, no broken textures and no watermarks.

## Delivery
- Final MP4, 9:16, H.264.
- Production project files and scripts.
- Asset manifest with attribution and licence records.
- Brief QA report noting any known limitations.

## Current technical blocker
The repository's previous Quaternius-based scene was rejected after visual inspection because the humanoid figures remained in T-pose and did not perform credible actions. Do not reuse that character as Akin or Ṣàngó. The current Modal entry point runs the old smoke-test script; it must not be treated as an episode render until a suitable character rig and actual motion source pass Gate A.
