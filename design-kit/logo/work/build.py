import numpy as np, potrace, cairosvg, io
from PIL import Image, ImageFilter
SRC="/cursor/stores/user/grok-bot/agents/f7faef26-c58a-413d-9e11-26a60e5f9c66/assets/90d788e9aa2bb98323a904656ed7b31550c0e2dad27974eff9bdec24853b6bfc.jpg"
S=2048
im=Image.open(SRC).convert("L")
im=im.resize((S,S),Image.LANCZOS)
a=np.array(im)>110
# recenter bbox, fit into 1640 box (~80%)
ys,xs=np.where(a); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
crop=Image.fromarray((a[y0:y1+1,x0:x1+1]*255).astype(np.uint8))
w,h=crop.size; sc=min(1640/w,1640/h)
crop=crop.resize((int(w*sc),int(h*sc)),Image.LANCZOS)
canvas=Image.new("L",(S,S),0)
canvas.paste(crop,((S-crop.width)//2,(S-crop.height)//2))
canvas.save("main_bitmap.png")
def trace(img,size):
    b=np.array(img)>128
    bm=potrace.Bitmap(~b)
    pl=bm.trace(turdsize=12,turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,alphamax=1.1,opttolerance=0.4)
    parts=[]
    for c in pl:
        s=c.start_point; d=f"M{s.x:.1f},{s.y:.1f}"
        for seg in c.segments:
            if seg.is_corner: d+=f"L{seg.c.x:.1f},{seg.c.y:.1f}L{seg.end_point.x:.1f},{seg.end_point.y:.1f}"
            else: d+=f"C{seg.c1.x:.1f},{seg.c1.y:.1f} {seg.c2.x:.1f},{seg.c2.y:.1f} {seg.end_point.x:.1f},{seg.end_point.y:.1f}"
        parts.append(d+"Z")
    return " ".join(parts)
def svg(path,fg,bg,size=S):
    r=f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="1024" height="1024">{r}<path fill="{fg}" fill-rule="evenodd" d="{path}"/></svg>'
P=trace(canvas,S)
open("path_main.txt","w").write(P)
print(len(P))
