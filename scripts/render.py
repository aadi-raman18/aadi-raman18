from pathlib import Path
from html import escape
import json, math, random

out = Path('assets')
ice, muted, violet, cyan = '#f0efff','#aeaed0','#a88bff','#75ecf5'
def t(x,y,s,size=18,c=ice,mono=False,bold=False,anchor='start',space=0):
    family='ui-monospace, SFMono-Regular, Consolas, monospace' if mono else 'system-ui, -apple-system, sans-serif'
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="{family}" font-size="{size}" font-weight="{700 if bold else 500}" text-anchor="{anchor}" letter-spacing="{space}">{escape(str(s))}</text>'
def r(x,y,w,h,fill='#101023',stroke='none',rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'
def p(d,stroke='#444269',width=1,fill='none',attrs=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" {attrs}/>'
def dot(x,y,radius=3,fill=cyan,attrs=''):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" {attrs}/>'
def svg(name,w,h,title,body,desc='',extra=''):
    defs='''<linearGradient id="border"><stop stop-color="#635087"/><stop offset=".56" stop-color="#29253f"/><stop offset="1" stop-color="#31556c"/></linearGradient>
<radialGradient id="ambience" cx="80%" cy="20%" r="78%"><stop stop-color="#211440"/><stop offset="1" stop-color="#090913"/></radialGradient>
<linearGradient id="signal"><stop stop-color="#a88bff"/><stop offset="1" stop-color="#75ecf5"/></linearGradient>
<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#c1b2ff" opacity=".075"/></pattern>'''
    markup=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc or title)}</desc><defs>{defs}</defs>{extra}{r(.5,.5,w-1,h-1,"url(#ambience)","url(#border)",20)}{r(1,1,w-2,h-2,"url(#grid)",rx=19)}{body}</svg>'
    (out/f'{name}.svg').write_text(markup+'\n')

# Hero. The static orbital field stays visible when animations are disabled.
rng=random.Random(18)
stars=''.join(dot(rng.randrange(490,862),rng.randrange(44,302),rng.choice([1,1,1.5,2]),rng.choice([violet,cyan]),'opacity=".46" class="particle"' if i % 7 == 0 else 'opacity=".46"') for i in range(64))
orbit=''.join(f'<ellipse cx="684" cy="172" rx="{rx}" ry="{ry}" transform="rotate({rot} 684 172)" fill="none" stroke="{color}" opacity="{opacity}"/>' for rx,ry,rot,color,opacity in [(190,72,-29,violet,.7),(164,58,31,cyan,.45),(126,117,-12,violet,.32),(92,92,0,cyan,.22),(110,46,-29,violet,.6)])
network=p('M530 239L592 164L655 224L684 172L737 103L785 177L842 113M589 98L592 164L684 172L785 177L764 245L655 224','#7058a6')
network+=''.join(dot(x,y,4 if i%2 else 3,cyan if i%2 else violet,f'class="pulse" style="animation-delay:{i*.24}s"') for i,(x,y) in enumerate([(530,239),(592,164),(655,224),(684,172),(737,103),(785,177),(842,113),(589,98),(764,245)]))
core=p('M684 133L718 152V192L684 211L650 192V152Z M650 152L684 172L718 152M684 172V211','url(#signal)',1.7,'#17162c')+dot(684,172,5)
hero=stars+'<g class="orbital">'+orbit+'</g>'+network+core+p('M38 61H133M38 286H858','#534472')+dot(39,41,4)+t(52,46,'ENGINEERING PORTFOLIO',14,cyan,True,space=2)+t(37,150,'Aditya',74,ice,bold=True)+t(37,227,'Raman',74,ice,bold=True)+t(39,265,'FULL-STACK APPLICATIONS',17,violet,True,space=2)+t(39,314,'GITHUB  /  @AADI-RAMAN18',13,muted,True,space=1)
svg('hero',896,336,'Aditya Raman · Full-stack applications',hero,'Network nodes surround a geometric core.', '<style>.pulse{animation:pulse 2.8s ease-in-out 3 backwards;transform-box:fill-box;transform-origin:center}@keyframes pulse{50%{opacity:.35;transform:scale(.65)}}.particle{animation:twinkle 2.8s ease-in-out 3}.orbital{animation:orbit 4s ease-in-out 2;transform-origin:684px 172px}@keyframes twinkle{50%{opacity:.12}}@keyframes orbit{50%{transform:rotate(6deg)}}@media(prefers-reduced-motion:reduce){.pulse,.particle,.orbital{animation:none}}</style>')

