"""Turn your original vehicle photos into crisp, web-ready HD images.
1. Put your photos in photos-here/ named: saloon.jpg, mpv.jpg, large.jpg (jpg/jpeg/png/webp all fine; use the biggest originals you have, ideally 2400px wide or more)
2. Run: pip install pillow && python3 make_images.py && python3 build.py
Output: assets/fleet/<name>-600/900/1200/1600/2400.webp (8:5 crop, sharp, ~q85)."""
import os,glob
from PIL import Image,ImageOps
R=8/5
for key in ("saloon","mpv","large"):
    f=[x for e in ("jpg","jpeg","png","webp") for x in glob.glob(f"photos-here/{key}.{e}")]
    if not f: print("missing:",key); continue
    im=ImageOps.exif_transpose(Image.open(f[0])).convert("RGB")
    w,h=im.size
    if w/h>R: nw=int(h*R); im=im.crop(((w-nw)//2,0,(w-nw)//2+nw,h))
    else: nh=int(w/R); im=im.crop((0,(h-nh)//2,w,(h-nh)//2+nh))
    for t in (600,900,1200,1600,2400):
        if im.width<t: continue
        im.resize((t,round(t/R)),Image.LANCZOS).save(f"assets/fleet/{key}-{t}.webp","WEBP",quality=85,method=6)
    print("done:",key,"source",w,"x",h,"(below 2400 wide = lower max sharpness)" if w<2400 else "")
