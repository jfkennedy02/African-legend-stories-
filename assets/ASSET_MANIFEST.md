# Asset Manifest

Record every third-party asset before it enters the production.

| Asset | Creator | Source URL | Exact licence | Attribution required? | Commercial use allowed? | Modifications allowed? | Download/version | Planned adaptation |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

## Selection rules
- Prefer stylised assets with clean topology and usable UVs.
- For characters, prioritise compatible humanoid rigs or models that can be reliably rigged.
- Check the exact licence on the asset page; platform-wide assumptions are not enough.
- Keep screenshots or copies of licence evidence where permitted.
- Do not use an asset in a commercial release unless its licence permits that use.
- Adapt generic assets thoughtfully; do not label them culturally authentic without research.

## First environment asset shortlist (CC0)

These assets have been reviewed for download format and licence. They are set-dressing candidates; they are not evidence that the exact historic Yoruba settlement architecture has been reconstructed.

| Asset | Creator/source | Source URL | Exact licence | Attribution required? | Commercial use allowed? | Modifications allowed? | Format/details | Planned adaptation |
|---|---|---|---|---|---|---|---|---|
| African Round Hut | Mint | https://mint.gg/free-3d-models/african-round-hut | CC0 1.0 Universal | No | Yes | Yes | GLB, 18,658 triangles, 3 embedded textures | Background compound; recolour/adjust after cultural review |
| Low-Poly Savanna Acacia Tree | Kenney via Mint | https://mint.gg/free-3d-models/low-poly-savanna-acacia-tree | CC0 1.0 Universal | No (credit appreciated) | Yes | Yes | GLB, 215 triangles, 2 materials | Distant landscape silhouette and tree clusters |
| Low-Poly Tall Palm Tree | Mint | https://mint.gg/free-3d-models/low-poly-tall-palm-tree | CC0 1.0 Universal | No | Yes | Yes | GLB, 336 triangles, 2 materials | Tropical foliage dressing where botanically appropriate |
| Cartoon Stylized Tree | Mint | https://mint.gg/free-3d-models/cartoon-stylized-tree | CC0 1.0 Universal | No | Yes | Yes | GLB, 19,048 triangles, 3 embedded textures | Stylised foreground/background tree dressing |
| Mango Tree | Mint | https://mint.gg/free-3d-models/mango-tree | CC0 1.0 Universal | No | Yes | Yes | GLB, 19,430 triangles, 3 embedded textures | Optional orchard/compound prop after composition review |
| Poly Haven models, textures and HDRIs | Poly Haven and contributing artists | https://polyhaven.com/ | CC0 | No (credit appreciated) | Yes | Yes | Multiple formats | Ground, clay, wood, vegetation and lighting materials |

### Import and verification status
- The Blender scene script now downloads the African Round Hut, low-poly Acacia, low-poly Palm and Cartoon Stylized Tree GLBs at render time.
- This is code committed to GitHub; actual successful downloads/imports/rendering still need confirmation from the next Modal run.
- The asset host's published download and CC0 terms were checked during setup. Keep a copy of this manifest with the project.
- Generic African hut models must remain visual placeholders until Yoruba architectural references confirm their suitability for the episode's specific region and period.


## Asset-first hero and market imports (2027-01-01)

