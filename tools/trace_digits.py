import sys,numpy as np
from PIL import Image,ImageOps,ImageFilter
im=ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('L')
w,h=im.size
crop=im.crop((int(w*0.19),int(h*0.425),int(w*0.84),int(h*0.5)))
a=np.asarray(crop).astype(float)
bg=np.asarray(crop.filter(ImageFilter.GaussianBlur(25))).astype(float)
ink=(bg-a)>45
cols=ink.sum(0)>0
segs=[];x=0;W=len(cols)
while x<W:
    if cols[x]:
        s=x
        while x<W and cols[x]:x+=1
        segs.append([s,x])
    else:x+=1
merged=[]
for s in segs:
    if merged and s[0]-merged[-1][1]<12: merged[-1][1]=s[1]
    else: merged.append(s)
merged=[m for m in merged if m[1]-m[0]>8]
print(len(merged),merged)
out=[]
for s,e in merged:
    sub=ink[:,s:e];rows=np.where(sub.any(1))[0];y0,y1=rows.min(),rows.max()+1
    # stroke width estimate: median horizontal run length
    runs=[]
    for r in sub[y0:y1]:
        xs=np.where(r)[0]
        if len(xs):
            br=np.split(xs,np.where(np.diff(xs)>1)[0]+1);runs+= [len(b) for b in br]
    out.append((s,e,int(y0),int(y1),float(np.median(runs))))
for o in out: print(o)
np.save('/tmp/ink.npy',ink)
