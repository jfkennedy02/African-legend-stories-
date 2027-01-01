"""Initial Modal entry point for a CPU-first Blender smoke test.

This is a cloud-rendering scaffold. Credentials are supplied only through
Modal's environment variables; never place tokens in this file.
"""
import modal

app = modal.App("african-legends-studio")

# Blender's background process still loads EGL/OpenGL runtime libraries.
# Install the runtime libraries explicitly so headless rendering can start.
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("blender", "ffmpeg", "libegl1", "libgl1", "libgles2")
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
        [
            "blender",
            "--background",
            "--python",
            "/root/scene_test.py",
            "--",
            output,
        ],
        check=True,
    )
    volume.commit()
    return output


@app.local_entrypoint()
def main():
    print(render_smoke_test.remote())
