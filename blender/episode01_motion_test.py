"""Episode 01 motion proof: two imported characters perform real GLB clips.

No character meshes, skeletons, props or buildings are procedurally modelled.
The only procedural geometry is the neutral ground plane and camera/light rig.
"""
import bpy, math, os, sys, urllib.request
from mathutils import Vector

def arg_output():
    a=sys.argv
    return os.path.abspath(a[a.index("--")+1]) if "--" in a and len(a)>a.index("--")+1 else "/renders/episode01_motion_test.mp4"

def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.actions,):
        pass

def fetch(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path) or os.path.getsize(path)<10000:
        req=urllib.request.Request(url,headers={"User-Agent":"AfricanLegendsStudio/1.0"})
        with urllib.request.urlopen(req,timeout=120) as r, open(path,"wb") as f:
            f.write(r.read())
    if os.path.getsize(path)<10000: raise RuntimeError("Asset download too small: "+url)
    return path

def import_character(path, label, location, shirt_color=None):
    before_obj=set(bpy.data.objects)
    before_actions=set(bpy.data.actions)
    result=bpy.ops.import_scene.gltf(filepath=path)
    if "FINISHED" not in result: raise RuntimeError("GLB import failed")
    new_objects=[o for o in bpy.data.objects if o not in before_obj]
    new_actions=[a for a in bpy.data.actions if a not in before_actions]
    armatures=[o for o in new_objects if o.type=="ARMATURE"]
    meshes=[o for o in new_objects if o.type=="MESH"]
    if not armatures or not meshes: raise RuntimeError("Character GLB did not import a skinned mesh and armature")
    rig=armatures[0]
    # Preserve the imported hierarchy while moving the complete character as one unit.
    root=bpy.data.objects.new(label+"_ROOT",None)
    bpy.context.collection.objects.link(root)
    for o in new_objects:
        world=o.matrix_world.copy()
        o.parent=root
        o.matrix_world=world
    root.location=location
    # Slight, non-destructive material tint to distinguish the two performers.
    if shirt_color:
        for obj in meshes:
            for mat in obj.data.materials:
                if mat and mat.use_nodes:
                    for node in mat.node_tree.nodes:
                        if node.type=="BSDF_PRINCIPLED":
                            base=node.inputs.get("Base Color")
                            if base:
                                # Apply subtle overall tint; original texture remains intact.
                                c=base.default_value
                                base.default_value=(min(c[0]*shirt_color[0],1),min(c[1]*shirt_color[1],1),min(c[2]*shirt_color[2],1),c[3])
    actions={a.name.lower():a for a in new_actions}
    def find_action(*terms):
        for name,action in actions.items():
            if any(term in name for term in terms): return action
        raise RuntimeError("Missing expected animation clip "+str(terms)+"; imported: "+str(list(actions)))
    run=find_action("jog","sprint","run")
    idle=find_action("idle")
    greet=find_action("greeting","wave")
    # NLA uses the actual embedded motion-capture clips from the downloaded GLB.
    rig.animation_data_create()
    rig.animation_data.action=None
    track=rig.animation_data.nla_tracks.new()
    track.name=label+"_MOTION"
    def add_strip(action, start, duration, name):
        strip=track.strips.new(name, int(start), action)
        source_duration=max(1.0, action.frame_range[1]-action.frame_range[0])
        strip.action_frame_start=action.frame_range[0]
        strip.action_frame_end=action.frame_range[1]
        strip.scale=duration/source_duration
        strip.blend_type="REPLACE"
        strip.extrapolation="NOTHING"
        return strip
    add_strip(run,1,60,label+"_RUN")
    add_strip(idle,61,24,label+"_IDLE")
    add_strip(greet,85,36,label+"_GREETING")
    # Root motion: approach the centre, stop, then face the other character.
    root.location=(location[0],location[1],0)
    root.keyframe_insert(data_path="location",frame=1)
    root.location=(location[0]*0.35,location[1],0)
    root.keyframe_insert(data_path="location",frame=60)
    root.location=(location[0]*0.35,location[1],0)
    root.keyframe_insert(data_path="location",frame=84)
    root.rotation_euler.z=0 if location[0]<0 else math.pi
    root.keyframe_insert(data_path="rotation_euler",frame=84)
    root.rotation_euler.z=math.pi/2 if location[0]<0 else -math.pi/2
    root.keyframe_insert(data_path="rotation_euler",frame=85)
    root.keyframe_insert(data_path="rotation_euler",frame=120)
    return root,rig,new_actions

def import_prop(url,key,loc,scale,rotation=0):
    path=fetch(url,"/tmp/african_legends_assets/"+key+".glb")
    before=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    objs=[o for o in bpy.data.objects if o not in before]
    if not objs: raise RuntimeError("No imported objects for "+key)
    root=bpy.data.objects.new("ASSET_"+key,None)
    bpy.context.collection.objects.link(root)
    for o in objs:
        wm=o.matrix_world.copy(); o.parent=root; o.matrix_world=wm
    root.location=loc; root.scale=(scale,)*3; root.rotation_euler.z=rotation
    return root

