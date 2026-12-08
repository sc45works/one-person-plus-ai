from PIL import Image, ImageDraw, ImageFont
import glob
O="/workspace/dujiaoren-unicorn-logo"
fp=["/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"]
F=lambda s:ImageFont.truetype(fp[0],s)
W,H=2000,1500
sh=Image.new("RGB",(W,H),(128,128,128)); d=ImageDraw.Draw(sh)
def paste(p,x,y,sz=None):
    im=Image.open(p).convert("RGBA")
    if sz: im=im.resize((sz,sz),Image.NEAREST if sz>im.width else Image.LANCZOS)
    sh.paste(im,(x,y),im)
d.text((40,20),"獨角人 · 獨角獸 Logo 預覽 (unicorn logo preview)",font=F(40),fill="white")
for i,k in enumerate(("main","inverted")):
    x0=40+i*980; y=90
    d.text((x0,y),f"{k} " + ("(黑底白線)" if k=="main" else "(白底黑線)"),font=F(26),fill="white")
    paste(f"{O}/{k}/logo-1024.png",x0,y+40,440)
    paste(f"{O}/{k}/logo-512.png",x0+460,y+40,240)
    paste(f"{O}/{k}/logo-256.png",x0+460,y+300,180)
    paste(f"{O}/{k}/logo-1024-transparent.png",x0+660,y+300,0 or 200) if False else None
    # transparent on checker
    ck=Image.new("RGB",(200,200)); cd=ImageDraw.Draw(ck)
    for a in range(0,200,20):
        for b in range(0,200,20): cd.rectangle([a,b,a+19,b+19],fill=(200,200,200) if (a+b)//20%2 else (150,150,150))
    t=Image.open(f"{O}/{k}/logo-1024-transparent.png").resize((200,200),Image.LANCZOS)
    ck.paste(t,(0,0),t); sh.paste(ck,(x0+720,y+40))
    d.text((x0+720,y+245),"transparent",font=F(18),fill="white")
    paste(f"{O}/{k}/apple-touch-icon-180.png",x0+720,y+280,180); d.text((x0+720,y+465),"apple-touch 180",font=F(18),fill="white")
    # favicons real size + zoomed
    fy=y+560
    d.text((x0,fy),"favicon 16 / 32 / 48 — real size (左) 與放大 5x (下)",font=F(22),fill="white")
    x=x0
    for p in (16,32,48):
        paste(f"{O}/{k}/favicon-{p}.png",x,fy+40); x+=p+16
    x=x0
    for p in (16,32,48):
        paste(f"{O}/{k}/favicon-{p}.png",x,fy+110,p*5); d.text((x,fy+115+p*5),f"{p}px ×5",font=F(16),fill="white"); x+=p*5+20
# real-size tab mock row
y=1230
d.text((40,y),"瀏覽器分頁模擬 (real size 16px / 32px, 黑底與白底並排)",font=F(22),fill="white")
x=40
for k,bg in (("main",(32,33,36)),("inverted",(255,255,255))):
    tab=Image.new("RGB",(360,40),bg); td=ImageDraw.Draw(tab)
    fav=Image.open(f"{O}/{k}/favicon-16.png"); tab.paste(fav,(12,12))
    td.text((38,10),"獨角人電子報",font=F(16),fill=(240,240,240) if bg[0]<100 else (30,30,30))
    sh.paste(tab,(x,y+40)); x+=380
x=40+780
for k in ("main","inverted"):
    for p in (16,32):
        paste(f"{O}/{k}/favicon-{p}.png",x,y+50); x+=p+24
sh.save(f"{O}/preview-sheet.png")
