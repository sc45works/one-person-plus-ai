import cairosvg, io
from PIL import Image
def mk(fg,bg):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="{bg}"/>
<g transform="translate(2,1) scale(.94)">
<path fill="{fg}" d="M55,0 L46,27 L34,20 Z"/>
<path fill="{fg}" d="M27,3 L34,14 L40,22 L44,26 L48,35 L58,46 Q62,52 57,57 L49,58 Q43,54 37,53 L33,63 L13,63 Q5,44 11,28 Q16,15 24,12 Z"/>
<path fill="none" stroke="{bg}" stroke-width="4.5" stroke-linecap="round" d="M30,20 Q22,32 25,50"/>
<circle cx="42" cy="35" r="5" fill="{bg}"/>
</g></svg>'''
import os
O="/workspace/dujiaoren-unicorn-logo"
for k,(fg,bg) in {"main":("#fff","#000"),"inverted":("#000","#fff")}.items():
    s=mk(fg,bg); open(f"{O}/svg/favicon-simplified-{k}.svg","w").write(s)
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=16,output_height=16))).convert("RGB")
    im.save(f"{O}/{k}/favicon-16.png")
    big=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=256,output_height=256)))
    big.save(f"/tmp/f16big_{k}.png")
    ims=[im,Image.open(f"{O}/{k}/favicon-32.png"),Image.open(f"{O}/{k}/favicon-48.png")]
    ims[2].save(f"{O}/{k}/favicon.ico",sizes=[(16,16),(32,32),(48,48)],append_images=ims[:2])
z=Image.open(f"{O}/main/favicon-16.png").resize((256,256),Image.NEAREST); z.save("/tmp/z16.png")
