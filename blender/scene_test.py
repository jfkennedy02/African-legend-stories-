"""African Legends — first character-animation prototype.

Stylised procedural 3D children Akin and Sango, a Yoruba-inspired village
blockout, a tracking camera, and a short running cycle. This is a visual
prototype, not a final culturally reviewed character or finished episode.
"""
import bpy, math, os, sys, urllib.request
from mathutils import Vector

def arg_output():
    a=sys.argv
    if "--" in a and len(a)>a.index("--")+1:
        return os.path.abspath(a[a.index("--")+1])
    return os.path.abspath("renders/african_legends_character_prototype.mp4")

# Clean scene
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.cameras, bpy.data.lights, bpy.data.armatures):
    pass

def mat(name, color, rough=0.82):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.roughness=rough
    return m

earth=mat("Sun-warmed ochre earth",(0.34,.16,.075))
clay=mat("Burnt clay plaster",(.55,.27,.13))
clay_light=mat("Clay highlights",(.68,.37,.19))
thatch=mat("Deep palm thatch",(.20,.085,.035))
wood=mat("Dark carved wood",(.16,.065,.028))
leaf=mat("Tropical deep green",(.07,.23,.09))
leaf2=mat("Sunlit foliage",(.16,.34,.12))
gold=mat("Warm brass and beads",(.88,.53,.12),.42)
cream=mat("Warm cream cloth",(.91,.75,.49))
red=mat("Ṣàngó red cloth",(.68,.045,.035))
indigo=mat("Akin indigo cloth",(.10,.20,.34))
dark=mat("Deep brown skin details",(.12,.045,.025))
white=mat("Eye whites",(.97,.90,.75),.35)
black=mat("Pupils",(.025,.012,.008),.25)
skin1=mat("Akin rich brown skin",(.30,.105,.045))
skin2=mat("Ṣàngó rich warm brown skin",(.37,.14,.06))
hair=mat("Natural dark hair",(.035,.018,.012))
sash=mat("Woven ochre sash",(.78,.38,.08))

def cube(name,loc,scale,material,bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new("Soft hand-shaped edges","BEVEL"); mod.width=bevel; mod.segments=3
        o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return o

def sphere(name,loc,scale,material,segments=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments,ring_count=12,radius=1,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material
    ); bpy.ops.object.shade_smooth(); return o

def cylinder_between(name,a,b,r,material,vertices=16):
    mid=(Vector(a)+Vector(b))/2; direction=Vector(b)-Vector(a)
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=r,depth=direction.length,location=mid)
    o=bpy.context.object; o.name=name; o.rotation_mode="QUATERNION"
    o.rotation_quaternion=direction.to_track_quat("Z","Y"); o.data.materials.append(material)
    bevel=o.modifiers.new("Rounded edges","BEVEL"); bevel.width=min(r*.22,.045); bevel.segments=2
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o

def preserve_bone_parent(obj, rig, bone):
    world=obj.matrix_world.copy()
    obj.parent=rig; obj.parent_type="BONE"; obj.parent_bone=bone
    obj.matrix_world=world