def look_at(obj, target):
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()

clear_scene()
scene=bpy.context.scene
out=arg_output()
os.makedirs(os.path.dirname(out) or ".",exist_ok=True)
char_path="/root/black-boy-character-animated.glb"
if not os.path.isfile(char_path): raise RuntimeError("Animated character asset missing from Modal image")

# Existing CC0 environment assets only.
hut_url="https://mint.gg/free-3d-models/download/african-round-hut.glb"
tree_url="https://mint.gg/free-3d-models/download/cartoon-stylized-tree.glb"
acacia_url="https://mint.gg/free-3d-models/download/low-poly-savanna-acacia-tree.glb"

# Ground surface is a render stage, not a character or set asset.
ground_mat=bpy.data.materials.new("Warm earth ground")
ground_mat.diffuse_color=(0.22,0.095,0.035,1)
ground_mat.roughness=.95
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,3,-.04))
ground=bpy.context.object; ground.name="GROUND_STAGE"; ground.data.materials.append(ground_mat)

# Place imported village compounds and vegetation as a layered background.
for i,(loc,scale,rot) in enumerate([
    ((-4.7,6.3,0),1.55,-.15),((4.7,6.3,0),1.5,.15),((-4.5,10,0),1.25,.1),((4.5,10.5,0),1.25,-.1)
]):
    import_prop(hut_url,"hut_%02d"%i,loc,scale,rot)
for i,(key,url,loc,scale,rot) in enumerate([
    ("tree",tree_url,(-3.7,2.8,0),1.55,.1),("tree",tree_url,(3.7,3.0,0),1.55,-.1),
    ("acacia",acacia_url,(-5.4,8,0),2.3,.15),("acacia",acacia_url,(5.4,8.5,0),2.3,-.15)
]):
    import_prop(url,key+"_%02d"%i,loc,scale,rot)

# Two real skinned characters; the second import receives its own embedded clips.
akin,akin_rig,akin_actions=import_character(char_path,"AKIN",(-2.4,0,0),(0.95,0.90,0.82))
sango,sango_rig,sango_actions=import_character(char_path,"SANGO",(2.4,0,0),(1.0,0.80,0.82))

# Camera: vertical two-shot, gentle dolly forward.
bpy.ops.object.camera_add(location=(0,-9.5,3.5))
cam=bpy.context.object; scene.camera=cam; cam.data.lens=45
look_at(cam,(0,2.5,1.15))
cam.location.y=-9.5; cam.keyframe_insert(data_path="location",frame=1)
cam.location.y=-8.4; cam.keyframe_insert(data_path="location",frame=120)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation="BEZIER"

# Natural warm key/fill/rim lights.
for loc,power,color,size in [
    ((-4,-4,8),1500,(1.0,.70,.42),7),
    ((5,3,6),850,(1.0,.42,.22),6),
    ((0,7,7),1100,(1.0,.62,.34),5)
]:
    bpy.ops.object.light_add(type="AREA",location=loc)
    light=bpy.context.object; light.data.energy=power; light.data.color=color
    light.data.shape="DISK"; light.data.size=size
    look_at(light,(0,2,1))

world=bpy.data.worlds.new("Village afternoon sky")
scene.world=world; world.use_nodes=True
world_nodes=world.node_tree.nodes
world_links=world.node_tree.links
background=world_nodes["Background"]
sky=world_nodes.new("ShaderNodeTexSky")
sky.sky_type="NISHITA"
sky.sun_elevation=math.radians(36)
sky.sun_rotation=math.radians(128)
sky.air_density=1.1
sky.dust_density=.8
sky.ozone_density=1.0
world_links.new(sky.outputs["Color"],background.inputs["Color"])
background.inputs["Strength"].default_value=.35

scene.render.engine="BLENDER_EEVEE_NEXT"
scene.eevee.taa_render_samples=24
scene.render.resolution_x=540; scene.render.resolution_y=960; scene.render.resolution_percentage=100
scene.render.fps=24; scene.frame_start=1; scene.frame_end=120
scene.view_settings.view_transform="Standard"
scene.view_settings.look="Medium High Contrast"
scene.render.image_settings.file_format="FFMPEG"
scene.render.ffmpeg.format="MPEG4"; scene.render.ffmpeg.codec="H264"
scene.render.filepath=out
print("EPISODE01_MOTION_TEST characters=2 clips=walk/jog/idle/greeting frames=120")
print("AKIN_ACTIONS",[a.name for a in akin_actions])
print("SANGO_ACTIONS",[a.name for a in sango_actions])
bpy.ops.render.render(animation=True)
with open(out+".done","w",encoding="utf-8") as f: f.write("complete")
print("RENDER_COMPLETE",out,os.path.getsize(out))