terminal=r(24,22,848,150,'#0b0b18','#3c3358')+p('M24 57H872','#3c3358')+dot(43,40,3,violet)+dot(56,40,3,'#76618f')+dot(69,40,3,'#4f4765')+t(88,45,'IDENTITY / TERMINAL',13,muted,True,space=1)+t(45,87,'~ $ whoami',19,cyan,True)+t(45,120,'Aditya Raman  /  @aadi-raman18',25,ice,True,True)+t(45,150,'Cloud applications · realtime systems · applied AI',18,muted)
svg('terminal',896,194,'Developer identity',terminal,'Aditya Raman, @aadi-raman18. Cloud applications, realtime systems and applied AI.')

# Flagship illustration uses an illustrative dashboard and the actual service topology.
body=t(28,38,'CLOUD APPLICATIONS / FLAGSHIP',15,cyan,True,space=1.4)+t(28,89,'SubTrack Cloud',46,ice,bold=True)
body+=r(28,115,508,254,'#0c0c19','#554373')+p('M28 151H536','#49395f')+dot(46,134,4,violet)+t(60,139,'SUBSCRIPTION DASHBOARD',14,muted,True,space=1)
body+=r(46,166,298,183,'#151328','#38304f')+t(60,191,'Spend by category',18,ice,bold=True)
for i,(label,width,color) in enumerate([('Streaming',115,violet),('Productivity',80,cyan),('Cloud services',57,'#8e9eea')]):
    y=219+42*i
    body+=t(61,y,label,14,muted)+r(61,y+8,260,8,'#25213a',rx=4)+r(61,y+8,width*1.7,8,color,rx=4)
body+=r(357,166,160,183,'#151328','#38304f')+t(370,191,'Renewals',18,ice,bold=True)
for i,label in enumerate(['Today','This week','This month']):
    y=220+i*41
    body+=r(370,y-13,130,28,'#211c39',rx=5)+dot(382,y,3,cyan if i==0 else violet)+t(392,y+4,label,13,ice)
body+=p('M536 241H568V156H604M568 241H604M568 241V326H604','url(#signal)',2)+dot(568,241,4)
for i,(label,detail) in enumerate([('Supabase Auth','Session management'),('PostgreSQL + RLS','Storage and access rules'),('Edge Functions','Renewal reminders')]):
    y=122+i*85
    body+=r(604,y,264,69,'#151328','#5b4780')+t(623,y+28,label,21,ice,bold=True)+t(623,y+52,detail,15,muted)
body+=t(29,397,'NEXT.JS  /  SUPABASE  /  CHART.JS',15,violet,True,space=1)+t(867,397,'ILLUSTRATIVE UI',12,muted,True,anchor='end',space=1)
svg('subtrack',896,419,'SubTrack Cloud · dashboard and service architecture',body,'An illustrative subscription dashboard connects to Supabase Auth, PostgreSQL with row-level security, and Edge Functions for renewal reminders.')

# Blind Assist visualizes the semantic mask and feedback paths.
b=t(22,33,'ASSISTIVE COMPUTER VISION',13,cyan,True,space=1)+t(22,74,'Blind Assist',31,ice,bold=True)
b+=r(22,94,214,140,'#171633','#51447a')+p('M23 179L98 135L138 150L235 119V233H23Z','#51447a',1,'#323363')+p('M23 233L105 156L135 156L199 233Z','#7563c8',1,'#504496')+p('M109 233L118 167L124 167L138 233Z','#79ebee',1,'#3c7c89')+p('M45 128H62M45 128V146M215 128H198M215 128V146M45 217H62M45 217V199M215 217H198M215 217V199',cyan,1.4)+t(31,112,'CAMERA MASK',10,ice,True)
b+=p('M236 165H255M330 165H346V129H358M346 165V201H358','url(#signal)',1.5)+r(255,152,76,25,'#211c39','#67528a',5)+t(293,169,'SeaFormer',11,ice,True,anchor='middle')
for y,label in [(129,'Speech'),(201,'Haptics')]:
    b+=r(358,y-17,56,34,'#211c39','#67528a',5)+t(386,y+4,label,10,ice,True,anchor='middle')
b+=t(22,266,'SEGMENTATION  /  NAVIGATION FEEDBACK',11,muted,True,space=.5)
svg('blind-assist',438,284,'Blind Assist · from camera to feedback',b,'A camera segmentation mask leads to SeaFormer, with speech and haptic feedback shown as output.')

