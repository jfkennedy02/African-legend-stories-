#!/usr/bin/env python3
"""Check whether the public BlendSwap Etalolo model can be downloaded without login.
Only follows download links exposed by the public asset page; never bypasses access controls.
"""
import os, re, sys, zipfile, tempfile
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
import requests

PAGE = "https://blendswap.com/blend/19705"
OUT = "/tmp/african-legends-assets"
os.makedirs(OUT, exist_ok=True)

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.title=[]; self.in_title=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="a" and a.get("href"): self.links.append((a["href"], a.get("aria-label",""), a.get("class","")))
        if tag=="title": self.in_title=True
    def handle_endtag(self, tag):
        if tag=="title": self.in_title=False
    def handle_data(self, data):
        if self.in_title: self.title.append(data)

s=requests.Session()
s.headers.update({"User-Agent":"Mozilla/5.0 (compatible; AfricanLegendsAssetAudit/1.0)"})
try:
    r=s.get(PAGE,timeout=40)
    print("PAGE_STATUS",r.status_code,"FINAL_URL",r.url,"CONTENT_TYPE",r.headers.get("content-type"))
    r.raise_for_status()
except Exception as e:
    print("PAGE_ACCESS_ERROR",repr(e)); sys.exit(0)

p=Links(); p.feed(r.text)
print("PAGE_TITLE"," ".join(p.title).strip())
candidates=[]
for href,label,cls in p.links:
    u=urljoin(r.url,href)
    low=(u+" "+label+" "+cls).lower()
    if any(x in low for x in ("download","blend","19705")):
        print("LINK_CANDIDATE",u,"LABEL",label,"CLASS",cls)
        if re.search(r"\.(blend|zip)(?:$|[?#])",urlparse(u).path,re.I) or "download" in low:
            if u not in candidates: candidates.append(u)

downloaded=[]
for i,u in enumerate(candidates[:12]):
    try:
        q=s.get(u,timeout=90,allow_redirects=True,stream=True)
        ctype=q.headers.get("content-type","")
        first=next(q.iter_content(32),b"")
        print("DOWNLOAD_TRY",u,"STATUS",q.status_code,"FINAL",q.url,"TYPE",ctype,"MAGIC",first[:12])
        if q.status_code!=200: continue
        if b"<html" in first.lower() or "text/html" in ctype.lower():
            print("NOT_A_FILE_AUTH_OR_HTML",q.url); continue
        suffix=".blend" if first.startswith(b"BLENDER") else ".zip" if first.startswith(bytes.fromhex("504b0304")) else ""
        if not suffix:
            print("UNKNOWN_FILE_FORMAT",first[:24]); continue
        path=os.path.join(OUT,"etalolo"+suffix)
        with open(path,"wb") as f:
            f.write(first)
            for chunk in q.iter_content(1024*1024):
                if chunk: f.write(chunk)
        print("DOWNLOADED_FILE",path,"BYTES",os.path.getsize(path))
        if suffix==".zip":
            with zipfile.ZipFile(path) as z:
                blends=[n for n in z.namelist() if n.lower().endswith(".blend")]
                print("ZIP_BLEND_FILES",blends)
                for n in blends:
                    dest=os.path.join(OUT,os.path.basename(n))
                    with z.open(n) as src,open(dest,"wb") as dst:
                        dst.write(src.read())
                    print("EXTRACTED_BLEND",dest,"BYTES",os.path.getsize(dest))
        downloaded.append(path)
    except Exception as e: print("DOWNLOAD_ERROR",repr(e))
if not downloaded:
    print("RESULT: No publicly accessible .blend/.zip file was obtained. No login or access control was bypassed.")
