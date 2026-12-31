import re,glob,json,os
from PIL import Image
hand=open('/tmp/w/site.py').read()
CSS=re.search(r"CSS='''(.*?)'''",hand,re.S)[1]
CSS+='''.maps.body .map{max-width:300px}.wide.tallpair{max-width:640px}.wide .an{}h2.part{font-size:1.25rem;margin:28px 0 0}.handlink{display:block;background:var(--pan);border-radius:12px;padding:14px 18px;margin:16px 0;text-decoration:none}.handlink strong{display:block;font-size:1.1rem}
@media(max-width:620px){.wide.tallpair{grid-template-columns:1fr 1fr}.maps.body{padding:4px}}'''
S={
'cht':('Calderdale and Huddersfield NHS：頸痛','https://plr.cht.nhs.uk/download/1053/Neck%20Pain%20Advice%20A4'),
'neck':('NHS：頸痛同頸緊','https://www.nhs.uk/conditions/neck-pain-and-stiff-neck/'),
'cneck':('PubMed：Cochrane 頸痛運動回顧','https://doi.org/10.1002/14651858.CD004250.pub5'),
'newc':('Newcastle Hospitals NHS：1 分鐘身體檢查','https://www.newcastle-hospitals.nhs.uk/services/newcastle-occupational-health-service/information-for-staff/physiotherapy/self-help-leaflets/1-minute-body-check'),
'back':('NHS：背痛','https://www.nhs.uk/conditions/back-pain/'),
'ncm':('North Cheshire and Mersey NHS：膊頭活動','https://northcheshireandmersey.nhs.uk/media/luzaxp34/shoulder-range-of-motion-exercises-patient-advice-sheet.pdf'),
'sho':('NHS：膊頭痛','https://www.nhs.uk/symptoms/shoulder-pain/'),
'rbh':('Royal Berkshire NHS：下背痛','http://www.royalberkshire.nhs.uk/media/xxnf2e1w/low-back-pain_mar26.pdf'),
'cback':('PubMed：Cochrane 慢性下背痛運動回顧（2021）','https://doi.org/10.1002/14651858.CD009790.pub2'),
'kent':('Kent Community NHS：下肢運動','https://www.kentcht.nhs.uk/leaflet/lower-limb-strengthening-activities'),
'nhs':('NHS：運動後拉筋','https://www.nhs.uk/live-well/exercise/how-to-stretch-after-exercising/'),
'hip':('NHS：髖部痛','https://www.nhs.uk/conditions/hip-pain/'),
'tees':('South Tees NHS：半跪拉髖前','https://www.southtees.nhs.uk/resources/hip-stretch-in-half-kneeling'),
'pht':('North Cheshire and Mersey NHS：坐骨位肌腱痛','https://northcheshireandmersey.nhs.uk/media/w2qnrtko/proximal-hamstring-tendinopathy.pdf'),
'kents':('Kent Community NHS：拉筋運動','https://www.kentcht.nhs.uk/leaflet/stretching-exercises'),
'pfp':('PubMed：髕股痛最佳做法指引（2024）','https://doi.org/10.1136/bjsports-2024-108110'),
'knee':('NHS：膝頭痛','https://www.nhs.uk/conditions/knee-pain/'),
'pf':('Royal Berkshire NHS：足底筋膜炎','https://www.royalberkshire.nhs.uk/media/413p4ouw/advice-and-exercises-for-patients-with-plantar-fasciitis_jul25.pdf'),
'sir':('Sirona NHS：跟腱痛','https://sirona-cic.org.uk/home/leaflet-library/leaflet-achilles-tendinopathy'),
'lpta':('Leicestershire NHS：跟腱痛','https://www.leicspart.nhs.uk/wp-content/uploads/2026/08/LPT-CHSMSK22-Achilles-Tendinopathy.pdf'),
'abu':('Aneurin Bevan NHS：足底筋膜痛','https://abuhb.nhs.wales/files/patient-information-leaflets1/foot-care-podiatry/plantar-fasciopathy-management-guide-piu1457-1'),
'bj':('PubMed：腳踭痛最佳做法指引（2021）','https://doi.org/10.1136/bjsports-2019-101970'),
'heel':('NHS：腳踭痛','https://www.nhs.uk/conditions/foot-pain/heel-pain/'),
'cuh':('Cambridge University Hospitals：臀肌腱痛','https://www.cuh.nhs.uk/patient-information/gluteal-tendinopathy'),
'itb':('Kent Community NHS：髂脛束綜合症','https://www.kentcht.nhs.uk/leaflet/iliotibial-band-syndrome')}
SZ={}
for d in('/tmp/gsite/img/','/tmp/site/img/'):
    for p in glob.glob(d+'*.webp'):SZ.setdefault(os.path.basename(p)[:-5],Image.open(p).size)
