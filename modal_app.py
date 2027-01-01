"""Initial Modal entry point for a CPU-first Blender smoke test.

This is a starter scaffold. Validate against the currently installed Modal SDK
before deployment; no credentials or secrets belong in this file.
"""
import modal

app = modal.App("african-legends-studio")

image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("blender", "ffmpeg")
    .add_local_file("blender/scene_test.py", remote_path="/root/scene_test.py")
)

volume = modal.Volume.from_name("african-legends-renders", create_if_missing=True)

@app.function(
    image=image,
    cpu=4,
    memory=8192,
    timeout=1800,
    volumes={"/renders": volume},
)
def render_smoke_test():
    import os
    import subprocess

    output = "/renders/african_legends_smoke_test.mp4"
    os.makedirs("/renders", exist_ok=True)
    subprocess.run(
        ["blender", "--background", "--python", "/root/scene_test.py",
         "--", output],
        check=True,
    )
    volume.commit()
    return output

@app.local_entrypoint()
def main():
    print(render_smoke_test.remote())
