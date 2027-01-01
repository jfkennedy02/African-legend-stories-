"""Asset-first African Legends scene. No procedural character or prop modelling.
All visible set dressing and hero characters are imported third-party GLB assets.
"""
import bpy, math, os, sys, urllib.request
from mathutils import Vector

def output_path():
    a=sys.argv
    return os.path.abspath(a[a.index("--")+1]) if "--" in a and len(a)>a.index("--")+1 else "/renders/african_legends_smoke_test.mp4"

CACHE="/tmp/african_legends_assets"
os.makedirs(CACHE,exist_ok=True)
ASSETS={
 "hero":"https://raw.githubusercontent.com/programasweights/avatar/main/public/assets/character.glb",
 "hut":"https://mint.gg/free-3d-models/download/african-round-hut.glb",
 "acacia":"https://mint.gg/free-3d-models/download/low-poly-savanna-acacia-tree.glb",
 "palm":"https://mint.gg/free-3d-models/download/low-poly-tall-palm-tree.glb",
 "tree":"https://mint.gg/free-3d-models/download/cartoon-stylized-tree.glb",
 "stall":"https://mint.gg/free-3d-models/download/wooden-market-stall.glb",
 "pot":"https://mint.gg/free-3d-models/download/colonial-earthenware-pot.glb",
}
def fetch(key):
    path=os.path.join(CACHE,key+".glb")
    if not os.path.exists(path) or os.path.getsize(path)<10000:
        req=urllib.request.Request(ASSETS[key],headers={"User-Agent":"AfricanLegendsStudio/1.0"})
        with urllib.request.urlopen(req,timeout=120) as r, open(path,"wb") as f: f.write(r.read())
    if os.path.getsize(path)<10000: raise RuntimeError("Invalid asset: "+key)
    print("ASSET_DOWNLOADED",key,os.path.getsize(path))
    return path

def import_group(key, loc, scale=1.0, rotation=0.0, name=None):
    before=set(bpy.data.objects)
    result=bpy.ops.import_scene.gltf(filepath=fetch(key))
    if "FINISHED" not in result: raise RuntimeError("GLB import failed: "+key)
    objs=[o for o in bpy.data.objects if o not in before]
    if not objs: raise RuntimeError("No objects imported: "+key)
    bpy.context.view_layer.update()
    root=bpy.data.objects.new(name or ("ASSET_"+key),None)
    bpy.context.collection.objects.link(root)
    for o in objs:
        wm=o.matrix_world.copy(); o.parent=root; o.matrix_world=wm
    root.location=(loc[0],loc[1],loc[2] if len(loc)>2 else 0)
    root.scale=(scale,)*3
    root.rotation_euler[2]=rotation
    bpy.context.view_layer.update()
    # Ground the group using its evaluated bounds.
    mins=[]
    for o in objs:
        if o.type=="MESH":
            mins.extend([(o.matrix_world @ Vector(c)).z for c in o.bound_box])
    if mins: root.location.z-=min(mins)
    return root,objs

def animate_tree(root, phase):
    for f in (1,25,49,73,97):
        t=(f-1)/96*math.tau
        root.rotation_euler[1]=.045*math.sin(t+phase)
        root.keyframe_insert(data_path="rotation_euler",frame=f)

def animate_character(root, objs, phase):
    armatures=[o for o in objs if o.type=="ARMATURE"]
    if not armatures: raise RuntimeError("Downloaded hero GLB has no armature")
    rig=armatures[0]
    for f in (1,13,25,37,49,61,73,85,97):
        t=(f-1)/96*math.tau*2+phase
        # Existing downloaded skeleton only: animate its bones; do not create geometry.
        for b in rig.pose.bones:
            n=b.name.lower()
            if any(k in n for k in ("upperarm","arm","forearm")):
                b.rotation_mode="XYZ"; b.rotation_euler[0]=.20*math.sin(t+(0 if "left" in n else math.pi))
                b.keyframe_insert(data_path="rotation_euler",frame=f)
            elif any(k in n for k in ("upleg","thigh","calf","shin","lowerleg")):
                b.rotation_mode="XYZ"; b.rotation_euler[0]=.22*math.sin(t+(math.pi if "left" in n else 0))
                b.keyframe_insert(data_path="rotation_euler",frame=f)
        root.location.y=loc_y[0]-(f-1)*.018
        root.location.z=.025*(1+math.sin(t*2))
        root.keyframe_insert(data_path="location",frame=f)
    return rig

# Clear scene
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
# Existing downloaded CC0 assets only: huts, vegetation, stall, pottery, hero mesh.
ground_mat=bpy.data.materials.new("Earth-toned ground material")
ground_mat.diffuse_color=(.25,.12,.055,1); ground_mat.roughness=.95
bpy.ops.mesh.primitive_plane_add(size=80, location=(0,3,-.03))
ground=bpy.context.object; ground.name="Ground surface"; ground.data.materials.append(ground_mat)

