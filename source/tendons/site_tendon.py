"""Builds tendons.html (phase 7). First packs pictures."""
import re,sys,os;sys.path.insert(0,'/tmp/b')
exec(open('/tmp/b/img_body.py').read().split('for f in')[0])
from tendon_data import *
if 'nopack' not in sys.argv:
    for k in('heelup','wallsit','bridge','wrhold'):sv(crop(op(k+'_s')),f'b_{k}_s',900 if k=='bridge' else 620)
    for g,L_ in G:
        for t in L_:
            Wm=Image.new('RGBA',(840,560),'white')
            for j in(0,1):Wm.alpha_composite(op(f'loc_t{t[0]}_{j}'),(j*420,0))
            sv(Wm.convert('RGB'),'t_'+t[0],600)
exec(open('/tmp/b/site_body.py').read().split("L=[\n")[0])
from tendon_data import *
CSS+=re.search(r"CSS\+='''(.*?)'''",open('/tmp/b/site_fore.py').read(),re.S)[1]
CSS+='''.vd{display:inline-block;margin:0 0 8px;padding:4px 10px;border-radius:999px;font-size:.88rem;font-weight:600;border:1.5px solid currentColor}.vd.no{color:#a61b1b}.vd.load,.vd.mix{color:#0b5a9c}.vd.rest{color:#7a4a00}.mu ul{margin:0;padding-left:1.1em}.mu h4{margin:10px 0 2px;font-size:.92rem;opacity:.75;font-weight:600}.mu p{margin:4px 0}.xpic{max-width:520px;margin-inline:auto}.xpic img{width:100%;height:auto}@media(prefers-color-scheme:dark){.vd.no{color:#ff9d92}.vd.load,.vd.mix{color:#8cc4ff}.vd.rest{color:#f2c27a}}'''
lk=lambda s:'、'.join(f'<a href="{SR[k][1]}">{SR[k][0]}</a>' for k in s)
def card(t):
    k,zh,en,mu,spot,trig,(c,v),why,do,av,src,note=t
    d=''.join('<li>'+(f'<a href="{h}">{x}</a>' if h else x)+'</li>' for x,h in do)
    return f'''<article class="mu" id="t-{k}"><div class="loc">{im("t_"+k,zh+"嘅位置")}</div><h3>{zh}</h3><p class="en"><span lang="en">{en}</span></p><p class="vd {c}">{v}</p><dl><dt>肌肉</dt><dd>{mu}</dd><dt>痛點</dt><dd>{spot}</dd><dt>常見</dt><dd>{trig}</dd></dl><p>{why}</p><h4>可以做</h4><ul>{d}</ul><h4>避開</h4><p>{av}</p>{f"<p class=note>{note}</p>" if note else ""}<p class=src>出處：{lk(src)}</p></article>'''
def ex(x):
    k,t,i,c,steps,dose,no,src,who=x
    return f'''<section id="x-{k}"><h2>{t}</h2><figure class="xpic">{im(i,c)}<figcaption>{c}</figcaption></figure><ol>{"".join(f"<li>{s}</li>" for s in steps)}</ol><p class="dose">{dose}</p><p class="no"><strong>小心：</strong>{no}</p><p><strong>用喺：</strong>{who}</p><p class=src>出處：{lk(src)}</p><p class="top"><a href="#list">返去肌腱名單</a></p></section>'''
H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>14 條肌腱：拉定練？</title><meta name="description" content="14 條常見會痛嘅肌腱，逐條睇位置、痛點、應該拉筋定係練力。"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><p><a href="index.html">返去全身</a></p><h1>14 條肌腱：拉定練？</h1><p>肌腱係肌肉連去骨嗰條帶。肌腱痛多數要慢慢練力，唔係愈拉愈好，有幾條仲會愈拉愈痛。圖入面藍色係肌腱，紅色係佢嘅肌肉。</p></header><main>
<ul class="jump" id="list">{"".join(f'<li><a href="#g{n}">{g}（{len(l)}）</a></li>' for n,(g,l) in enumerate(G))}<li><a href="#ex">{len(X)} 個練力動作</a></li></ul>
<div class="stop"><h2>先睇呢度</h2><p>以下情況要即刻求醫：</p><ul><li>突然「啪」一聲，跟住冇力、踮唔起腳或者舉唔起手。</li><li>關節又紅又熱又腫，兼發燒。</li><li>手指整條腫起，屈住先舒服，一拉直就劇痛。</li></ul><p>食緊氟喹諾酮類抗生素（例如 ciprofloxacin）而肌腱突然痛，要停止運動，即日問醫生。</p></div>
<p><strong>練到幾痛先啱？</strong>做嗰陣有少少痛可以接受，但第二日唔應該痛咗。痛咗就減重量或者次數。多數要成 12 星期先見到分別。</p>
{"".join(f'<h2 class="part" id="g{n}">{g}</h2><div class="mus">{"".join(map(card,l))}</div>' for n,(g,l) in enumerate(G))}
<h2 class="part" id="ex">{len(X)} 個練力動作</h2>{"".join(map(ex,X))}</main>
<footer><p>呢頁係一般資料，唔係診斷。圖係電腦模型，唔係真人相。藍色範圍係按肌肉兩端嘅位置標出，唔係逐條肌腱獨立掃描。</p>
<p>肌肉同骨骼圖：改自 <a href="https://www.z-anatomy.com/">Z-Anatomy</a> 同 BodyParts3D（© The Database Center for Life Science，CC BY 4.0）。髕腱係按標準位置自己畫，未經解剖老師審核。本頁嘅圖以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh_TW">CC BY-SA 4.0</a> 發佈，轉用要註明出處同用返同一個授權。人體外形：MakeHuman（CC0）。</p></footer></body></html>'''
open('/tmp/gsite/tendons.html','w').write(H);print(len(H))
