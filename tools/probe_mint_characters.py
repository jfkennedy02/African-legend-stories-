import json, struct, urllib.request

ASSETS = {
    "african_king": "https://mint.gg/free-3d-models/download/african-king-in-royal-robes.glb",
    "traditional_man": "https://mint.gg/free-3d-models/download/african-man-in-traditional-dress.glb",
    "zulu_warrior": "https://mint.gg/free-3d-models/download/zulu-warrior-character.glb",
}
for name, url in ASSETS.items():
    print("\\nASSET", name, url)
    try:
        req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 AfricanLegendsAssetProbe/1.0"})
        with urllib.request.urlopen(req, timeout=60) as response:
            data=response.read()
            print("HTTP", response.status, "BYTES", len(data), "TYPE", response.headers.get("Content-Type"))
        if len(data)<20 or data[:4]!=b"glTF":
            print("NOT_A_GLB", data[:200])
            continue
        magic,version,total=struct.unpack_from("<4sII",data,0)
        chunk_len,chunk_type=struct.unpack_from("<II",data,12)
        doc=json.loads(data[20:20+chunk_len].decode("utf-8"))
        print("GLB_VERSION",version)
        print("NODES",len(doc.get("nodes",[])),"MESHES",len(doc.get("meshes",[])),"SKINS",len(doc.get("skins",[])),"ANIMATIONS",len(doc.get("animations",[])))
        print("SKIN_NAMES",[s.get("name") for s in doc.get("skins",[])])
        print("ANIMATION_NAMES",[a.get("name") for a in doc.get("animations",[])])
        print("NODE_SAMPLE",[n.get("name") for n in doc.get("nodes",[])[:20]])
        with open("/tmp/"+name+".glb","wb") as f:f.write(data)
    except Exception as e:
        print("DOWNLOAD_ERROR",repr(e))
