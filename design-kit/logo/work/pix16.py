from PIL import Image
G="""\
..............#.
.............##.
............##..
...##......##...
..###.....##....
.####..#####....
.#####.######...
.#####.#######..
.#####.###.#####
.####..#########
.####....#######
.####.....######
..###......#####
..####..#####...
...#########....
....#######....."""
rows=G.split("\n")
O="/workspace/dujiaoren-unicorn-logo"
S=open(f"{O}/svg/favicon-simplified-main.svg").read()
for k,(fg,bg) in {"main":((255,255,255),(0,0,0)),"inverted":((0,0,0),(255,255,255))}.items():
    im=Image.new("RGB",(16,16),bg)
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c=="#": im.putpixel((x,y),fg)
    im.save(f"{O}/{k}/favicon-16.png")
    ims=[im,Image.open(f"{O}/{k}/favicon-32.png"),Image.open(f"{O}/{k}/favicon-48.png")]
    ims[2].save(f"{O}/{k}/favicon.ico",sizes=[(16,16),(32,32),(48,48)],append_images=ims[:2])
Image.open(f"{O}/main/favicon-16.png").resize((256,256),Image.NEAREST).save("/tmp/p16.png")
