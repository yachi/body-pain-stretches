"""Builds legs.html (phase 3)."""
import json,re,sys,html;sys.path.insert(0,'/tmp/b')
exec(open('/tmp/b/site_body.py').read().split("L=[\n")[0])
from legs_data import *
from legmus import REC
S.update({'cuhs':('Cambridge University Hospitals：髖部拉筋','https://www.cuh.nhs.uk/patient-information/stretches-for-the-hip'),
'pir':('PubMed：梨狀肌拉長位置嘅超聲波彈性研究（2024）','https://pubmed.ncbi.nlm.nih.gov/38593993'),
'ser':('PMC：髖外轉短肌遺體量度研究','https://pmc.ncbi.nlm.nih.gov/articles/PMC5717482/'),
'add':('PubMed：內收肌超聲波彈性研究','https://pubmed.ncbi.nlm.nih.gov/32019680'),
'geh':('George Eliot Hospital NHS：小腿骨痛','https://www.geh.nhs.uk/patients-and-visitors/patients/patient-leaflets/shin-splints'),
'shins':('NHS：小腿骨痛','https://www.nhs.uk/conditions/shin-splints'),
'pero':('Kent Community NHS：腓骨肌腱痛','https://www.kentcht.nhs.uk/leaflet/peroneal-tendinopathy'),
'neu':('JOSPT：髖部肌肉動作（Neumann 2010）','https://www.jospt.org/doi/10.2519/jospt.2010.3025')})
R=json.load(open('/tmp/b/legmeas.json'));NM={s[0]:s[1] for s in ST};MN={m[0]:m[1] for g in G for m in g[1] if m[0]}
STR3=dict(re.findall(r"(\w+)='([^']*)'",re.search(r'STR3=dict\((.*?)\)',open('/tmp/b/ren.py').read())[1]))
HID=dict(lunge='',fig4='臀大肌已隱藏',hipir='臀大肌同臀中肌已隱藏',calfbent='腓腸肌已隱藏',calftoe='腓腸肌同比目魚肌已隱藏',butterfly='縫匠肌同股直肌已隱藏')
link=lambda k:f'<a href="{S[k][1]}">{S[k][0]}</a>'
short=lambda t:t.split('（')[0]
def st(s):
    k,t,cap,steps,dose,no,src=s;w,h=SZ['l_'+k+'_s'];tall=w/h<.95;mus='、'.join(short(MN[q]) for q in STR3[k].split() if q in MN)+('、髂脛束' if k=='itb' else '')
    mc=B(mus+('（'+HID[k]+'）' if HID.get(k) else ''));tgt='、'.join(f'<a href="#m{m[3]}">{short(m[1])}</a>' for g in G for m in g[1] if m[7]==k)
    return f'''<section id="s-{k}"><h2>{t}</h2><div class="ex"><div class="figs wide{" tallpair" if tall else ""}"><figure>{im("l_"+k+"_s",cap)}<figcaption>{cap}</figcaption></figure><figure class="an">{im("l_"+k+"_a",mus)}<figcaption>{mc}</figcaption></figure></div><ol>{"".join(f"<li>{x}</li>" for x in steps)}</ol><p class="dose">{dose}</p></div>
<p class="no"><strong>小心：</strong>{no}</p><p><strong>主要拉：</strong>{tgt}</p>{"<p class=src>出處："+"、".join(link(x) for x in src)+"</p>" if src else ""}<p class="top"><a href="#list">返去肌肉名單</a></p></section>'''
def mc(m):
    k,zh,en,no,o,i,a,s,note=m;fig=f'<div class="loc">{im("m_"+k,zh+"嘅位置")}</div>' if k else '<div class="loc none">圖待補</div>'
    v=R.get(k,{}).get(s) if k and s else None
    q=''
    if s:q=f'<dt>拉法</dt><dd><a href="#s-{s}">{NM[s]}</a>'+(f'<span class="pc">模型拉長約 {v:.0f}%</span>' if v is not None and v>=1.5 else '<span class="pc">方向啱，但模型量到嘅變化好細</span>' if v is not None else '')+'</dd>'
    return f'<article class="mu" id="m{no}">{fig}<h3>{zh}</h3><p class="en"><span lang="en">{en}</span> · TA2 {no}</p><dl><dt>起點</dt><dd>{o}</dd><dt>終點</dt><dd>{i}</dd><dt>作用</dt><dd>{a}</dd>{q}</dl>{f"<p class=note>{note}</p>" if note else ""}</article>'