def make_child(name,x,skin,cloth,hairmat,beadmat,variant=0):
    # Rig is built in local character space; armature object carries the run path.
    arm=bpy.data.armatures.new(name+" articulated skeleton")
    rig=bpy.data.objects.new(name+" rig",arm); bpy.context.collection.objects.link(rig)
    rig.location=(x,4.2,0)
    bpy.context.view_layer.objects.active=rig; rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bones={}
    def bone(n,h,t,parent=None):
        b=arm.edit_bones.new(n); b.head=h; b.tail=t
        if parent: b.parent=arm.edit_bones[parent]
        bones[n]=b
    bone("root",(0,0,.9),(0,0,1.15))
    bone("spine",(0,0,1.0),(0,0,1.55),"root")
    bone("head",(0,0,1.48),(0,0,1.95),"spine")
    for side,s in (("L",-1),("R",1)):
        bone("arm_"+side,(s*.23,0,1.42),(s*.48,0,1.12),"spine")
        bone("forearm_"+side,(s*.48,0,1.12),(s*.55,0,.92),"arm_"+side)
        bone("leg_"+side,(s*.12,0,.91),(s*.14,0,.48),"root")
        bone("shin_"+side,(s*.14,0,.48),(s*.14,-.02,.10),"leg_"+side)
    bpy.ops.object.mode_set(mode="OBJECT"); rig.select_set(False)

    def attach(o,b): preserve_bone_parent(o,rig,b); return o
    attach(sphere(name+" tunic",(x,4.2,1.20),(.34,.23,.43),cloth),"spine")
    attach(sphere(name+" neck",(x,4.2,1.55),(.14,.14,.16),skin),"head")
    attach(sphere(name+" expressive head",(x,4.2,1.78),(.34,.30,.36),skin,24),"head")
    # Ears
    for s in (-1,1):
        attach(sphere(name+" ear",(x+s*.32,4.18,1.78),(.09,.10,.13),skin),"head")
    # Hair cap and individual curl bumps
    attach(sphere(name+" hair cap",(x,4.2,2.00),(.35,.30,.20),hairmat),"head")
    for i in range(7):
        xx=x+(i-3)*.085
        attach(sphere(name+" hair curl",(xx,4.0,2.08+(.025 if i%2 else 0)),(.075,.085,.09),hairmat,12),"head")
    # Eyes look toward camera (-Y)
    for s in (-1,1):
        attach(sphere(name+" eye white",(x+s*.125,3.925,1.82),(.085,.045,.065),white,16),"head")
        attach(sphere(name+" pupil",(x+s*.125,3.882,1.815),(.034,.022,.042),black,12),"head")
        attach(sphere(name+" eyebrow",(x+s*.125,3.91,1.91),(.09,.035,.025),hairmat,12),"head")
    attach(sphere(name+" nose",(x,3.88,1.74),(.065,.075,.09),skin),"head")
    # Smile curve
    cu=bpy.data.curves.new(name+" smile curve","CURVE"); cu.dimensions="3D"; cu.bevel_depth=.012; cu.bevel_resolution=2
    sp=cu.splines.new("BEZIER"); sp.bezier_points.add(2)
    for p,co in zip(sp.bezier_points,[(-.09,3.91,1.66),(0,3.895,1.635),(.09,3.91,1.66)]):
        p.co=co; p.handle_left_type="AUTO"; p.handle_right_type="AUTO"
    smile=bpy.data.objects.new(name+" smile",cu); bpy.context.collection.objects.link(smile); cu.materials.append(dark); attach(smile,"head")
    # Sash and necklace
    attach(cube(name+" woven sash",(x,3.98,1.24),(.55,.045,.09),sash,.025),"spine")
    for i in range(5):
        attach(sphere(name+" necklace bead",(x+(i-2)*.075,3.965,1.48),(.035,.035,.04),beadmat,12),"spine")
    # Limbs as tapered joint-to-joint segments, parented to animated bones.
    for side,s in (("L",-1),("R",1)):
        upper=cylinder_between(name+" upper arm",(x+s*.25,4.2,1.40),(x+s*.48,4.2,1.14),.105,skin)
        lower=cylinder_between(name+" forearm",(x+s*.48,4.2,1.14),(x+s*.55,4.18,.94),.085,skin)
        hand=sphere(name+" hand",(x+s*.56,4.16,.91),(.105,.09,.11),skin)
        attach(upper,"arm_"+side); attach(lower,"forearm_"+side); attach(hand,"forearm_"+side)
        thigh=cylinder_between(name+" thigh",(x+s*.13,4.2,.91),(x+s*.14,4.2,.49),.13,skin)
        shin=cylinder_between(name+" shin",(x+s*.14,4.2,.49),(x+s*.14,4.16,.12),.095,skin)
        foot=sphere(name+" foot",(x+s*.14,4.02,.10),(.14,.24,.09),dark)
        attach(thigh,"leg_"+side); attach(shin,"shin_"+side); attach(foot,"shin_"+side)
    # Pose run cycle: alternating arms and legs; body bounce.
    rig.rotation_mode="XYZ"
    for frame in (1,13,25,37,49,61,73,85,97):
        phase=(frame-1)/12*math.pi
        for side,s in (("L",-1),("R",1)):
            # X-axis rotation swings limbs in the forward/back plane.
            for bn,angle in [
                ("arm_"+side, .72*math.sin(phase+(0 if side=="L" else math.pi))),
                ("forearm_"+side, -.25-.18*math.sin(phase+(0 if side=="L" else math.pi))),
                ("leg_"+side, .78*math.sin(phase+(math.pi if side=="L" else 0))),
                ("shin_"+side, .30+.48*max(0,math.sin(phase+(math.pi if side=="L" else 0))))
            ]:
                pb=rig.pose.bones[bn]; pb.rotation_mode="XYZ"; pb.rotation_euler[0]=angle
                pb.keyframe_insert(data_path="rotation_euler",frame=frame)
        rig.location.y=4.2-(frame-1)*.055
        rig.location.z=.035*(1+math.sin(phase*2))
        rig.keyframe_insert(data_path="location",frame=frame)
    if rig.animation_data and rig.animation_data.action:
        for fc in rig.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation="BEZIER"
    return rig

