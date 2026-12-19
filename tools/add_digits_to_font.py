import sys,numpy as np,potrace
from PIL import Image,ImageFilter
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.transformPen import TransformPen
src,dst=sys.argv[1],sys.argv[2]
P=lambda p:(float(p.x),float(p.y))
ink=np.load('/tmp/ink.npy')
segs=[(66,167),(292,315),(440,515),(619,706),(840,928),(1016,1098),(1246,1327),(1450,1532),(1628,1720),(1827,1894)]
U=3; SCALE=3.36/U; BASE=230*U; BY=65; SB=58
f=TTFont(src);glyf=f['glyf'];hm=f['hmtx']
names=['zero','one','two','three','four','five','six','seven','eight','nine']
order=f.getGlyphOrder()
for i,(s,e) in enumerate(segs):
    sub=ink[:,max(0,s-6):e+6].astype(np.uint8)*255
    im=Image.fromarray(sub).resize((sub.shape[1]*U,sub.shape[0]*U),Image.BICUBIC).filter(ImageFilter.GaussianBlur(2.5))
    bm=np.asarray(im)>135
    path=potrace.Bitmap(~bm).trace(turdsize=20,alphamax=1.0,opticurve=True,opttolerance=0.3)
    xs=np.where(bm.any(0))[0];x0=xs.min()
    tp=TTGlyphPen(None)
    # map image px -> font units: x' = (x-x0)*SCALE + SB, y' = BY + (BASE - y)*SCALE
    pen=ReverseContourPen(Cu2QuPen(tp,max_err=1.0,reverse_direction=False))
    t=TransformPen(pen,(SCALE,0,0,-SCALE,SB-x0*SCALE,BY+BASE*SCALE))
    for c in path:
        t.moveTo(P(c.start_point))
        for seg in c.segments:
            if seg.is_corner:
                t.lineTo(P(seg.c)); t.lineTo(P(seg.end_point))
            else:
                t.curveTo(P(seg.c1),P(seg.c2),P(seg.end_point))
        t.closePath()
    g=tp.glyph();g.recalcBounds(glyf)
    n=names[i]
    if n not in order: order.append(n)
    glyf.glyphs[n]=g
    adv=int(round((g.xMax-g.xMin)+2*SB));hm[n]=(adv,g.xMin)
f.setGlyphOrder(order)
for n in names:
    if n not in glyf.glyphOrder: glyf.glyphOrder.append(n)
for t in f['cmap'].tables:
    if t.isUnicode():
        for i,n in enumerate(names): t.cmap[0x30+i]=n
f['maxp'].numGlyphs=len(order)
if 'post' in f and hasattr(f['post'],'extraNames'): pass
f.save(dst)
print('ok',[ (n,hm[n][0]) for n in names])
