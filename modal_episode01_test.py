"""Modal cloud renderer for the Episode 01 character motion proof."""
import modal

app=modal.App("african-legends-episode01-motion-test")
image=(
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("blender","ffmpeg","libegl1","libgl1","libgles2","python3-numpy")
    .add_local_file("blender/episode01_motion_test.py",remote_path="/root/episode01_motion_test.py")
    .add_local_file("assets/downloads/black-boy-character-animated.glb",remote_path="/root/black-boy-character-animated.glb")
)
volume=modal.Volume.from_name("african-legends-renders",create_if_missing=True)

@app.function(image=image,cpu=4,memory=8192,timeout=1800,volumes={"/renders":volume})
def render_episode01_motion_test():
    import os,subprocess
    output="/renders/episode01_motion_test.mp4"
    for p in (output,output+".done"):
        if os.path.exists(p): os.remove(p)
    subprocess.run(["blender","--background","--python","/root/episode01_motion_test.py","--",output],check=True)
    if not os.path.isfile(output+".done") or not os.path.isfile(output) or os.path.getsize(output)<10000:
        raise RuntimeError("Motion test render did not produce a valid MP4")
    volume.commit()
    with open(output,"rb") as f: return f.read()

@app.local_entrypoint()
def main():
    from pathlib import Path
    output=Path("renders/episode01_motion_test.mp4")
    output.parent.mkdir(parents=True,exist_ok=True)
    data=render_episode01_motion_test.remote()
    output.write_bytes(data)
    print("VIDEO_ARTIFACT="+str(output))
    print("VIDEO_SIZE_BYTES="+str(output.stat().st_size))