# ChainCred shows credential hashing, an on-chain record and QR verification.
b=t(22,33,'CREDENTIAL VERIFICATION',13,cyan,True,space=1)+t(22,74,'ChainCred',31,ice,bold=True)
b+=p('M121 162H170M265 162H311','#7367af',2)+dot(145,162,3)+dot(290,162,3)
b+=r(25,111,96,103,'#17142a','#69518c')+p('M46 138H101M46 154H91M46 169H85',violet,2)+dot(95,187,9,'#584289')+p('M166 146L216 120L265 146V174L216 200L166 174Z M166 146L216 172L265 146M216 172V200','url(#signal)',1.4,'#211a3b')
b+=r(312,111,100,103,'#16192d','#4a777e')
for x,y in [(329,129),(369,129),(329,169)]:
    b+=r(x,y,24,24,cyan,rx=2)+r(x+5,y+5,14,14,'#16192d',rx=1)+r(x+9,y+9,6,6,cyan,rx=0)
for x,y in [(360,157),(371,169),(383,169),(383,181),(367,184)]:
    b+=r(x,y,6,6,cyan,rx=0)
for x,label in [(73,'DEGREE HASH'),(216,'SEPOLIA'),(362,'QR CHECK')]:
    b+=t(x,239,label,12,muted,True,anchor='middle')
b+=t(22,266,'SOLIDITY  /  HARDHAT  /  NEXT.JS',11,muted,True,space=.5)
svg('chaincred',438,284,'ChainCred · degree credential verification',b,'An illustration of a degree hash, Sepolia contract storage, and QR-assisted verification.')

b=t(27,37,'REALTIME MESSAGING',14,cyan,True,space=1.4)+t(27,93,'Chat App',41,ice,bold=True)+t(28,131,'REACT  /  SOCKET.IO',15,violet,True,space=1)
b+=p('M406 93H534M642 93H769','#7367af',2)+r(314,62,95,61,'#211b3a','#58477a')+r(530,65,116,55,'#211b3a','#58477a')+r(765,62,101,61,'#18263b','#4a727d')+p('M329 81H382M329 94H370M783 81H839M795 94H851',cyan,2)+dot(450,93,4,violet)+dot(723,93,4)+t(588,99,'Socket.IO',15,ice,True,anchor='middle')+t(360,149,'CLIENT',12,muted,True,anchor='middle')+t(818,149,'CLIENT',12,muted,True,anchor='middle')
svg('chat',896,171,'Chat App · realtime message delivery',b,'Two React clients exchange messages through a Socket.IO connection.')

# The outer nodes refer to the implementation technology in the projects above.
b=t(27,36,'TECHNOLOGY ORBITS',15,cyan,True,space=2)
b+=''.join(f'<ellipse cx="448" cy="171" rx="{rx}" ry="{ry}" fill="none" stroke="{color}" opacity="{o}"/>' for rx,ry,color,o in [(108,75,violet,.62),(209,104,cyan,.34),(327,119,violet,.28)])
b+=p('M448 171L222 107M448 171L672 107M448 171L222 240M448 171L672 240','url(#signal)',1.4)+dot(448,67,4)+dot(448,275,4,violet)
for x,y,label,detail in [(29,79,'Web interfaces','React · Next.js · TypeScript'),(630,79,'Cloud data','Supabase · PostgreSQL'),(29,210,'Realtime apps','JavaScript · Socket.IO'),(630,210,'Smart contracts','Solidity · Hardhat')]:
    b+=r(x,y,237,59,'#151328','#564577')+t(x+13,y+24,label,19,ice,bold=True)+t(x+13,y+45,detail,14,muted)
b+=r(361,138,174,67,'#1d1737','#8770ba',28)+t(448,166,'APPLICATIONS',16,ice,True,True,anchor='middle')+t(448,188,'@aadi-raman18',13,cyan,True,anchor='middle')
svg('orbits',896,306,'Technology orbits',b,'React, Next.js and TypeScript for interfaces, Supabase and PostgreSQL for data, JavaScript and Socket.IO for realtime apps, Solidity and Hardhat for contracts.')

data=json.loads(Path('profile-data.json').read_text())['data']['user']
cal=data['contributionsCollection']['contributionCalendar']
repos=data['repositories']['nodes']
weeks=cal['weeks']
days=[(i,d['weekday'],d['contributionCount'],d['date']) for i,week in enumerate(weeks) for d in week['contributionDays']]
first,last=days[0][3],days[-1][3]
b=t(28,37,'ENGINEERING TELEMETRY',14,cyan,True,space=2)
for i,(value,label) in enumerate([(len(repos),'Public repositories'),(sum(not repo['isFork'] for repo in repos),'Non-fork repositories'),(cal['totalContributions'],'GitHub contributions')]):
    x=28+i*286
    b+=r(x,56,268,93,'#151328','#4a3e6c')+t(x+16,111,value,46,ice,bold=True)+t(x+16,134,label,17,muted)
