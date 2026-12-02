import re, sys, numpy as np, potrace
from PIL import Image, ImageFilter
from scipy import ndimage
S=sys.argv[1]
im=Image.open(f'{S}/src/logo-cap.png').convert('RGB')
x0,x1,y0,y1=72,1190,293,643
im=im.crop((x0,y0,x1,y1))
W,H=im.size; k=3
big=im.resize((W*k,H*k),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
a=np.array(big).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
lum=(r*.3+g*.59+b*.11)
dark=lum<110
red=(r>110)&(r-g>55)
badge=ndimage.binary_fill_holes(ndimage.binary_closing(dark,iterations=3))
badge=ndimage.binary_opening(badge,iterations=4)
cream=badge&~dark&~red
def trace(mask,turd=40):
    bm=potrace.Bitmap(mask)
    p=bm.trace(turdsize=turd,alphamax=1.0,opticurve=True,opttolerance=0.3)
    d=[]
    for c in p:
        pts=[]
        s=c.start_point; pts.append(f'M{s.x/k:.1f} {s.y/k:.1f}')
        for seg in c.segments:
            if seg.is_corner: pts.append(f'L{seg.c.x/k:.1f} {seg.c.y/k:.1f}L{seg.end_point.x/k:.1f} {seg.end_point.y/k:.1f}')
            else: pts.append(f'C{seg.c1.x/k:.1f} {seg.c1.y/k:.1f} {seg.c2.x/k:.1f} {seg.c2.y/k:.1f} {seg.end_point.x/k:.1f} {seg.end_point.y/k:.1f}')
        pts.append('Z')
        nums=[float(v) for v in re.findall(r'-?\d+\.?\d*',''.join(pts))]
        xs_,ys_=nums[0::2],nums[1::2]
        if (max(xs_)-min(xs_))>W*0.98 and (max(ys_)-min(ys_))>H*0.98: continue
        d.append(''.join(pts))
    return ''.join(d)
ys,xs=np.where(badge); bx0,bx1,by0,by1=xs.min()/k,xs.max()/k,ys.min()/k,ys.max()/k
print('badge bbox',bx0,bx1,by0,by1)
db,dc,dr=trace(badge,200),trace(cream,30),trace(red,30)
vb=f'{bx0-1:.0f} {by0-1:.0f} {bx1-bx0+2:.0f} {by1-by0+2:.0f}'
open(f'{S}/build/logo-paths.txt','w').write('\n'.join([vb,db,dc,dr]))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><path fill="#141414" d="{db}"/><path fill="#f6f1e4" fill-rule="evenodd" d="{dc}"/><path fill="#a8141c" fill-rule="evenodd" d="{dr}"/></svg>'
open(f'{S}/build/logo-test.svg','w').write(svg)
print(len(db),len(dc),len(dr))
