"""Builds head.html (69 muscles) and pelvis.html (10 muscles), phase 6."""
import json,re,sys;sys.path.insert(0,'/tmp/b')
exec(open('/tmp/b/site_body.py').read().split("L=[\n")[0])
from head_data import *
CSS+=re.search(r"CSS\+='''(.*?)'''",open('/tmp/b/site_fore.py').read(),re.S)[1]
S.update({'gst':("Guy's and St Thomas' NHS：張口運動",'https://www.guysandstthomas.nhs.uk/health-information/jaw-opening-exercises-and-advice'),
'cuhj':('Cambridge University Hospitals：下巴伸展','https://www.cuh.nhs.uk/patient-information/jaw-stretching-exercises'),
'stg':("St George's NHS：脷部運動",'https://www.stgeorges.nhs.uk/wp-content/uploads/2023/10/SLT_TEX.pdf'),
'chft':('Calderdale and Huddersfield NHS：面癱伸展','https://plr.cht.nhs.uk/download/905/Facial%20Palsy%20Stretches%20A4'),
'ply':('Plymouth Hospitals NHS：面癱小冊子','https://www.plymouthhospitals.nhs.uk/display-pil/pil-facial-palsy-booklet-4062'),
'ruh1':('Royal United Hospitals Bath：盆底放鬆運動','https://ruh.nhs.uk/patients/patient_information/PHY090_Relaxation_Exercises_for_the_Pelvis.pdf'),
'ruh2':('Royal United Hospitals Bath：放鬆盆底','https://ruh.nhs.uk/patients/patient_information/PHY046_Relaxing_the_Pelvic_Floor.pdf'),
'loth':('NHS Lothian：盆底過緊','https://services.nhslothian.scot/urologyphysiotherapy/wp-content/uploads/sites/6/2024/12/Overactive-Pelvic-Floor-Muscles-v2.1.pdf')})
R=json.load(open('/tmp/b/jawmeas.json'));NM={s[0]:s[1] for s in STH+STP};link=lambda k:f'<a href="{S[k][1]}">{S[k][0]}</a>'
def st(s,G):
    k,t,i,c,steps,dose,no,src,note=s;tgt='、'.join(f'<a href="#m{m[3]}">{m[1]}</a>' for g in G for m in g[1] if m[7]==k)
    ex='<p><strong>跟住可以做：</strong><a href="legs.html#s-butterfly">坐低腳掌對腳掌</a>，或者<a href="trunk.html#s-child">跪低向前伸</a>（膝頭打開闊啲）。兩個都係拉盆底周圍嘅肌肉。</p>' if k=='pf' else ''
    return f'''<section id="s-{k}"><h2>{t}</h2><div class="ex"><figure class="an one">{im(i,c)}<figcaption>{c}</figcaption></figure><ol>{"".join(f"<li>{x}</li>" for x in steps)}</ol><p class="dose">{dose}</p></div>{ex}
<p class="no"><strong>小心：</strong>{no}</p><p><strong>主要對象：</strong>{tgt}</p>{f"<p class=note>{note}</p>" if note else ""}<p class=src>出處：{"、".join(link(x) for x in src)}</p><p class="top"><a href="#list">返去肌肉名單</a></p></section>'''
def mc(m):
    k,zh,en,no,o,i,a,s,note=m;fig=f'<div class="loc">{im(("n_h_" if k in("tra","io","pyr","spc") else "n_")+k,zh+"嘅位置")}</div>' if k else '<div class="loc none">圖待補</div>'
    if s=='neck':q='<a href="trunk.html#s-neckext">抬高下巴</a>'
    elif s:
        v=R[k]['side' if s=='side' else 'open'] if s in('jaw','side') else None
        q=f'<a href="#s-{s}">{NM[s]}</a>'+(f'<span class="pc">模型拉長約 {v:.0f}%</span>' if v else '<span class="pc">方向按位置推斷，冇量度</span>' if s!='pf' else '<span class="pc">係放鬆，唔係直接拉</span>')
    else:q=None
    if q is None:
        t=note.replace('冇拉法。','');q='冇'
        return card(fig,zh,en,no,o,i,a,q,t)
    return card(fig,zh,en,no,o,i,a,q,note)
