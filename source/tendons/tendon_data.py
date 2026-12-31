# key,name,English,muscle,sore spot,typical trigger,(verdict class,verdict),why,do list[(text,href or None)],avoid,sources,note
W=('load','重點係練力');M=('mix','練力為主，可以輕輕拉');N=('no','唔好拉，要練力');R=('rest','先休息，再慢慢郁')
LOW=[
('ach','跟腱','Calcaneal tendon','腓腸肌、比目魚肌','腳踭上面 2 至 6 厘米，或者腳踭骨後面','跑步、跳，或者突然行多咗',M,'醫院單張話練力比拉筋重要。痛喺腳踭骨嗰種，拉筋可以令佢更痛。',[('踮腳停住','#x-heel'),('痛喺中段先可以試拉小腿','legs.html#s-calf')],'痛喺腳踭骨嗰種，唔好將腳踭放低過梯級，亦唔好拉小腿。',['leiach','nlach'],''),
('pat','髕腱','Patellar ligament','股四頭肌','膝頭骨下緣','跳、急停、深蹲',N,'醫院單張寫明唔好拉，因為會令佢更痛。練力都未算有定論：一份 2025 年回顧話證據好弱。',[('靠牆坐','#x-wall')],'唔好深蹲過 90 度。',['ruhpat','cochpat'],''),
('qt','股四頭肌腱','Quadriceps tendon','股四頭肌','膝頭骨上緣','深蹲、落斜、跳',W,'搵唔到專講佢嘅醫院單張。以下係跟髕腱同一般肌腱嘅做法。',[('靠牆坐','#x-wall')],'覺得愈拉愈痛就唔好拉大髀前面。',['leiten'],'呢條係推斷，把握比其他低。'),
('hamp','膕繩肌上端肌腱','Proximal hamstring tendon','半腱肌、半膜肌、股二頭肌長頭','坐骨，即係坐落硬櫈嗰點','跑斜路、坐得耐、過度拉筋',N,'醫院單張叫人暫時減少過度拉筋，再慢慢練力。',[('橋式','#x-bridge'),('企住屈膝，腳踭向屁股：8 下 × 3 組',None)],'唔好勉強向前彎拉大髀後面。坐耐咗就起身。',['ncmham'],''),
('glut','臀中肌同臀小肌腱','Gluteal tendons','臀中肌、臀小肌','大髀外側最凸嗰點，瞓側會痛','蹺腳、側身企、突然行多咗',N,'醫院單張寫明唔好拉屁股，因為會將肌腱壓向骨。一個 204 人嘅試驗發現，教育加運動 8 星期後有 77% 人覺得好返，乜都唔做只有 29%。',[('橋式','#x-bridge'),('瞓低，用帶綁住膝頭上面，輕輕向外頂：5 秒 × 5 至 10 次',None),('瞓側時膝頭之間夾枕頭',None)],'唔好蹺腳，唔好做屁股伸展或者髂脛束伸展。',['cuhglu','esglu','bmj'],''),
('tp','脛後肌腱','Tibialis posterior tendon','脛骨後肌','內腳眼後面同下面','行得耐，足弓塌低',W,'醫院單張用橡筋帶同踮腳慢慢加力，隔日做，做 12 星期。',[('腳掌向內頂橡筋帶：15 下 × 3 組',None),('踮腳：15 下 × 3 組','#x-heel')],'足弓突然塌低，或者單腳踮唔起，要見醫生。',['chtp'],''),
('fib','腓骨長短肌腱','Fibularis tendons','腓骨長肌、腓骨短肌','外腳眼後面同下面','拗柴之後、斜路跑步',M,'醫院單張有練力，亦有輕輕拉小腿。',[('坐低交叉雙腳，兩隻腳外側互相頂住：30 秒 × 5 次，每日 3 次',None),('拉小腿：15 至 30 秒 × 3 次','legs.html#s-calf')],'唔好喺梯級上面做，腳踭跌低會壓住條肌腱。',['kentfib','elhtfib'],'')]
UP=[
('cuff','肩袖肌腱','Rotator cuff tendons','岡上肌、岡下肌、小圓肌、肩胛下肌','膊頭外側，舉手過頭會痛','搬高嘢、游水、瞓住嗰邊',('mix','郁動同練力都得'),'一份包括 204 項研究嘅回顧話，膊頭可能由柔軟度運動得到多啲幫助，但證據質素低。',[('對住牆，雙手慢慢向上滑：8 下 × 3 組，每星期 6 日',None),('手踭貼身，手背向外頂牆：5 秒 × 6 至 10 次',None)],'唔好硬拉到痛。舉唔起隻手，尤其跌親之後，要盡快見醫生。',['elhtrc','hta'],''),
('bic','肱二頭肌長頭腱','Long head of biceps tendon','肱二頭肌','膊頭前面','提重物、舉手過頭',W,'醫療單張用輕重量慢慢練。',[('掌心向上屈手踭，0.5 至 2 公斤，慢慢放低：6 至 10 下 × 2 組',None),('手踭貼身，手背向外頂牆：5 秒 × 6 至 10 次',None)],'突然「啪」一聲，手臂鼓起一嚿，要盡快見醫生。',['bexbic'],''),
('te','伸腕肌總腱（網球肘）','Common extensor origin','橈側腕短伸肌、指伸肌','手踭外側凸骨','用滑鼠、扭毛巾、手背向上提嘢',M,'醫院單張兩樣都有：輕輕拉，加慢慢練力。多數要 8 至 12 星期。',[('手腕頂住','#x-wrist'),('拉前臂面：10 秒 × 3 次','forearm.html#s-ext')],'手背向上、手踭伸直提重物會最痛，改用掌心向上。',['leite','goldte'],''),
('ge','屈腕肌總腱（高爾夫球肘）','Common flexor origin','旋前圓肌、橈側腕屈肌、尺側腕屈肌','手踭內側凸骨','用力握、扭、掟嘢',M,'醫院單張話慢慢練力係最好嘅方法，亦有輕輕拉。',[('掌心向上攞住水樽，另一隻手幫手抬高，再慢慢放低',None),('拉前臂底：10 秒 × 3 次','forearm.html#s-flex')],'無名指同尾指麻痺，唔好再拉，要見醫生。',['leige'],'')]
HAND=[
('dq','拇長展肌同拇短伸肌腱（媽媽手）','First extensor compartment','拇長展肌、拇短伸肌','手腕拇指側','抱 BB、㩒電話、扭嘢',R,'醫院單張做法唔同：有啲早期就輕輕拉，有啲先頂住唔郁。痛緊就先揀唔郁嗰種。',[('拇指向上頂住另一隻手，停 30 秒，每日 3 次',None),('拇指向外頂住另一隻手，停 30 秒，每日 3 次',None),('有需要戴護托，問物理治療師',None)],'痛緊唔好將拇指收埋再屈向尾指側。做完要隔至少一日。',['berkdq','plydq'],''),
('ecu','尺側腕伸肌腱','Extensor carpi ulnaris tendon','尺側腕伸肌','手腕尾指側面背','網球、高爾夫、扭手腕',R,'搵到嘅係一份研究回顧，唔係醫院單張：先固定，再慢慢加力。',[('先問醫生或者手部治療師使唔使護托',None),('冇咁痛先輕輕將手腕向上同向尾指側加力',None)],'唔好將手腕向下屈，再屈向拇指側，會扯長佢。手腕轉動會彈響，要見醫生。',['ecurev'],''),
('trig','屈指肌腱（彈弓指）','Finger flexor tendons','指淺屈肌、指深屈肌、拇長屈肌','手掌近手指根，手指會卡住','長時間用力握',R,'重點係畀條肌腱順住滑，唔係大力拉。',[('手指伸直，做鈎手，再握拳：10 次，每日 4 至 5 次','forearm.html#s-hook'),('夜晚戴手指護托，問手部治療師',None)],'唔好大力扳直隻卡住嘅手指。',['nthtrig'],'')]
G=[('下肢',LOW),('膊頭同手踭',UP),('手腕同手指',HAND)]
X=[('heel','踮腳停住','b_heelup_s','雙手扶牆，慢慢踮高腳踭',['雙腳企穩，雙手扶住牆。','慢慢踮高腳踭，停住。','慢慢放低，腳踭落返地下就停。'],'30 至 45 秒 × 4 至 5 次，每日 1 至 2 次','做完第二日痛咗，就減少次數。',['leiach'],'跟腱、脛後肌腱'),
('wall','靠牆坐','b_wallsit_s','背脊貼牆，慢慢滑低，膝頭唔好屈過 90 度',['背脊貼牆，雙腳行前一步。','慢慢滑低，去到忍受到嘅高度。','停住，再慢慢企返起身。'],'15 至 45 秒 × 3 至 5 次，每日 3 次','膝頭痛過 3/10，就企高啲。',['kingpat'],'髕腱、股四頭肌腱'),
('bridge','橋式','b_bridge_s','瞓低屈膝，抬高屁股',['瞓低，膝頭屈起，腳掌踩地。','夾緊屁股，慢慢抬高到大髀同身成一直線。','停一停，慢慢放低。'],'8 下 × 3 組，組同組之間休息 1 至 2 分鐘','抽筋就將腳踭移近或者移遠少少。',['ncmham','esglu'],'膕繩肌上端、臀中肌同臀小肌腱'),
('wrist','手腕頂住','b_wrhold_s','左手向下按右手手背，右手手腕唔畀佢郁',['右手手踭貼身屈起，掌心向下。','左手放喺右手手背，輕輕向下按。','右手手腕頂住，唔好郁。用大約一半力。'],'30 至 60 秒 × 3 次，每日 1 次','手踭痛得好犀利，就減輕力度。',['chte'],'網球肘')]
SR={'leiach':('Leicestershire NHS：跟腱','https://www.leicspart.nhs.uk/wp-content/uploads/2026/08/LPT-CHSMSK22-Achilles-Tendinopathy.pdf'),
'nlach':('PubMed：荷蘭跟腱指引（2021）','https://doi.org/10.1136/bjsports-2020-103867'),
'ruhpat':('Royal United Hospitals Bath：髕腱','https://www.ruh.nhs.uk/patients/services/physiotherapy/documents/Patellar_Tendinopathy.pdf'),
'cochpat':('PubMed：Cochrane 髕腱運動回顧（2025）','https://doi.org/10.1002/14651858.CD013078.pub2'),
'leiten':('Leicestershire NHS：肌腱痛','https://www.leicspart.nhs.uk/wp-content/uploads/2022/07/509-Tendinopathy.pdf'),
'ncmham':('North Cheshire and Mersey NHS：膕繩肌上端','https://northcheshireandmersey.nhs.uk/media/w2qnrtko/proximal-hamstring-tendinopathy.pdf'),
'cuhglu':('Cambridge University Hospitals：臀肌腱','https://www.cuh.nhs.uk/patient-information/gluteal-tendinopathy'),
'esglu':('East Sussex MSK：臀肌腱','https://eastsussexmsk.nhs.uk/wp-content/uploads/2026/06/Patient-Information-Gluteal-Tendinopathy.pdf'),
'bmj':('PubMed：臀肌腱隨機試驗（BMJ 2018）','https://doi.org/10.1136/bmj.k1662'),
'chtp':('Calderdale and Huddersfield NHS：脛後肌腱','https://plr.cht.nhs.uk/download/1121/Posterior%20Tibial%20Tendon%20Dysfunction%20%28PTTD%29%20A4'),
'kentfib':('Kent Community Health NHS：腓骨肌腱','https://www.kentcht.nhs.uk/leaflet/peroneal-tendinopathy'),
'elhtfib':('East Lancashire NHS：腓骨肌腱','https://elht.nhs.uk/services/integrated-msk-pain-and-rheumatology-service/peroneal-tendinopathy'),
'elhtrc':('East Lancashire NHS：肩袖','https://elht.nhs.uk/application/files/1917/3763/8686/RCRP_PDF.pdf'),
'hta':('PubMed：肌腱運動治療回顧（2023）','https://doi.org/10.3310/TFWS2748'),
'bexbic':('Bexley MSK：肱二頭肌腱','https://msk-bexley.nhs.uk/conditions/shoulder-pain/biceps-tendinopathy'),
'leite':('Leicestershire NHS：網球肘','https://www.leicspart.nhs.uk/wp-content/uploads/2026/06/LPT-CHSMSK17-Tennis-Elbow.pdf'),
'goldte':('NHS Golden Jubilee：網球肘','https://hospital.nhsgoldenjubilee.co.uk/application/files/3117/8774/7902/Tennis_elbow_Lateral_Epicondylitis_v6.pdf'),
'chte':('Calderdale and Huddersfield NHS：網球肘','https://plr.cht.nhs.uk/download/1137/Tennis%20Elbow%20and%20Lateral%20Elbow%20Pain'),
'leige':('Leicestershire NHS：高爾夫球肘','https://www.leicspart.nhs.uk/wp-content/uploads/2026/06/LPT-CHSMSK15-Golfers-Elbow.pdf'),
'berkdq':('Berkshire Healthcare NHS：媽媽手','https://www.berkshirehealthcare.nhs.uk/advice/de-quervain-s-tendinopathy'),
'plydq':('Plymouth Hospitals NHS：媽媽手','https://www.plymouthhospitals.nhs.uk/display-pil/pil-dequervains-tenosynovitis-6904'),
'ecurev':('PubMed：尺側腕伸肌腱回顧','https://doi.org/10.1177/15589447221127331'),
'nthtrig':('North Tees and Hartlepool NHS：彈弓指','https://www.nth.nhs.uk/resources/hand-therapy-trigger-finger'),
'kingpat':('Kingston and Richmond NHS：髕腱','https://www.kingstonandrichmond.nhs.uk/patients-and-families/patient-leaflets/patellar-tendinopathy')}
