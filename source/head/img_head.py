import sys,os;from PIL import Image,ImageDraw;import math
sys.path.insert(0,'/tmp/b');from head_data import *;import numpy as np;exec(open('/tmp/b/img_body.py').read().split('for f in')[0])
mv=lambda k:Image.open(f'/tmp/rb/mv6_{k}.png').convert('RGBA')
def white(i):W=Image.new('RGBA',i.size,'white');W.alpha_composite(i);return W
def arrow(im,a,b,c=(214,60,20,255),w=9):
    S=3;L=Image.new('RGBA',(im.width*S,im.height*S),(0,0,0,0));d=ImageDraw.Draw(L);a=[x*S for x in a];b=[x*S for x in b];t=math.atan2(b[1]-a[1],b[0]-a[0]);h=30*S
    for col,g in(((255,255,255,255),4*S),(c,0)):
        e=(b[0]-math.cos(t)*h*.7,b[1]-math.sin(t)*h*.7);d.line([*a,*e],fill=col,width=w*S+2*g)
        q=h+g*2;tip=(b[0]+math.cos(t)*g*1.6,b[1]+math.sin(t)*g*1.6);d.polygon([tip]+[(tip[0]-math.cos(t+s)*q,tip[1]-math.sin(t+s)*q) for s in(.52,-.52)],fill=col)
    im.alpha_composite(L.resize(im.size,Image.LANCZOS));return im
def pair(k,ar):
    a,b=white(mv(k+'_0')),white(mv(k+'_1'))
    for p,q in ar:arrow(b,p,q)
    W=Image.new('RGBA',(a.width*2,a.height),'white');W.paste(a,(0,0));W.paste(b,(a.width,0));return W.convert('RGB')
sv(pair('jaw',[((430,390),(400,490))]),'f_jaw',900);sv(pair('side',[((320,470),(210,470))]),'f_side',900);sv(pair('tong',[((165,425),(45,425))]),'f_tongue',900)
i=white(mv('face_0'));[arrow(i,p,q) for p,q in(((290,70),(290,8)),((290,110),(290,178)))];sv(i.convert('RGB'),'f_brow',520)
i=white(mv('cheek_0'));[arrow(i,(255,360),q) for q in((175,300),(150,362),(180,430))];sv(i.convert('RGB'),'f_cheek',520)
i=white(mv('pf_0'));arrow(i,(285,400),(285,480));sv(i.crop((0,0,520,560)).convert('RGB'),'f_pf',520)
for g in HEAD+PEL:
    for m in g[1]:
        if m[0]:
            W=Image.new('RGBA',(840,560),'white')
            for j in(0,1):W.alpha_composite(Image.open(f'/tmp/rb/loc_{m[0]}_{j}.png').convert('RGBA'),(j*420,0))
            sv(W.convert('RGB'),('n_h_' if m[0] in('tra','io','pyr','spc') else 'n_')+m[0],600)
