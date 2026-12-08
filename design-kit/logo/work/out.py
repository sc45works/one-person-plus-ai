import numpy as np, cairosvg, io, zipfile, os, sys
sys.argv=['x']
from PIL import Image, ImageFilter, ImageDraw
exec(open("build.py").read().split("P=trace")[0])  # reuse helpers (re-runs bitmap)
P=open("path_main.txt").read()
O="/workspace/dujiaoren-unicorn-logo"
os.makedirs(O+"/svg",exist_ok=True)
V={"main":("#FFFFFF","#000000"),"inverted":("#000000","#FFFFFF")}
def rend(s,px): return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=px,output_height=px))).convert("RGBA")
for k,(fg,bg) in V.items():
    d=f"{O}/{k}"; os.makedirs(d,exist_ok=True)
    s=svg(P,fg,bg); open(f"{O}/svg/dujiaoren-unicorn-{k}.svg","w").write(s)
    st=svg(P,fg,None); open(f"{O}/svg/dujiaoren-unicorn-{k}-transparent.svg","w").write(st)
    for px in (1024,512,256): rend(s,px).convert("RGB").save(f"{d}/logo-{px}.png")
    rend(st,1024).save(f"{d}/logo-1024-transparent.png")
    # favicon source: head crop, thickened
    bm=Image.open("main_bitmap.png").convert("L").crop((300,200,1800,1700))
    def fav(px,ds):
        b=bm.filter(ImageFilter.MaxFilter(ds)) if ds>1 else bm
        b=b.resize((px*8,px*8),Image.LANCZOS).resize((px,px),Image.LANCZOS)
        m=np.array(b).astype(float)/255
        # padding 6%
        pad=max(1,round(px*0.06)); 
        c=Image.new("L",(px,px),0); inner=px-2*pad
        c.paste(b.resize((inner,inner),Image.LANCZOS),(pad,pad))
        m=np.array(c).astype(float)/255
        f=0 if k=="main" else 255; g=255-f
        rgb=(m[...,None]*g+(1-m[...,None])*f).astype(np.uint8).repeat(3,2)
        return Image.fromarray(rgb)
    cfg={16:61,32:41,48:31,180:21}
    for px in (16,32,48,180):
        im=fav(px,cfg[px]); im.save(f"{d}/{'apple-touch-icon-180' if px==180 else 'favicon-%d'%px}.png")
    ims=[Image.open(f"{d}/favicon-{p}.png") for p in (16,32,48)]
    ims[2].save(f"{d}/favicon.ico",sizes=[(16,16),(32,32),(48,48)],append_images=ims[:2])
