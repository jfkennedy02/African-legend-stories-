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