| Asset | Creator/source | Source URL | Exact licence | Attribution required? | Commercial use allowed? | Modifications allowed? | Format/details | Planned adaptation |
|---|---|---|---|---|---|---|---|---|
| Superhero Male / Universal Base Characters Standard | Quaternius; GLB mirror hosted by programasweights/avatar | https://quaternius.com/packs/universalbasecharacters.html ; https://github.com/programasweights/avatar/blob/main/public/assets/character.glb | CC0 1.0 Universal (original Quaternius pack; licence file preserved in mirror) | No | Yes | Yes | Rigged GLB, approx. 741 KB; existing humanoid armature | Temporary imported hero base for Akin and Ṣàngó; only existing materials, transforms and skeleton animation may be adjusted |
| Wooden Market Stall | Mint | https://mint.gg/free-3d-models/wooden-market-stall | CC0 1.0 Universal | No | Yes | Yes | GLB, embedded PBR materials | Market set dressing |
| Colonial Earthenware Pot | Smithsonian scan via Mint | https://mint.gg/free-3d-models/colonial-earthenware-pot | CC0 1.0 Universal | No | Yes | Yes | GLB, static, textured | Generic pottery silhouette only; not represented as Yoruba-specific historic pottery |
| African Round Hut | Mint | https://mint.gg/free-3d-models/african-round-hut | CC0 1.0 Universal | No | Yes | Yes | GLB | Background compound architecture; verify regional/period suitability before final cultural claims |
| Low-Poly Savanna Acacia Tree | Kenney via Mint | https://mint.gg/free-3d-models/low-poly-savanna-acacia-tree | CC0 1.0 Universal | No (credit appreciated) | Yes | Yes | GLB | Distant vegetation |
| Low-Poly Tall Palm Tree | Mint | https://mint.gg/free-3d-models/low-poly-tall-palm-tree | CC0 1.0 Universal | No | Yes | Yes | GLB | Tropical foliage |
| Cartoon Stylized Tree | Mint | https://mint.gg/free-3d-models/cartoon-stylized-tree | CC0 1.0 Universal | No | Yes | Yes | GLB | Stylised vegetation |

### Asset-first pipeline status
- Replaced the previous hand-built hero-character geometry and procedural market stall with imports of existing third-party GLB assets.
- The new render script imports the Quaternius rigged character GLB and animates its existing armature; it does not create character meshes or skeletons.
- The environment and market props are imported from CC0 GLB sources. The ground plane is only a simple render surface.
- This commit is not yet a verified render. The next Modal run must confirm all downloads, imports, armature animation, composition and video output before it is considered successful.


## Visual QA — 2027-01-01: current hero asset rejected

The 4.04-second MP4 from GitHub Actions run 53187878446 was downloaded and frame-inspected. The hero and background humanoids render in a rigid arms-out/T-pose. They do not show usable walking, acting, or interaction. The render also has a flat blue-grey world background with no visible sky/HDRI. **Do not use this current Quaternius GLB mirror as Akin/Ṣàngó or background villagers.** Keep the downloaded huts, trees and pottery as provisional set-dressing only; review their quality and cultural fit before final use.

## Better character candidates — pending file-level verification

| Candidate | Creator/source | Source | Evidence and licence | Status |
|---|---|---|---|---|
| Tebogo | Introspective Mnisi via Blendkit | https://www.blendkit.com/asset-gallery-detail/e72a7d03-7e0f-45cc-81a1-2376255e7166/ | Free Plan asset; stylised African male character described as rigged; Blender 3.6+; 32,402 polygons; 2.3 MiB; Royalty Free. Blendkit says Royalty Free permits commercial use and derivative works but not resale of the model as a model/asset pack. | First-choice hero candidate; must download original .blend and inspect rig controls, skin weights, facial rig and included actions before adoption. |
| A rigged, animated Black African male character | Maggadog via Sketchfab | https://sketchfab.com/3d-models/a-rigged-animated-black-african-male-character-6507aba4e704464086e3ff528e3635e2 | 47.9k triangles; facial/body singing animation; CC BY attribution required. | Secondary candidate; inspect actual downloadable archive and action quality before adoption. |
| African Dandy - Rigged | Tony Flanagan via Fab | https://www.fab.com/listings/f0667eea-a1e9-4825-9e31-683fd1957c0f | Free listing; Blender/GLB/glTF/USDZ; tags include animated, walk cycle, walk and rigged; listing licence terms need to be opened and verified before use. | Possible supporting/background character; visual/cultural fit and licence need verification. |
| Introspective | Daydreams Creative Studios via Fab | https://www.fab.com/listings/e2b82cf9-5b25-4d4d-9ada-6fac14f1840a | Free listing; stylised Black male with dreadlocks, rigged; Blender format; licence terms need verification. | Candidate; inspect before adoption. |

## Animation source
Adobe Mixamo is free with an Adobe ID. Adobe's FAQ explicitly permits its characters and animations in films and other personal/commercial/non-profit projects. It provides humanoid auto-rigging and a library of motion-captured animations. Use only after a compatible character is obtained and rigged; do not replace actual animation with arbitrary bone-angle oscillation. Source: https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html

