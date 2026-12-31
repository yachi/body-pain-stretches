import json,numpy as np,glob
from PIL import Image
O='/tmp/site/img/'
def o(p):return Image.open(p).convert('RGBA')
def bb(ims):
    b=[i.getchannel('A').point(lambda a:255*(a>12)).getbbox() for i in ims];return min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)
def sv(im,n,w=None):
    if w and im.width>w:im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.webp',quality=84,method=6);print(n,im.size)
def fade(im,a):x=im.copy();x.putalpha(im.getchannel('A').point(lambda v:int(v*a)));return x
A='/tmp/r/';B='/tmp/r2/'
pairs={'flex':(o(A+'1s.png'),o(A+'1m.png')),'ecu':(o(A+'3s.png'),o(A+'3m.png')),'ext':(o(B+'ext_s.png'),o(B+'ext_m.png'))}
d=[Image.alpha_composite(fade(o(A+f'2b{m}.png'),.42),o(A+f'2a{m}.png')) for m in 'sm'];pairs['dart']=tuple(d)
for k,v in pairs.items():
    for m,i in zip('sm',v):b=bb([i]);sv(i.crop((b[0],max(0,b[1]-10),b[2],min(i.height,b[3]+10))),f'{k}_{m}',1000)
G=['straight','hook','fist','table','sfist'];ims=[o(B+f'g_{g}_s.png') for g in G];b=bb(ims);b=(b[0]-10,b[1]-10,b[2]+10,int(b[3]-150))
for g,i in zip(G,ims):sv(i.crop(b),'g_'+g,420)
i=o(B+'g_hook_m.png');sv(i.crop(b),'g_m',420)
for k in('opp2','opp5','C','L','open'):
    ps=[p for p in sorted(glob.glob(B+k+'_[sm].png')) if not p.endswith('opp5_m.png')];fs=[o(p) for p in ps];b=bb(fs);b=(b[0]-10,max(0,b[1]-10),b[2]+10,b[3]-120)
    for p,i in zip(ps,fs):sv(i.crop(b),p.split('/')[-1][:-4],520)
b=(130,20,670,920);PIN={}
SP={'P':{4:(0,0),5:(.25,.27),6:(.68,-.06),7:(1.37,-.02),8:(.96,-.21),9:(-.72,-.1),11:(1.32,-.60)},'D':{1:(-.03,.24),2:(-.03,-.24),3:(.42,-.03),10:(-.72,.12)}}
for m in 'PD':
    sv(o(B+f'map{m}_s.png').crop(b),'map'+m,540);j=json.load(open(B+f'map{m}.json'));k=max(j['res'])/j['sc'];s=1 if m=='P' else -1
    PIN[m]={n:(round((400+s*y*k-b[0])/540*100,1),round((480-(x-.55)*k-b[1])/900*100,1)) for n,(x,y) in SP[m].items()}
json.dump(PIN,open('/tmp/w/pin.json','w'));print(PIN)
