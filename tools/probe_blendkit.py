import json
import requests

ASSET_ID = "e72a7d03-7e0f-45cc-81a1-2376255e7166"
URL = "https://www.blendkit.com/api/v1/search/"
params = {
    "query": f"asset_base_id:{ASSET_ID}",
    "addon_version": "3.23.1",
    "dict_parameters": 1,
    "page_size": 1,
}
r = requests.get(URL, params=params, timeout=30, headers={"User-Agent": "AfricanLegendsAssetProbe/1.0"})
print("HTTP_STATUS", r.status_code)
if r.status_code in (401, 403):
    print("ACCESS_BLOCKED: Blendkit's API denied this cloud runner. No asset was downloaded. Use the official Blendkit add-on in an authorized Blender session or an approved browser login; do not share passwords or API tokens in chat.")
    raise SystemExit(0)
r.raise_for_status()
data = r.json()
results = data.get("results", [])
print("RESULT_COUNT", len(results))
if not results:
    print(json.dumps(data)[:5000])
    raise SystemExit("Blendkit returned no matching asset; no download attempted.")
asset = results[0]
summary = {
    "id": asset.get("id"),
    "assetBaseId": asset.get("assetBaseId"),
    "name": asset.get("name"),
    "assetType": asset.get("assetType"),
    "isFree": asset.get("isFree"),
    "license": asset.get("license"),
    "files": [
        {k: f.get(k) for k in ("fileType", "fileSize", "downloadUrl", "url")}
        for f in asset.get("files", [])
    ],
}
print("ASSET_METADATA", json.dumps(summary, indent=2))
