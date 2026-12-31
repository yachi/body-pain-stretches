import sys;from PIL import Image
import numpy as np,os
sys.path.insert(0,'/tmp/b');from fore_data import *;exec(open('/tmp/b/img_body.py').read().split('for f in')[0])
for k in('sup','pron'):
    for md in 'sa':sv(crop(op(f'{k}_{md}')),f'f_{k}_{md}')
op2=lambda k:Image.open(f'/tmp/r2/{k}.png').convert('RGBA')
for a_,b_ in(('efist_s','f_efist_s'),('efist_m','f_efist_a')):sv(crop(op2(a_)),b_,900)
for a_,b_ in(('hk_m','f_hook_a'),('opp5b_m','f_opp5_a')):
    i=crop(op2(a_));sv(i.crop((0,0,i.width,int(i.height*.9))),b_,520)
for g in G:
    for m in g[1]:
        if m[0]:
            W=Image.new('RGBA',(840,560),'white')
            fs=[f'loc_{m[0]}_{j}' for j in(0,1)]
            for j,f in enumerate(fs):a=op(f);W.alpha_composite(a,(j*420,0))
            if m[0]=='bf':pass
            sv(W.convert('RGB'),'h_'+m[0],600)
