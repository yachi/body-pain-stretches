# pin positions (percent) from 3D points on the map pose, projected like the render, then cropped the same way as the picture
import json,numpy as np
from PIL import Image
H,W=900,int(900*.62);vh=1.85;oy=-.03
def crop(n):
    a=np.asarray(Image.open(f'/tmp/rb/{n}.png'))[...,3]>12;y,x=np.where(a);return max(0,x.min()-14),max(0,y.min()-14),min(W,x.max()+14),min(H,y.max()+14)
def pc(n,x,y):
    s=H/vh;px=W/2+(x if n=='map_s' else -x)*s;py=H/2-(y-oy)*s;x0,y0,x1,y1=crop(n);return round(100*(px-x0)/(x1-x0),1),round(100*(py-y0)/(y1-y0),1)
F=[('4',-.10,.36),('8',-.085,.02),('10',-.115,-.30),('手',-.335,-.10)]
B=[('1',.10,.475),('2',.0,.555),('3',0,.35),('5',-.175,.41),('6',0,.12),('7',.07,-.04),('13',-.165,.0),('9',-.115,-.24),('11',-.125,-.55),('12',-.12,-.80),('手',-.335,-.10)]
json.dump({'F':[(k,*pc('map_s',x,y)) for k,x,y in F],'B':[(k,*pc('mapb_s',x,y)) for k,x,y in B]},open('/tmp/b/pinb.json','w'));print(open('/tmp/b/pinb.json').read())