## Sky and lighting
| Asset | Creator/source | Source | Licence | Status |
|---|---|---|---|---|
| Kloofendal 48d Partly Cloudy (Pure Sky) HDRI | Greg Zaal; sky edit Jarod Guest via Poly Haven | https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky | CC0 | Preferred visible sky and natural outdoor lighting candidate; use appropriate resolution for CPU rendering. |
| Resting Place HDRI | Sergej Majboroda via Poly Haven | https://polyhaven.com/a/resting_place | CC0 | Alternative environmental lighting reference; may include scenery that should not appear as the actual Yoruba village. |

## New acceptance gate for characters
Do not accept an imported character merely because it loads. Before hero use, inspect the original file and confirm:
1. A real humanoid armature with named, connected spine, neck, head, clavicle, upper/lower arms, hands/fingers, pelvis, thighs, calves and feet.
2. Correct skin weights and deformation at shoulders, elbows, hips and knees.
3. Neutral A-pose/T-pose is only the starting pose; actual idle, walk, run, turn, gesture and interaction actions must be test-played.
4. Feet make ground contact; no sliding, hovering or knee collapse.
5. Facial rig or facial blend shapes are available if required for close dialogue.
6. Character design is visually suitable for the stylised African Legends series and can be adapted with existing external clothing/props without modelling new geometry.
7. Exact source, creator, licence and attribution are recorded.

No new custom character, prop, tree, building or environment modelling is authorised. Use existing downloadable assets only. Minor material/transform/rig retargeting and scene assembly are allowed.


## Blendkit download access test — 2027-01-01
- Tebogo's public asset page identifies it as a free, rigged stylised African male character, Blender 3.6+, 32,402 polygons, 2.3 MiB, Royalty Free.
- A direct metadata request to Blendkit's API from a GitHub-hosted cloud runner returned HTTP 403. No character file was downloaded, and the character has not been integrated or tested.
- The repository now contains a diagnostic probe. The next viable route is the official Blendkit add-on in an authorized Blender session or an approved browser session; do not pass passwords or API tokens through chat.


## Free African character rig probe — 2027-01-01

Three CC0 GLB downloads from Mint were tested by reading their glTF structure (not merely trusting the listing):
- African King in Royal Robes: HTTP 200, 2,505,560 bytes, 1 mesh node, **0 skins, 0 animations**.
- African Man in Traditional Dress: HTTP 200, 1,477,484 bytes, 1 mesh node, **0 skins, 0 animations**.
- Zulu Warrior Character: HTTP 200, 1,711,428 bytes, 1 mesh node, **0 skins, 0 animations**.

All three are confirmed static mesh files and are rejected as hero characters in their current form. Their CC0 status does not make them animated. Do not import them into the hero scene as if they were rigged.

## Additional rigged candidates discovered — pending download and file inspection

| Candidate | Creator/source | Source | Published evidence | Licence / restrictions | Decision |
|---|---|---|---|---|---|
| Introspective (African man with dreadlocks) | hilindelani via CGTrader | https://www.cgtrader.com/free-3d-models/character/man/introspective | Free 24.6 MB native BLEND; page lists Rigged, textures and materials; FBX 15.4 MB and GLTF 39.2 MB exchange formats; 94,774 polygons. | Royalty Free License marked “no AI”; inspect complete licence terms before any use in AI-assisted production or commercial release. | Strong next download candidate because native Blender file is offered and rigged status is explicit. Must inspect face, proportions, skeleton and license. |
| Stylized African Male | Shockwave7 via Sketchfab | https://sketchfab.com/3d-models/stylized-african-male-dd7ae3a7ea124952a513d85b94be30a8 | Stylised low-poly African male; listing says free use; tags include rigged. | Free Standard; marked NoAI. Confirm exact allowed use and whether it actually includes a usable rig before adoption. | Visual style may fit; not yet proven rigged at file level. |
| Cartoon Black Boy Character (rigged) | Canino3d via Sketchfab | https://sketchfab.com/3d-models/free-stylized-cartoon-game-boy-character-rigged-92b4b22d14194be191c0df00f6e62b3d | Cartoon character; listing states skeleton and 100+ facial blendshapes; FBX/MA/OBJ formats. | CC BY; attribution required. Confirm commercial terms and download availability. | Potential young Akin/child-version candidate; not an adult Ṣàngó substitute. |
| Black African male with facial/body animation | Maggadog via Sketchfab | https://sketchfab.com/3d-models/a-rigged-animated-black-african-male-character-6507aba4e704464086e3ff528e3635e2 | 47.9k triangles; listing says facial and body animation. | CC BY; attribution required. | Candidate for adult role if visual style and animation quality fit. |
| Black Guy (Mixamo rigged) | Veterock via Sketchfab | https://sketchfab.com/3d-models/black-guy-c8e265cee2144247b2e0cc05e29f76c2 | Mid-poly; listing says rigged in Mixamo. | CC BY; attribution required. | Backup rig test only; contemporary styling may not suit the period. |