im=lambda n,alt:f'<img src="img/{n}.webp" width="{SZ[n][0]}" height="{SZ[n][1]}" alt="{alt}" loading="lazy">'
B=lambda t:f'<span class="k b">藍色</span>{t}'
def ex(t,k,cap,mus,steps,dose):
    tall=SZ['b_'+k+'_s'][0]/SZ['b_'+k+'_s'][1]<.95
    return f'<div class="ex"><h3>{t}</h3><div class="figs wide{" tallpair" if tall else ""}"><figure>{im("b_"+k+"_s",cap)}<figcaption>{cap}</figcaption></figure><figure class="an">{im("b_"+k+"_a",mus)}<figcaption>{B(mus)}</figcaption></figure></div><ol>{"".join(f"<li>{s}</li>" for s in steps)}</ol><p class="dose">{dose}</p></div>'
L=[
(1,'頸側同膊頭頂','望電腦、夾電話之後，頸側到膊頭頂緊同痛。',[ex('側頭','neckside','頭側向左，拉右邊','斜方肌上段、提肩胛肌同頸側肌肉拉長緊',['坐直，兩邊膊頭放鬆。','耳仔慢慢側向一邊膊頭，面向前，唔好轉頭。','返返中間，再做另一邊。'],'停 5 秒，每邊 5 至 10 次')],
 '唔好用手大力拉個頭落去。做嗰陣頭暈就即刻停。','Cochrane 回顧認為淨係拉筋對頸痛未見有好處，加埋頸同膊頭嘅力量訓練先較有幫助。手臂麻、手凍，要見 GP。',['cht','cneck','neck']),
(2,'頸後','低頭睇手機之後，頸後面緊。',[ex('低頭','neckfwd','下巴慢慢收向胸口','頸後肌肉拉長緊',['坐直，膊頭放鬆。','下巴慢慢收向胸口。','停一停，再慢慢抬返起。'],'停 5 秒，5 至 10 次')],
 '唔好用手壓後腦。頭暈就停。','頸硬到下巴掂唔到胸口，兼發燒、怕光或者嘔，要即刻求醫。',['cht','cneck','neck']),
(3,'上背，兩塊肩胛骨中間','坐得耐，上背攰同僵硬。',[ex('抱膊轉身','twist','兩手交叉放膊頭，上身轉向右','菱形肌拉長緊（斜方肌已隱藏）',['坐直，兩手交叉放喺對面膊頭。','屁股坐定，上身慢慢轉向一邊。','返返中間，再轉另一邊。'],'停 10 秒，兩邊都做')],
 '唔好用力扭或者彈。','痛喺兩塊肩胛骨中間而唔係淨係攰，NHS 建議見 GP。連胸口都痛，即刻叫救護車。',['newc','back']),
(4,'胸口同膊頭前','寒背、揸車、打字之後，膊頭前面緊。',[ex('門框拉胸','pec','前臂貼門框，身體轉離隻手','胸大肌拉長緊',['手肘屈成直角，前臂貼住門框，手肘同膊頭差唔多高。','同一邊腳向後，另一隻腳踏前。','身體慢慢向前同轉離隻手，胸口有輕微拉感就停。'],'30 秒 × 5 次，每日 3 次')],
 '手指發麻就停，手肘放低啲再試。膊頭曾經甩骹，唔好做。','胸口突然痛、壓住咁、痛去手臂或者下巴，唔係拉筋問題，即刻叫救護車。',['ncm','sho']),
(5,'膊頭後面同外側','伸手向後、著衫時，膊頭後面緊。',[ex('手臂橫過胸口','cross','左手扶住右手肘，拉向胸口','三角肌後束同肩袖後面嘅肌肉拉長緊（斜方肌已隱藏）',['一隻手橫過胸口。','另一隻手扶住手肘附近，輕輕拉向自己。','膊頭放低，唔好縮高。'],'20 秒 × 5 次，每日 3 次')],
 '膊頭前面夾住咁痛，就將手臂放低啲，仲痛就停。','跌親之後郁唔到、膊頭變形，或者又紅又熱，要即刻求醫。2 星期都冇好轉就見 GP。',['ncm','sho']),
(6,'下背','坐得耐或者彎腰之後，腰攰同緊。',[ex('單膝抱胸','kneechest','兩手抱住右邊小腿，膝頭拉向胸口','臀大肌同下背豎脊肌拉長緊',['瞓低，兩邊膝頭屈起，腳板踩實。','兩手抱住一邊膝頭下面，慢慢拉向胸口。','停一停就放返低，再做另一邊。'],'停幾秒，每邊 5 次')],
 '痛由腰射落腳，做完更加痛就停。','Cochrane 回顧（249 項研究）：運動令慢性下背痛平均減少約 15 分（100 分滿分），證據中等。保持活動比邊款運動更重要。兩隻腳都麻或者冇力、下體或者肛門附近麻、大小便有變，即刻去急症室。',['rbh','cback','back']),
(7,'屁股','坐得耐，屁股深處緊或者痛。',[ex('瞓低 4 字腳','fig4','右腳踝放左大髀，兩手抱住左大髀後面','梨狀肌同臀中肌（由下面望，臀大肌已隱藏）',['瞓低，兩邊膝頭屈起。','一隻腳踝放喺另一邊大髀上面。','兩手抱住下面嗰隻大髀後面，慢慢拉向自己。'],'30 秒 × 3 次，兩邊都做')],
 '痛喺髖骨最外側，唔好做呢個，請睇第 13 個位置。','腳底或者小腿麻，可能係神經，唔好加力拉。持續就見 GP。',['kent','nhs','hip']),
(8,'髖前面','坐得耐，企起身時大髀罅前面緊。',[ex('半跪拉髖前','lunge','右膝跪地，盆骨向前移','髂腰肌同股直肌拉長緊（腹肌已隱藏）',['一邊膝頭跪地，下面墊條毛巾，另一隻腳踏前。','收緊屁股，身體保持直。','盆骨慢慢向前移，髖前面有拉感就停。'],'30 秒，兩邊都做')],
 '唔好靠拗腰去加深。膝頭跪唔到就唔好做。','髖突然好痛、企唔到或者發燒，要即刻求醫。',['kent','tees','hip']),
(9,'大髀後面','跑步或者坐得耐，大髀後面緊。',[ex('瞓低拉大髀後','ham','兩手抱住右大髀後面，腳慢慢伸直','膕繩肌拉長緊',['瞓低，一邊膝頭屈起踩實。','另一隻腳提高，兩手抱住大髀後面。','慢慢伸直膝頭，微微屈都得，有拉感就停。'],'15 至 20 秒，兩邊都做')],
 '痛喺坐骨嗰點，坐低就痛，唔好拉。拉會壓住條肌腱，可能更痛。','跑步時突然「啪」一聲再瘀咗，可能係撕裂，要求醫，唔好拉。',['nhs','pht']),
(10,'大髀前面同膝頭','跑步、落樓梯之後，大髀前面緊，膝頭前面痛。',[ex('企住拉大髀前','quad','左手扶牆，右手捉住腳踝拉向屁股','股四頭肌拉長緊',['一隻手扶牆。','另一隻手捉住同一邊腳踝，慢慢拉向屁股。','兩邊膝頭靠近，身體保持直。'],'15 至 20 秒，兩邊都做')],
 '屈膝時膝頭前面更加痛，就唔好拉到盡。','髕骨附近痛，指引建議主力做髖同膝嘅力量訓練，拉筋只係輔助。膝頭又腫又熱、卡住，或者受唔到力，要求醫。',['nhs','kents','pfp','knee']),
(11,'小腿同跟腱','跑步、行樓梯之後，小腿緊或者跟腱痛。',[ex('推牆，後腳伸直','calf','右腳喺後，膝頭伸直，腳踭貼地','腓腸肌同比目魚肌拉長緊',['兩手推牆，一隻腳踏後。','後腳膝頭伸直，腳尖向前，腳踭貼地。','身體慢慢向前，小腿有拉感就停。'],'30 秒 × 6 次，每日 2 至 3 次'),
 ex('推牆，後腳微屈','calfbent','同一姿勢，後腳膝頭屈少少','比目魚肌同跟腱拉長緊',['兩隻腳企近啲。','後腳膝頭屈低，腳踭繼續貼地。','拉感會落到小腿較低嘅位。'],'30 秒 × 6 次，每日 2 至 3 次')],
 '痛喺跟腱黐住腳踭骨嗰點，唔好做深嘅小腿拉筋。','跟腱痛最重要係慢慢加力量訓練，唔係拉筋。聽到「啪」一聲之後踮唔到腳，要即刻求醫。淨係一邊小腿又腫又熱又痛，可能係血塊，亦要即刻求醫。',['pf','sir','lpta']),
(12,'腳底同腳踭','朝早落床第一步，腳踭底痛。常見係足底筋膜炎。',[ex('坐低拉腳底','plantar','右腳放左大髀，右手將腳趾拉向小腿','腳底嘅肌肉拉長緊',['坐低，痛嗰隻腳放喺另一邊大髀上面。','用手將腳趾同腳掌慢慢拉向小腿。','腳弓有拉感就停。落床行第一步之前做最好。'],'30 秒 × 3 次')],
 '唔好赤腳行硬地。','指引建議拉腳底、合適嘅鞋同鞋墊一齊做。拉筋可以短期減少第一步嘅痛。腳麻或者有糖尿病，請先見 GP 或者足病診療師。',['abu','bj','heel']),
(13,'髖外側同膝頭外側','瞓側、行樓梯、跑步時，髖骨外側或者膝頭外側痛。',[],
 '髖外側痛唔好拉。拉筋會壓住嗰度嘅肌腱，Cambridge 醫院叫病人避免任何拉筋。','髖外側：唔好蹺腳；企嘅時候唔好將體重側晒去一邊；瞓側時兩膝中間夾個枕頭。膝外側：好痛就先休息一個星期左右，再搵物理治療師教髖同膝嘅活動度同力量訓練。所以呢度冇放自己做嘅拉筋動作。',['cuh','itb','hip']),
]
# (x%, y%) on each map
PIN=json.load(open('/tmp/b/pinb.json')) if os.path.exists('/tmp/b/pinb.json') else {'F':{},'B':{}}
def pins(m):return ''.join(f'<a class="pin" href="{"hand.html" if n=="手" else "#p"+n}" style="left:{x}%;top:{y}%" aria-label="{"手部" if n=="手" else n+". "+next(l[1] for l in L if str(l[0])==n)}">{n}</a>' for n,x,y in PIN[m])
def link(k):t,u=S[k];return f'<a href="{u}">{t}</a>'
sec=''.join(f'''<section id="p{n}"><h2><span class="num">{n}</span>{t}</h2><p>{d}</p>{"".join(e)}
<p class="no"><strong>唔好做：</strong>{no}</p><p class="ev"><strong>要知：</strong>{ev}</p><p class="src">出處：{"、".join(link(k) for k in src)}</p><p class="top"><a href="#map">返去揀位置</a></p></section>''' for n,t,d,e,no,ev,src in L)
nav=''.join(f'<li><a href="#p{l[0]}"><span class="num">{l[0]}</span>{l[1]}</a></li>' for l in L)+'<li><a href="hand.html"><span class="num">手</span>手、手腕同前臂（11 個位）</a></li>'
foot=re.search(r'<footer>.*?</footer>',open('/tmp/site/index.html').read(),re.S)[0]
H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>邊度痛，點樣拉</title><meta name="description" content="全身 13 個痛位，加手部 11 個，逐個睇拉筋方法、次數同要避開嘅動作。"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><h1>邊度痛，點樣拉</h1><p>撳返你痛嗰個位。每個位置都有動作圖、肌肉圖、次數，同埋要避開嘅動作。圖用右邊做例子，左邊痛就反轉做。</p></header><main>
<div id="map" class="maps body"><figure class="map"><div>{im("b_map_s","身體前面")}{pins("F")}</div><figcaption>前面</figcaption></figure><figure class="map"><div>{im("b_mapb_s","身體後面")}{pins("B")}</div><figcaption>後面</figcaption></figure></div>
<ul class="list">{nav}</ul>
<a class="handlink" href="tendons.html"><strong>14 條肌腱：拉定練？</strong>跟腱、網球肘、媽媽手等，逐條睇應該拉筋定係練力</a>
<a class="handlink" href="head.html"><strong>頭面、耳、脷同喉嚨 69 條肌肉</strong>逐條睇位置同作用，寫明邊啲有得拉、邊啲冇</a>
<a class="handlink" href="trunk.html"><strong>軀幹、頸同上臂 79 條肌肉</strong>頸、背、胸、肚同膊頭，逐條睇位置、作用同拉法</a>
<a class="handlink" href="forearm.html"><strong>前臂同手 30 條肌肉</strong>由手踭到手指，逐條睇位置、作用同拉法</a>
<a class="handlink" href="pelvis.html"><strong>盆底 10 條肌肉</strong>逐條睇位置、作用同放鬆方法</a>
<a class="handlink" href="legs.html"><strong>下肢 52 條肌肉</strong>由髖到腳趾，逐條睇位置、作用同拉法</a>
<div class="stop"><h2>先睇呢度</h2><p>以下情況唔好自己拉，即刻求醫：</p><ul><li>胸口痛，或者痛去手臂、下巴。</li><li>兩隻腳都麻或者冇力，下體附近麻，大小便有變。</li><li>跌親或者撞親之後好痛、變形，或者企唔到。</li><li>關節又紅又熱又腫，或者痛兼發燒。</li><li>手腳突然冇力或者冇感覺。</li></ul><p>自己處理 2 星期都冇好轉、越嚟越痛，或者有麻痺，就去見 GP。</p></div>
<p><strong>拉幾大力先啱？</strong>有輕微拉感就夠，慢慢呼吸，唔好彈。唔好痛過 3/10，做完 30 分鐘內應該退返。第二朝痛咗，就減少次數或者停。</p>
{sec}</main>
{foot}</body></html>'''
open('/tmp/gsite/index.html','w').write(H)
h=open('/tmp/site/index.html').read()
if 'index.html">返去全身' not in h:h=h.replace('<header>','<header><p><a href="index.html">返去全身</a></p>',1)
if 'forearm.html' not in h:h=h.replace('<div class="stop">','<p id="handfore"><a href="forearm.html">前臂同手 30 條肌肉：逐條睇位置、作用同拉法</a></p><div class="stop">',1)
open('/tmp/gsite/hand.html','w').write(h)
