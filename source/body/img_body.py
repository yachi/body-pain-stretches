import glob,json,os,numpy as np
from PIL import Image
O='/tmp/gsite/img/';os.makedirs(O,exist_ok=True)
def op(n):return Image.open(f'/tmp/rb/{n}.png').convert('RGBA')
def crop(im,pad=14):
    a=np.asarray(im)[...,3]>12;y,x=np.where(a);h,w=a.shape;return im.crop((max(0,x.min()-pad),max(0,y.min()-pad),min(w,x.max()+pad),min(h,y.max()+pad)))
def sv(im,n,w=900):
    if im.width>w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.webp',quality=82,method=6)
for f in sorted(glob.glob('/tmp/rb/*_[sa].png')):
    n=os.path.basename(f)[:-4]
    if n in('map_a',):continue
    im=op(n)
    if n=='fig4_a':im=im.rotate(180)
    sv(crop(im),'b_'+n,560 if n.startswith('map') else 900)
