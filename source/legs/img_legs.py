import sys;from PIL import Image
import numpy as np,os
sys.path.insert(0,'/tmp/b');from legs_data import *;exec(open('/tmp/b/img_body.py').read().split('for f in')[0])
for s in ST:
    k=s[0]
    for md in 'sa':
        p=f'/tmp/rb/{k}_{md}.png'
        im=op(f'{k}_{md}')
        if md=='a' and k in('fig4','hipir'):im=im.rotate(180)
        sv(crop(im),f'l_{k}_{md}')
for g in G:
    for m in g[1]:
        if m[0]:
            W=Image.new('RGBA',(840,560),'white')
            fs=[f'loc_{m[0]}_{j}' for j in(0,1)]
            for j,f in enumerate(fs):a=op(f);W.alpha_composite(a,(j*420,0))
            if m[0]=='bf':pass
            sv(W.convert('RGB'),'m_'+m[0],600)