# Ground and village path
cube("Wide village earth ground",(0,2,-.22),(24,34,.4),earth)
# Soft path strip
cube("Packed-earth path",(0,-.1,-.005),(5.0,22,.035),clay_light)
# Free external CC0 environment assets are downloaded into Modal's temporary cache.
# Sources and exact licence details are recorded in assets/ASSET_MANIFEST.md.
ASSET_DIR="/tmp/african_legends_assets"
os.makedirs(ASSET_DIR,exist_ok=True)

def fetch_asset(filename,url,min_bytes=1000):
    path=os.path.join(ASSET_DIR,filename)
    if not os.path.exists(path) or os.path.getsize(path)<min_bytes:
        request=urllib.request.Request(url,headers={"User-Agent":"AfricanLegendsStudio/1.0"})
        with urllib.request.urlopen(request,timeout=90) as response, open(path,"wb") as target:
            target.write(response.read())
    if os.path.getsize(path)<min_bytes:
        raise RuntimeError("Asset download incomplete: "+filename)
    print("ASSET_READY",filename,os.path.getsize(path))
    return path

def place_glb(filename,url,location,scale=1.0,rotation=0.0):
    filepath=fetch_asset(filename,url)
    before=set(bpy.data.objects)
    import_result = bpy.ops.import_scene.gltf(filepath=filepath)
    if "FINISHED" not in import_result:
        raise RuntimeError("Blender GLB importer failed for "+filename+"; operator result: "+str(import_result))
    imported=[obj for obj in bpy.data.objects if obj not in before]
    if not imported:
        raise RuntimeError("GLB imported no objects: "+filename)
    # These selected Mint assets each contain one mesh object; keep transforms simple
    # and predictable instead of introducing a parent-root offset.
    for obj in imported:
        obj.location=(location[0],location[1],0)
        obj.scale=(scale,scale,scale)
        obj.rotation_euler[2]=rotation
    bpy.context.view_layer.update()
    lowest=min((obj.matrix_world @ Vector(corner)).z
               for obj in imported if hasattr(obj,"bound_box")
               for corner in obj.bound_box)
    for obj in imported:
        obj.location.z -= lowest
    print("PLACED_ASSET",filename,"at",location,"scale",scale)
    return imported

# Actual downloadable village architecture. These are generic background
# set-dressing assets, not claims of exact historic Yoruba architecture.
hut_url="https://mint.gg/free-3d-models/download/african-round-hut.glb"
hut_objects=[]
hut_objects += place_glb("african-round-hut.glb",hut_url,(-4.8,4.8),1.55,math.radians(-12))
hut_objects += place_glb("african-round-hut.glb",hut_url,(4.8,7.2),1.35,math.radians(18))
hut_objects += place_glb("african-round-hut.glb",hut_url,(-4.4,10.8),1.25,math.radians(8))

# Stylised CC0 trees to better match the Storybook 3D art direction.
acacia_url="https://mint.gg/free-3d-models/download/low-poly-savanna-acacia-tree.glb"
tree_objects=[]
tree_roots=[]
for index,(loc,sc,rot) in enumerate([
    ((-7.0,2.5),2.7,-.2),((7.0,4.8),2.5,.3),
    ((-6.8,9.5),2.8,.1),((7.2,11.5),2.6,-.25),
    ((-2.9,12.0),2.2,.4),((3.2,13.0),2.3,-.3)
]):
    objs=place_glb("low-poly-savanna-acacia-tree.glb",acacia_url,loc,sc,rot)
    tree_objects += objs
    tree_roots.append((objs,loc,index))