### Next character workflow
1. Prioritise the CGTrader Introspective native BLEND and the Maggadog/Canino3d Sketchfab downloads for actual file access.
2. Inspect armature hierarchy, skin weights, materials, facial controls and included animation actions in Blender headless.
3. Run a short test animation with walk, run, turn, arm gesture and facial expression; inspect rendered frames for deformation and foot contact.
4. Only after passing these checks, dress/prop and stage the character using existing licensed assets. No custom modelling.


## Further rigged character search — 2027-01-01

Additional public listings checked:
- Maggadog, “A rigged, animated black African male character” (Sketchfab): https://sketchfab.com/3d-models/a-rigged-animated-black-african-male-character-6507aba4e704464086e3ff528e3635e2 . Listing describes facial and body singing animation; CC BY attribution required. Promising for a technical animation test, but modern styling and singing-specific actions may not fit Ṣàngó. Downloadable file still needs inspection.
- Shockwave7, “Stylized African Male” (Sketchfab): https://sketchfab.com/3d-models/stylized-african-male-dd7ae3a7ea124952a513d85b94be30a8 . Listing says Free Standard and marks the asset NoAI. Do not use in a generative-AI workflow unless exact terms and intended workflow are confirmed; rig status is not file-verified.
- MotionStudioArts, “Black Lowpoly Character Rigged For UE4” (Sketchfab): https://sketchfab.com/3d-models/black-lowpoly-character-rigged-for-ue4-a76c754f01c44e36915b96609788168d . Listing says rigged in AutoRig Pro and CC BY; attribution required. Could be a rig/animation test candidate, but its contemporary DJ styling is not suitable as Ṣàngó without a permitted clothing solution.
- KingMajor, “Stylized Male Character (IK Rig & Face Rig)” (Sketchfab): https://sketchfab.com/3d-models/stylized-male-character-ik-rig-face-rig-7166314022fa454793ca729343468bef . Listing describes IK and facial rig; CC BY attribution required. Visual fit and downloadable archive still need inspection.
- CGTrader “Introspective”: https://www.cgtrader.com/free-3d-models/character/man/introspective . Free native BLEND, listed as rigged, but licence is Royalty Free (no AI). Exclude from any use that could conflict with its NoAI restriction; do not make it a production dependency.
- CGTrader “African Man Stylized Rigged”: https://www.cgtrader.com/3d-models/character/man/character-african-man-stylized-401090f2-ae28-4377-a4a8-0e87286debbc . Strong visual/technical description, including facial controls, but it is paid and Royalty Free (no AI); not compatible with the current free-assets-only requirement.

### Production decision
Do not buy assets or start a paid subscription. Continue with free assets whose licences permit the intended use. The Maggadog and KingMajor Sketchfab listings are the next CC BY technical candidates; confirm exact download access and inspect the files before any production use. If a platform requires account-authorized download, pause rather than requesting credentials in chat or bypassing its access controls.


## Character search update — 2027-01-01

Further listings were checked. These are leads only; none has been downloaded or integrated in this update.

