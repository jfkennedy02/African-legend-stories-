"""Fetch and inspect Mint's public free animated GLB for Black Boy Character.

The page documents this as a no-account CC0 download with a separate animated
GLB containing a 17-bone skeleton and 16 motion clips. This probe downloads only
that public asset and reports its structure; it never accesses an account.
"""
import json, os, struct, urllib.request, zipfile, io

URL = "https://mint.gg/api/moving-packs/free/black-boy-character"
OUT = "assets/downloads/black-boy-character-animated.glb"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

req = urllib.request.Request(URL, headers={
    "User-Agent": "AfricanLegendsStudio/1.0 (public CC0 asset verification)",
    "Accept": "application/octet-stream, application/glb, application/json, */*",
})
with urllib.request.urlopen(req, timeout=90) as response:
    data = response.read()
    ctype = response.headers.get("Content-Type", "")
    print("HTTP_STATUS", response.status)
    print("CONTENT_TYPE", ctype)
    print("BYTES", len(data))
    print("FINAL_URL", response.geturl())

# Some asset APIs return a JSON download descriptor rather than the bytes.
if "json" in ctype.lower() or data[:1] in (b"{", b"["):
    try:
        payload = json.loads(data.decode("utf-8"))
    except Exception:
        payload = {}
    print("JSON_KEYS", sorted(payload.keys()) if isinstance(payload, dict) else type(payload).__name__)
    # Only follow a URL explicitly returned by this public asset endpoint.
    candidates = []
    if isinstance(payload, dict):
        for key in ("url", "downloadUrl", "download_url", "fileUrl", "file_url", "glbUrl", "glb_url"):
            value = payload.get(key)
            if isinstance(value, str) and value.startswith("https://"):
                candidates.append(value)
        for key in ("data", "file", "asset"):
            value = payload.get(key)
            if isinstance(value, dict):
                for k, v in value.items():
                    if isinstance(v, str) and v.startswith("https://") and any(t in k.lower() for t in ("url", "download")):
                        candidates.append(v)
    if not candidates:
        print("RESPONSE_PREVIEW", data[:1200].decode("utf-8", "replace"))
        raise SystemExit("No public download URL found in endpoint response")
    req = urllib.request.Request(candidates[0], headers={"User-Agent":"AfricanLegendsStudio/1.0"})
    with urllib.request.urlopen(req, timeout=90) as response:
        data = response.read()
        ctype = response.headers.get("Content-Type", "")
        print("ASSET_HTTP_STATUS", response.status, "ASSET_CONTENT_TYPE", ctype, "ASSET_BYTES", len(data))

# Accept either a direct GLB or a ZIP containing one.
if data[:4] == b"PK\\x03\\x04":
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = z.namelist()
        glbs = [n for n in names if n.lower().endswith(".glb")]
        print("ZIP_ENTRIES", names[:30])
        if not glbs:
            raise SystemExit("ZIP did not contain a GLB")
        data = z.read(glbs[0])
if data[:4] != b"glTF":
    print("BINARY_PREVIEW", data[:160])
    raise SystemExit("Downloaded response is not a GLB")

magic, version, total = struct.unpack_from("<4sII", data, 0)
chunk_len, chunk_type = struct.unpack_from("<II", data, 12)
doc = json.loads(data[20:20+chunk_len].decode("utf-8"))
skins = doc.get("skins", [])
animations = doc.get("animations", [])
print("GLB_VERSION", version, "TOTAL_BYTES", total)
print("MESHES", len(doc.get("meshes", [])), "NODES", len(doc.get("nodes", [])))
print("SKINS", len(skins), "ANIMATIONS", len(animations))
print("SKIN_NAMES", [s.get("name") for s in skins])
print("ANIMATION_NAMES", [a.get("name") for a in animations])
if not skins or not animations:
    raise SystemExit("The downloaded GLB is missing its promised skin or animations")
with open(OUT, "wb") as f:
    f.write(data)
print("ASSET_SAVED", OUT, len(data))