palm_url="https://mint.gg/free-3d-models/download/low-poly-tall-palm-tree.glb"
tree_roots.append((place_glb("low-poly-tall-palm-tree.glb",palm_url,(-8.0,6.5),2.7,math.radians(12)),(-8.0,6.5),7))
tree_roots.append((place_glb("low-poly-tall-palm-tree.glb",palm_url,(8.0,8.8),2.8,math.radians(-15)),(8.0,8.8),8))

cartoon_tree_url="https://mint.gg/free-3d-models/download/cartoon-stylized-tree.glb"
tree_roots.append((place_glb("cartoon-stylized-tree.glb",cartoon_tree_url,(-3.9,8.0),1.35,math.radians(10)),(-3.9,8.0),9))
tree_roots.append((place_glb("cartoon-stylized-tree.glb",cartoon_tree_url,(4.2,10.5),1.4,math.radians(-8)),(4.2,10.5),10))

# Wind animation: each imported tree is grouped under a pivot at its base.
# The whole tree gently leans and recovers throughout the shot.
for objects,loc,index in tree_roots:
    pivot=bpy.data.objects.new("Wind pivot tree %02d"%index,None)
    bpy.context.collection.objects.link(pivot)
    pivot.location=(loc[0],loc[1],0)
    for obj in objects:
        world_matrix=obj.matrix_world.copy()
        obj.parent=pivot
        obj.matrix_world=world_matrix
    phase=index*.61
    for frame in (1,13,25,37,49,61,73,85,97):
        angle=.025*math.sin((frame-1)/96*math.tau*2+phase)
        pivot.rotation_euler[1]=angle
        pivot.rotation_euler[0]=.012*math.sin((frame-1)/96*math.tau*2+phase*.7)
        pivot.keyframe_insert(data_path="rotation_euler",frame=frame)
    if pivot.animation_data and pivot.animation_data.action:
        for fc in pivot.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation="BEZIER"

# Distant landscape silhouettes add depth beyond the compounds.
for x,scale in [(-10,1.0),(-6,.8),(6,.9),(10,1.1)]:
    hill=sphere("Distant forested hill",(x,15,2.3),(4.0,1.1,2.4),leaf,24)
    hill.scale=(4.0*scale,1.1,2.4*scale)

# Market stall on one side, with cloth canopy and baskets
cube("Market counter",(-3.1,-1.2,.75),(2.0,.9,.18),wood,.06)
for xx in (-3.85,-2.35):
    for yy in (-1.5,-.9):
        cylinder_between("Stall leg",(xx,yy,.05),(xx,yy,.72),.055,wood)
cube("Market canopy",(-3.1,-1.2,2.65),(2.7,1.7,.12),red,.04)
for i in range(6):
    sphere("Market fruit",(-3.85+i*.28,-1.2,.94),(.13,.13,.12),gold,12)
# Pottery, baskets and scattered stones
for x,y in [(2.7,1.0),(3.2,1.3),(-2.8,3.5)]:
    sphere("Clay water pot",(x,y,.35),(.28,.28,.38),clay_light)
    cylinder_between("Pot neck",(x,y,.55),(x,y,.68),.13,clay)

# Living village details: grass, cooking fire, smoke, dust and cloth movement.
# Grass tufts are deliberately low-poly and placed along the path edges.
grass_mats=[mat("Fresh grass",(.12,.28,.07)),mat("Sunlit grass",(.28,.39,.10))]
grass_objects=[]
for i in range(42):
    gx=-5.8+(i%7)*1.65
    gy=-2.0+(i//7)*2.65
    if abs(gx)<2.7: 
        continue
    for blade in range(3):
        bx=gx+(blade-1)*.07
        bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=.045, radius2=.008, depth=.30,
                                         location=(bx,gy,.15))
        blade_obj=bpy.context.object
        blade_obj.name="Wind-bent grass blade"
        blade_obj.data.materials.append(grass_mats[(i+blade)%2])
        grass_objects.append(blade_obj)
        base=blade_obj.rotation_euler.copy()
        for frame in (1,13,25,37,49,61,73,85,97):
            blade_obj.rotation_euler[1]=base[1]+.10*math.sin((frame-1)/96*math.tau*2+i*.55+blade)
            blade_obj.keyframe_insert(data_path="rotation_euler",frame=frame)