def card(fig,zh,en,no,o,i,a,q,note):
    return f'<article class="mu" id="m{no}">{fig}<h3>{zh}</h3><p class="en"><span lang="en">{en}</span> · TA2 {no}</p><dl><dt>起點</dt><dd>{o}</dd><dt>終點</dt><dd>{i}</dd><dt>作用</dt><dd>{a}</dd><dt>拉法</dt><dd>{q}</dd></dl>{f"<p class=note>{note}</p>" if note else ""}</article>'
CSS+='.an.one{max-width:640px;margin-inline:auto}.an.one img{background:#fff;border-radius:10px;width:100%;height:auto}section .note{font-size:.92rem;opacity:.85}'
def page(fn,title,desc,intro,G,ST,red,extra):
    foot=f'''<footer><p>呢頁係一般資料，唔係診斷。圖係電腦模型，唔係真人相。藍色係嗰條肌肉，粉紅色平面係切開嘅骨。</p><p>肌肉名同編號跟 Terminologia Anatomica 第 2 版（TA2）。起點、終點同作用係一般解剖學知識。{extra}</p>
<p>肌肉同骨骼圖：改自 <a href="https://www.z-anatomy.com/">Z-Anatomy</a> 同 BodyParts3D（© The Database Center for Life Science，CC BY 4.0）。本頁嘅圖以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh_TW">CC BY-SA 4.0</a> 發佈，轉用要註明出處同用返同一個授權。</p></footer>'''
    H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><p><a href="index.html">返去全身</a></p><h1>{title}</h1><p>{intro}</p></header><main>
<ul class="jump" id="list">{"".join(f'<li><a href="#g{n}">{g[0]}（{len(g[1])}）</a></li>' for n,g in enumerate(G))}<li><a href="#st">{len(ST)} 個動作</a></li></ul>
<div class="stop"><h2>先睇呢度</h2>{red}</div>
{"".join(f'<h2 class="part" id="g{n}">{g[0]}</h2><div class="mus">{"".join(map(mc,g[1]))}</div>' for n,g in enumerate(G))}
<h2 class="part" id="st">{len(ST)} 個動作</h2>{"".join(st(s,G) for s in ST)}</main>{foot}</body></html>'''
    open('/tmp/gsite/'+fn,'w').write(H);print(fn,len(H))
page('head.html','頭面、耳、脷同喉嚨 69 條肌肉','頭面、眼、耳、脷同喉嚨 69 條肌肉，逐條睇位置、作用同有冇拉法。','左右當一條計，每條都有位置圖、起點、終點同作用。好多細肌肉根本冇得拉，頁面會直接寫「冇」。',HEAD,STH,
'<p>以下情況要即刻求醫：</p><ul><li>突然一邊面跌低、手腳冇力，或者講嘢唔清楚。</li><li>突然睇嘢重影，或者一邊眼皮跌低。</li><li>突然吞唔到嘢，或者呼吸有困難。</li><li>下巴撞親之後變形，或者卡住合唔埋。</li></ul><p>咬嘢時太陽穴痛，兼頭痛或者視力變差，都要即日見醫生。</p>','「模型拉長」係電腦模型將下巴張開約 37 毫米，或者移向右約 1 厘米，再同合埋個口比較，唔係真人量度。')
page('pelvis.html','盆底 10 條肌肉','盆底同會陰 10 條肌肉，逐條睇位置、作用同放鬆方法。','左右當一條計，每條都有位置圖。盆底肌肉唔可以好似小腿咁直接拉，主要靠呼吸放鬆。',PEL,STP,
'<p>以下情況要即刻求醫：</p><ul><li>會陰或者大髀內側突然麻痺。</li><li>突然排唔到尿，或者忍唔住大小便。</li><li>腰痛兼兩隻腳冇力。</li></ul><p>有血尿、發燒或者持續盆腔痛，要盡快見醫生。</p>','')