| Candidate | Creator/source | Listing evidence | Licence / access | Decision |
|---|---|---|---|---|
| Free Stylized Male Character with Facial Rig | Jonniekomen via CGTrader — https://www.cgtrader.com/free-3d-models/character/man/free-stylized-male-character-fully-rigged-3d-model-for-blender | Free native BLEND, 14.3 MB; listing describes body and facial rigs, PBR textures and materials; published 2026-11-06. | Royalty Free marked “no AI”; do not use in this AI-assisted production unless the creator/platform explicitly confirms the intended workflow is permitted. | Excluded for now despite promising rig description. |
| African Merchant | Introspective Mnisi via Blendkit — https://www.blendkit.com/asset-gallery-detail/0f6ed285-cf56-485a-8aea-37c932e4d2fa | Listing describes rigged production-ready character and one walk-cycle animation; 43,205 polygons; 84.9 MiB. | Full Plan only; not available under the free plan. | Do not use; paid access conflicts with free-only constraint. |
| Black Guy (Mixamo-rigged) | Veterock via Sketchfab — https://sketchfab.com/3d-models/black-guy-c8e265cee2144247b2e0cc05e29f76c2 | Mid-poly model; listing says rigged in Mixamo; 290.7k triangles. | CC BY; attribution required. | Backup technical candidate; contemporary appearance and high polygon count need review. |
| Black Guy 2 (Mixamo-rigged) | Veterock via Sketchfab — https://sketchfab.com/3d-models/black-guy-2-f97bc210a62d4457a9f039f1c05f872a | Mid-poly model; listing says rigged in Mixamo; 184k triangles. | CC BY; attribution required. | Backup technical candidate; contemporary appearance needs review. |
| Young Black Man Character | noisychain via Sketchfab — https://sketchfab.com/3d-models/young-black-man-character-efd0a961bc704668b0a1fdf8f2d96606 | Low-poly, full rig and blend shapes described; 15.1k triangles. | CC BY; attribution required. | Potential lightweight rig test; visual style and downloadable file remain unverified. |
| Free Animated Male Character in Blender | gbarzu via Sketchfab — https://sketchfab.com/3d-models/free-animated-male-character-in-blender-c1ab1ccbd3d74291a70e7c54787cce96 | Blender-made, fully rigged with some animations; 57.8k triangles. | CC BY; attribution required. | Possible animation pipeline test, but not confirmed as African character or period-appropriate. |

### Current next step
The strongest free visual/rig leads remain Tebogo (Blendkit free plan), Maggadog (Sketchfab CC BY), Canino3d's cartoon boy (Sketchfab CC BY), and KingMajor's IK/face-rig model (Sketchfab CC BY). Actual download, file inspection and animation tests remain outstanding. No new character has passed the production acceptance gate.


## 2027-01-01 — BlendSwap Etalolo access test (verified)

- Public asset page: https://blendswap.com/blend/19705 (page HTTP 200; title “Very Bad Kid”). Listing describes Etalolo as a rigged African cartoon-style boy and states CC-BY.
- Automated public-download probe: GitHub Actions run https://github.com/jfkennedy02/African-legend-stories-/actions/runs/53197472499 completed successfully as a test, but the actual model download endpoint returned HTTP 403 and HTML rather than a .blend/.zip file.
- No model bytes were downloaded; no artifact exists. Do not mark Etalolo as acquired or tested in Blender. The 403 is an access restriction; do not bypass it.
- Result: promising child-Akin candidate visually/description-wise, but blocked pending an authorised account/browser download or a different openly downloadable rigged asset.


## 2027-01-01 — Additional child-character review

### Canino3d cartoon Black boy — promising, not yet acquired
- Official listing: https://sketchfab.com/3d-models/free-stylized-cartoon-game-boy-character-rigged-92b4b22d14194be191c0df00f6e62b3d
- Listing identifies a high-quality cartoon Black boy, rigged and ready for animation, with more than 100 facial blendshapes and high-quality textures.
- Licence shown on the listing: Creative Commons Attribution (CC BY); creator attribution is required.
- The public listing includes a “Download 3D Model” control. The model page and download archive could not be retrieved through the available web session, so no model bytes have been acquired and no Blender inspection has occurred.
- Decision: strongest child-Akin lead so far. Use only after obtaining the original archive through the official Sketchfab download flow, recording creator attribution, and testing its rig and facial controls in Blender.