# Cooking fire beside a compound, with animated glow and rising smoke puffs.
fire_x,fire_y=3.9,2.1
for i in range(7):
    a=i*math.tau/7
    sphere("Cooking fire stone",(fire_x+math.cos(a)*.42,fire_y+math.sin(a)*.35,.14),(.16,.13,.13),wood,12)
flame_mat=mat("Golden fire",(1.0,.25,.025),.35)
flame=sphere("Living cooking flame",(fire_x,fire_y,.48),(.20,.18,.42),flame_mat,16)
flame2=sphere("Inner golden flame",(fire_x-.04,fire_y-.03,.48),(.11,.11,.30),gold,14)
for obj,phase in ((flame,0),(flame2,1.3)):
    for frame in (1,7,13,19,25,31,37,43,49,55,61,67,73,79,85,91,97):
        obj.scale=(.20*(1+.12*math.sin(frame*.42+phase)),.18*(1+.10*math.sin(frame*.37+phase)),.42*(1+.18*math.sin(frame*.55+phase)))
        obj.keyframe_insert(data_path="scale",frame=frame)
bpy.ops.object.light_add(type="POINT",location=(fire_x,fire_y,.75))
fire_light=bpy.context.object
fire_light.name="Flickering cooking-fire light"
fire_light.data.color=(1.0,.25,.055)
fire_light.data.shadow_soft_size=.65
for frame in (1,7,13,19,25,31,37,43,49,55,61,67,73,79,85,91,97):
    fire_light.data.energy=90+25*math.sin(frame*.51)+12*math.sin(frame*.93)
    fire_light.data.keyframe_insert(data_path="energy",frame=frame)

smoke_mat=mat("Soft warm smoke",(.27,.22,.18),1.0)
for i in range(8):
    puff=sphere("Rising cooking smoke",(fire_x+(i%3)*.05,fire_y,.85+i*.22),(.12+i*.012,.12+i*.012,.13+i*.015),smoke_mat,12)
    start=1+i*10
    for frame in (1,25,49,73,97):
        progress=(frame+start)%97/97
        puff.location=(fire_x+.08*math.sin(frame*.08+i),fire_y+.06*math.cos(frame*.07+i),.78+progress*2.0)
        puff.scale=(.08+progress*.13,.08+progress*.13,.09+progress*.18)
        puff.keyframe_insert(data_path="location",frame=frame)
        puff.keyframe_insert(data_path="scale",frame=frame)

# Floating dust motes catch the warm light along the village path.
dust_mat=mat("Golden dust motes",(1.0,.66,.30),.5)
for i in range(16):
    dust=sphere("Drifting golden dust",( ((i*37)%100)/100*5-2.5, -1.5+(i%5)*1.2, .25+(i%4)*.38),
                (.018,.018,.018),dust_mat,8)
    for frame in (1,25,49,73,97):
        dust.location.x+=.10*math.sin(frame*.045+i)
        dust.location.z+=.08*math.sin(frame*.06+i*.8)
        dust.keyframe_insert(data_path="location",frame=frame)

# A soft breeze moves the market canopy subtly.
canopy=bpy.data.objects.get("Market canopy")
if canopy:
    for frame in (1,13,25,37,49,61,73,85,97):
        canopy.rotation_euler[1]=.012*math.sin(frame*.13)
        canopy.keyframe_insert(data_path="rotation_euler",frame=frame)

# Distant layered hills and tree line break up the empty brown background.
horizon_mats=[mat("Far forest green",(.055,.16,.075)),mat("Middle forest green",(.075,.21,.09))]
for i,(hx,hy,sz) in enumerate([(-10,19,1.5),(-5,20,2.0),(0,21,1.7),(5,20,2.2),(10,19,1.6)]):
    hill=sphere("Layered green village horizon",(hx,hy,1.3),(5.0,1.5,sz),horizon_mats[i%2],20)
    hill.keyframe_insert(data_path="location",frame=1)
    hill.location.x+=.10
    hill.keyframe_insert(data_path="location",frame=97)