b+=t(28,179,f'GITHUB SNAPSHOT  /  {last}',14,violet,True,space=1)
svg('telemetry',896,199,'Engineering telemetry',b,f'{len(repos)} public repositories, {sum(not repo["isFork"] for repo in repos)} non-fork repositories and {cal["totalContributions"]} GitHub contributions. Snapshot {last}.')

# A single finite traversal leaves an ordinary heatmap as the static view.
def heat(n):
    return '#24223a' if n==0 else '#795ad4' if n==1 else '#ac92ff' if n<=4 else cyan
b=t(28,36,'CONTRIBUTION SNAKE',15,cyan,True,space=2)
for week,row,n,date in days:
    b+=r(31+week*15.5,72+row*15.5,12,12,heat(n),rx=3)
    if 1 <= int(date[-2:]) <= 7 and row==0 and week < len(weeks)-3:
        month=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][int(date[5:7])-1]
        b+=t(30+week*15.5,62,month,11,muted,True)
route=[]
for week in range(len(weeks)):
    rows=sorted(row for w,row,_,_ in days if w==week)
    route.extend((37+week*15.5,78+row*15.5) for row in (rows if week%2==0 else rows[::-1]))
length=sum(math.dist(a,z) for a,z in zip(route,route[1:]))
path='M'+'L'.join(f'{x:g} {y:g}' for x,y in route)
travel=f'{length+43:.2f}'
b+=p(path,'url(#signal)',5,attrs=f'class="snake" stroke-dasharray="42 {travel}" stroke-dashoffset="42" opacity="0"')
b+=t(30,207,'LESS',11,muted,True)+''.join(r(76+i*16,196,12,12,heat(n),rx=3) for i,n in enumerate([0,1,2,12]))+t(148,207,'MORE',11,muted,True)+t(867,207,f'{first}  /  {last}',12,muted,True,anchor='end')
svg('snake',896,228,'Animated contribution snake',b,f'GitHub contribution heatmap from {first} through {last}. The snake travels across the grid once.',f'<style>.snake{{animation:traverse 8s linear 1}}@keyframes traverse{{0%{{opacity:1;stroke-dashoffset:42}}99%{{opacity:1}}100%{{opacity:0;stroke-dashoffset:-{travel}}}}}@media(prefers-reduced-motion:reduce){{.snake{{animation:none}}}}</style>')

# Orthographic projection. Draw farther cells first so bars occlude correctly.
b=t(28,38,'CONTRIBUTION TERRAIN',15,cyan,True,space=2)+t(28,63,'Pillar height represents the daily contribution count',16,muted)
for week,row,n,_ in sorted(days,key=lambda day: (day[1],day[0])):
    x=31+week*14+row*10
    y=184+row*14
    ht=5+n*7 if n else 0
    if ht:
        b+=p(f'M{x+12} {y-ht}L{x+21} {y-5-ht}V{y-5}L{x+12} {y}Z','none',fill='#6e54b5')
    fill=heat(n)
    b+=p(f'M{x} {y-ht}l9 -5h12l-9 5Z','none',fill=fill)
    if ht:
        b+=p(f'M{x} {y-ht}h12v{ht}h-12Z','none',fill='#49327d')
b+=p('M28 292H868','#4a416a')+t(28,317,first,13,muted,True)+t(868,317,last,13,muted,True,anchor='end')
svg('terrain',896,336,'3D contribution terrain',b,f'Isometric calendar from {first} through {last}. Pillar height represents daily contribution count. The tallest pillar is {max(d[2] for d in days)} contributions.')

b=t(29,44,'CONTACT',14,cyan,True,space=2)+t(28,101,'Aditya Raman',48,ice,bold=True)+t(29,138,'@aadi-raman18',21,violet,True)
for rx,ry,angle in [(106,31,-23),(106,31,23),(83,44,0)]:
    b+=f'<ellipse cx="742" cy="88" rx="{rx}" ry="{ry}" transform="rotate({angle} 742 88)" fill="none" stroke="url(#signal)" opacity=".6"/>'
b+=p('M733 78L751 98M733 98L751 78',cyan,2)+dot(653,123,4)+dot(830,51,5,violet)
svg('contact',896,170,'Contact Aditya Raman on GitHub',b,'GitHub profile @aadi-raman18.')
