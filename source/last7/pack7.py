exec(open('/tmp/b/img_body.py').read().split('for f in')[0])
for k,o in dict(pmi='m_pmi',agen='m_agen',subs='n_subs7',pbr='h_pbr',stp='n_stp',isc='n_isc7',bsp='n_bsp').items():
    W=Image.new('RGBA',(840,560),'white')
    for j in(0,1):W.alpha_composite(op(f'loc_f{k}_{j}'),(j*420,0))
    sv(W.convert('RGB'),o,600)
