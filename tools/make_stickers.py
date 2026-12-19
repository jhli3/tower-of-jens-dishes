import sys, json
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
M = [("pasta-plate","f854e0b2"),("crane-plate","94b860a1"),("crackle-plate","22dd7240"),("whale-shark-bowl","0cd56b10"),
("pebble-bowl","9faf984e"),("whale-plate","eb84123d"),("lavender-flower-bowl","a0e5e71f"),("speckled-bowl","b6799c24"),
("house-bowl","3badd831"),("leaf-bowl","3e8f8b30"),("blue-ikea-bowl","1e6e819a"),("gingko-mug","ada04bef"),
("crab-mug","3ab37ca1"),("bulb-mug","7d4dfb90"),("shore-cup","00cb9592"),("sake-cup","9b7eb2bd")]
res={}
for name,h in M:
    im=Image.open(f"{src}/{name}.png").convert("RGBA")
    a=im.getchannel("A")
    box=a.point(lambda v:255 if v>40 else 0).getbbox()
    im=im.crop(box)
    W=620
    if im.width>W: im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
    b=13
    canvas=Image.new("RGBA",(im.width+2*b,im.height+2*b),(0,0,0,0))
    canvas.paste(im,(b,b))
    al=canvas.getchannel("A").point(lambda v:255 if v>60 else 0)
    bd=al.filter(ImageFilter.MaxFilter(2*b+1)).filter(ImageFilter.GaussianBlur(1.2))
    white=Image.new("RGBA",canvas.size,(255,255,255,0)); white.putalpha(bd)
    white.alpha_composite(canvas)
    white.save(f"{out}/{name}.webp","WEBP",quality=82,method=6)
    res[name]=round(white.height/white.width,3)
print(json.dumps(res))