CSS+='''.mus{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:16px;margin:14px 0 34px}.mu{background:var(--pan);border-radius:12px;padding:14px;scroll-margin-top:12px;min-width:0}.mu h3{margin:10px 0 0;font-size:1.1rem}.mu .en{margin:0 0 8px;font-size:.86rem;opacity:.75}.mu dl{display:grid;grid-template-columns:3em 1fr;gap:4px 10px;margin:0;font-size:.95rem}.mu dt{opacity:.7}.mu dd{margin:0}.mu .note{font-size:.86rem;margin:8px 0 0;opacity:.85}.pc{display:block;font-size:.86rem;opacity:.8}.loc{background:#fff;border-radius:8px;overflow:hidden;text-align:center;min-height:120px}.loc img{width:100%;height:auto;display:block}.loc.none{display:grid;place-items:center;color:#555;aspect-ratio:3/2}.jump{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.jump a{display:block;background:var(--pan);border-radius:10px;padding:12px 14px;text-decoration:none}'''
C=re.search(r'<footer>.*?</footer>',open('/tmp/site/index.html').read(),re.S)[0]
foot=f'''<footer><p>呢頁係一般資料，唔係診斷。人體同肌肉圖係電腦模型，唔係真人相。</p><p>肌肉名同編號跟 Terminologia Anatomica 第 2 版（TA2）。起點、終點同作用係一般解剖學知識，髖部作用可以睇 {link("neu")}。「模型拉長」係電腦模型同企直時比較，唔係真人量度，只可以用嚟睇方向。</p>
<p>肌肉同骨骼圖：改自 <a href="https://www.z-anatomy.com/">Z-Anatomy</a> 同 BodyParts3D（© The Database Center for Life Science，CC BY 4.0）。本頁嘅圖以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh_TW">CC BY-SA 4.0</a> 發佈，轉用要註明出處同用返同一個授權。人體外形：MakeHuman（CC0）。</p></footer>'''
H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>下肢 52 條肌肉同拉法</title><meta name="description" content="由髖到腳趾 52 條肌肉，逐條睇位置、作用同拉筋方法。"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><p><a href="index.html">返去全身</a></p><h1>下肢 52 條肌肉同拉法</h1><p>由髖到腳趾，左右當一條計。每條都有起點、終點同作用，每條都有位置圖，拉得到嘅會連去 16 個拉筋動作。圖用右腳做例子。</p></header><main>
<ul class="jump" id="list">{"".join(f'<li><a href="#g{n}">{g[0]}（{len(g[1])}）</a></li>' for n,g in enumerate(G))}<li><a href="#st">16 個拉筋動作</a></li></ul>
<div class="stop"><h2>先睇呢度</h2><p>以下情況唔好自己拉，要求醫：</p><ul><li>一邊小腿突然又腫又熱又痛，可能係血塊，要即刻求醫。</li><li>兩隻腳都麻或者冇力，下體附近麻，大小便有變，要即刻求醫。</li><li>跌親之後企唔到，或者聽到「啪」一聲之後踮唔到腳，要即刻求醫。</li></ul><p>有輕微拉感就夠，唔好彈，唔好痛過 3/10。</p></div>
{"".join(f'<h2 class="part" id="g{n}">{g[0]}</h2><div class="mus">{"".join(map(mc,g[1]))}</div>' for n,g in enumerate(G))}
<h2 class="part" id="st">16 個拉筋動作</h2>{"".join(map(st,ST))}</main>{foot}</body></html>'''
open('/tmp/gsite/legs.html','w').write(H);print(len(H))