### TurboSquid Cartoon Young Boy Rigged — rejected for character identity
- Listing: https://www.turbosquid.com/3d-models/cartoon-young-boy-rigged-model-2429764
- The free listing describes a Blender 4.3 model with 47,697 polygons, Auto-Rig Pro IK/FK rig, 18 facial expressions, 7 eyebrow shapes, 10 mouth poses and 41 hand gestures. It is under TurboSquid's Standard License.
- Preview images show a very pale-skinned child with short light hair, a modern black hoodie and blue trousers. This does not meet the African child character design requirement for Akin.
- Decision: reject for the series, despite the strong technical feature list. Do not try to pass it off as culturally suitable by simply recolouring its skin.

### Access and production status
- No new character archive was downloaded in this review.
- No new character has passed Blender file inspection or the animation acceptance gate.
- The next legitimate route for the Canino3d candidate is an account-authorised download from its official Sketchfab page. Do not bypass the platform's access controls or share account passwords/tokens in chat.


## 2027-01-01 — Animated child character acquired and verified

### Mint Black Boy Character — animated GLB
- Official asset page: https://mint.gg/free-3d-models/black-boy-character
- Separate animated download endpoint: https://mint.gg/api/moving-packs/free/black-boy-character
- Licence: CC0 1.0 Universal; commercial use and modifications permitted; no attribution required.
- The static GLB on the same page is unrigged. The separate free animated GLB is different and includes a 17-bone skeleton and 16 embedded motion clips.
- Public download was retrieved successfully by GitHub Actions run 53198962742. The 1,869,520-byte GLB was extracted from artifact 18424143889 and independently inspected.
- File inspection confirms: 1 skinned mesh, 1 skin, 17 joints, 16 animation clips. Clip names include walk, idle-subtle, jog, sprint, jump-2, greeting, and others.
- Verified clip channels: 18 channels per clip.
- Decision: approved as a **temporary child-character motion-test asset**. It is not yet the final Akin design because its everyday modern clothing and visual style need adaptation through existing permitted assets. Do not present it as the final Yoruba-period character.
- Source and licence: https://mint.gg/free-3d-models/black-boy-character

### Episode 01 motion-test run
- Added `blender/episode01_motion_test.py`, `modal_episode01_test.py`, and `.github/workflows/episode01-animation-test.yml`.
- The test imports the actual GLB twice and uses its embedded jog/idle/greeting animation clips on the existing rig. Root movement is separately keyed to stage an approach and stop.
- GitHub Actions run 53199109502 started a Modal CPU render. Final MP4 and visual QA are pending; this is not yet an accepted render.


## Animated character motion proof — 2027-01-01

| Asset | Creator/source | Source URL | Exact licence | Attribution required? | Commercial use allowed? | Modifications allowed? | Format/details | Planned adaptation |
|---|---|---|---|---|---|---|---|---|
| Black Boy Character (animated GLB) | Mint | https://mint.gg/free-3d-models/black-boy-character | CC0 1.0 Universal | No | Yes | Yes | Animated GLB, 1 skinned mesh, 17 joints, 16 embedded motion clips; downloaded file structurally inspected | Temporary motion-test performer only. Modern T-shirt, shorts and trainers are not suitable as final ancient Yoruba characters. |

### Motion test result
- GitHub Actions run 53199109502 completed successfully; Modal CPU render produced episode01_motion_test.mp4 (540×960, 24 fps, 120 frames / 5 seconds).
- The rendered MP4 was downloaded and inspected at multiple timestamps. Two imported skinned characters visibly change from running/approaching to facing one another and gesturing. This is the first verified real-character motion proof after the rejected mannequin test.
- This is a technical proof, not approved episode footage. The two performers are duplicate instances of the same modern-clothed child asset; the background composition is sparse and does not yet meet the storybook Yoruba village art direction.
- Next iteration improves the imported environment framing, visible vegetation, sky and ground material while the final hero-character search continues.
