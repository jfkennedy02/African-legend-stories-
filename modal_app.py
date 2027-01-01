"""Modal entry point for the African Legends Blender smoke test."""
import modal

app = modal.App("african-legends-studio")

image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("blender", "ffmpeg", "libegl1", "libgl1", "libgles2")
    .pip_install("numpy")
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
    # Remove any marker from a previous render so stale output can never pass.
    for stale in (output, output + ".done"):
        if os.path.exists(stale):
            os.remove(stale)
    blender_env = dict(os.environ)
    subprocess.run(
        [
            "blender",
            "--background",
            "--python-expr",
            "import sys; sys.path.insert(0, '/usr/local/lib/python3.11/site-packages'); import numpy; print('BLENDER_NUMPY_READY', numpy.__version__)",
            "--python",
            "/root/scene_test.py",
            "--",
            output,
        ],
        check=True,
        env=blender_env,
    )
    if not os.path.isfile(output + ".done"):
        raise RuntimeError("Blender did not finish the scene render; completion marker is missing")
    if not os.path.isfile(output) or os.path.getsize(output) < 10000:
        raise RuntimeError("Blender output is missing or unexpectedly small")
    volume.commit()
    with open(output, "rb") as video:
        return video.read()


@app.local_entrypoint()
def main():
    from pathlib import Path

    output = Path("renders/african_legends_smoke_test.mp4")
    output.parent.mkdir(parents=True, exist_ok=True)
    video_bytes = render_smoke_test.remote()
    output.write_bytes(video_bytes)
    print(f"VIDEO_ARTIFACT={output}")
    print(f"VIDEO_SIZE_BYTES={output.stat().st_size}")