# Background villagers: simple silhouettes, intentionally secondary and not hero assets.
for x,y in [(-2.8,6.0),(3.1,7.5),(-4.2,10.0),(4.1,11.0)]:
    skin=skin1
    sphere("Background villager head",(x,y,1.55),(.18,.17,.20),skin,14)
    sphere("Background villager tunic",(x,y,1.05),(.25,.20,.42),indigo if x<0 else red,14)

# Two hero children
akin=make_child("AKIN",-.72,skin1,indigo,hair,gold,0)
sango=make_child("SANGO",.72,skin2,red,hair,gold,1)

# Camera, focus and warm cinematic light
bpy.ops.object.camera_add(location=(0,-10.8,4.0))
cam=bpy.context.object; cam.name="Continuous tracking camera"
scene=bpy.context.scene; scene.camera=cam; cam.data.lens=42
target=Vector((0,1.2,1.25))
cam.rotation_euler=(target-Vector(cam.location)).to_track_quat("-Z","Y").to_euler()
cam.location.y=-10.8
cam.keyframe_insert(data_path="location",frame=1)
cam.location.y=-7.8
cam.keyframe_insert(data_path="location",frame=97)
for fc in cam.animation_data.action.fcurves:
    for kp in fc.keyframe_points: kp.interpolation="BEZIER"

bpy.ops.object.light_add(type="AREA",location=(-4,-3,9))
key=bpy.context.object; key.name="Late-afternoon golden key"; key.data.energy=1900; key.data.shape="DISK"; key.data.size=8
key.rotation_euler=(math.radians(24),0,math.radians(-22))
bpy.ops.object.light_add(type="AREA",location=(5,4,6))
fill=bpy.context.object; fill.name="Warm sky fill"; fill.data.energy=850; fill.data.color=(1.0,.55,.30); fill.data.size=7
fill.rotation_euler=(math.radians(18),0,math.radians(155))
bpy.ops.object.light_add(type="AREA",location=(0,8,7))
rim=bpy.context.object; rim.name="Soft rim light"; rim.data.energy=1100; rim.data.color=(1.0,.48,.20); rim.data.size=6
rim.rotation_euler=(math.radians(25),0,math.radians(180))

world=bpy.data.worlds.new("Warm evening sky") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world=world; world.use_nodes=True
world.node_tree.nodes["Background"].inputs[0].default_value=(.20,.34,.49,1)
world.node_tree.nodes["Background"].inputs[1].default_value=.55

# Soft stylised cloud banks add a visible sky layer; they drift slowly.
cloud_mat=mat("Warm ivory cloud tops",(.78,.70,.56),1.0)
for i in range(7):
    cx=-12+i*4.0
    cloud=sphere("Distant drifting cloud",(cx,23,9.0+(i%3)*.65),(2.2,1.0,.55),cloud_mat,16)
    for frame in (1,25,49,73,97):
        cloud.location.x=cx+.65*(frame-1)/96
        cloud.keyframe_insert(data_path="location",frame=frame)

scene.render.engine="BLENDER_EEVEE_NEXT"
scene.eevee.taa_render_samples=24
scene.render.resolution_x=540; scene.render.resolution_y=960; scene.render.resolution_percentage=100
scene.render.fps=24; scene.frame_start=1; scene.frame_end=97
scene.view_settings.view_transform="Standard"; scene.view_settings.look="Medium High Contrast"
scene.render.image_settings.file_format="FFMPEG"; scene.render.ffmpeg.format="MPEG4"; scene.render.ffmpeg.codec="H264"
scene.render.filepath=arg_output()
scene.camera.data.dof.use_dof=True; scene.camera.data.dof.focus_object=akin
scene.camera.data.dof.aperture_fstop=8
scene.render.filepath=arg_output()
os.makedirs(os.path.dirname(scene.render.filepath) or ".",exist_ok=True)
print("ENVIRONMENT_ANIMATION_ENABLED: tree_sway grass_wind fire_flicker rising_smoke drifting_dust camera_dolly")
print("Rendering African Legends character prototype to",scene.render.filepath)
bpy.ops.render.render(animation=True)
with open(scene.render.filepath + ".done", "w", encoding="utf-8") as marker:
    marker.write("render_complete")