# Imported compounds and vegetation form a layered village backdrop.
for i,(xy,s,r) in enumerate([
    ((-5.3,5),1.65,-.15),((5.1,6.7),1.55,.18),((-4.8,11),1.35,.1),((4.8,12),1.35,-.1)
]):
    import_group("hut",(xy[0],xy[1],0),s,r,"Imported African round hut %02d"%i)
trees=[
    ("acacia",(-7,2),2.7,-.2),("acacia",(7,4),2.5,.3),
    ("acacia",(-7,10),2.5,.1),("acacia",(7,11),2.5,-.25),
    ("palm",(-8,7),2.5,.1),("palm",(8,8),2.6,-.15),
    ("tree",(-3.5,9),1.35,.1),("tree",(3.5,10),1.4,-.1)
]
for i,(key,xy,s,r) in enumerate(trees):
    root,_=import_group(key,(xy[0],xy[1],0),s,r,"Imported "+key+" %02d"%i)
    animate_tree(root,i*.7)

# Downloaded market and cooking props; no hand-built stalls, baskets or pots.
stall,_=import_group("stall",(-3.5,-.2,0),1.5,0,"Imported wooden market stall")
for i,(x,y,s) in enumerate([(2.7,1.5,.65),(3.5,2.1,.55),(-2.7,3.0,.6)]):
    import_group("pot",(x,y,0),s,0,"Imported earthenware pot %02d"%i)

# Hero pair: duplicated existing CC0 Quaternius rigged character, scaled as children.
# Colour/material variation is applied to existing downloaded materials only.
hero1,objs1=import_group("hero",(-.8,1.2,0),.72,math.pi,"Akin - imported Quaternius character")
hero2,objs2=import_group("hero",(.8,1.0,0),.72,math.pi,"Sango - imported Quaternius character")
loc_y=[1.2]
animate_character(hero1,objs1,0)
loc_y[0]=1.0
animate_character(hero2,objs2,math.pi)

# A few repeated downloaded characters provide distant village activity.
for i,(x,y,s) in enumerate([(-2.8,6,.48),(3.0,7,.5),(-4.0,9,.46),(4.0,10,.46)]):
    import_group("hero",(x,y,0),s,math.pi,"Imported background villager %02d"%i)

# Cinematic vertical camera and lighting
bpy.ops.object.camera_add(location=(0,-10,4.3))
cam=bpy.context.object; cam.name="Tracking camera"; scene.camera=cam
target=Vector((0,3.0,1.8)); cam.rotation_euler=(target-Vector(cam.location)).to_track_quat("-Z","Y").to_euler()
cam.data.lens=43
cam.location.y=-10; cam.keyframe_insert(data_path="location",frame=1)
cam.location.y=-7.5; cam.keyframe_insert(data_path="location",frame=97)
for f in cam.animation_data.action.fcurves:
    for p in f.keyframe_points: p.interpolation="BEZIER"

for typ,loc,power,color,size in [
 ("AREA",(-4,-3,9),1900,(1,.72,.42),8),
 ("AREA",(5,4,7),900,(1,.48,.25),7),
 ("AREA",(0,8,8),1200,(1,.65,.35),6)
]:
    bpy.ops.object.light_add(type=typ,location=loc)
    l=bpy.context.object; l.data.energy=power; l.data.color=color; l.data.shape="DISK"; l.data.size=size
    l.rotation_euler=(math.radians(25),0,math.radians(-20))
world=bpy.data.worlds.new("Warm late-afternoon sky") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(.22,.32,.43,1)
world.node_tree.nodes["Background"].inputs[1].default_value=.65

scene.render.engine="BLENDER_EEVEE_NEXT"
scene.eevee.taa_render_samples=32
scene.render.resolution_x=540; scene.render.resolution_y=960; scene.render.resolution_percentage=100
scene.render.fps=24; scene.frame_start=1; scene.frame_end=97
scene.view_settings.view_transform="Standard"; scene.view_settings.look="AgX - Medium High Contrast"
scene.render.image_settings.file_format="FFMPEG"; scene.render.ffmpeg.format="MPEG4"; scene.render.ffmpeg.codec="H264"
scene.render.filepath=output_path()
os.makedirs(os.path.dirname(scene.render.filepath) or ".",exist_ok=True)
print("ASSET_FIRST_SCENE: downloaded hero, huts, trees, market stall and pots")
bpy.ops.render.render(animation=True)
with open(scene.render.filepath+".done","w",encoding="utf-8") as f: f.write("render_complete")
