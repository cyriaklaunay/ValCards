import json, re, sys, statistics as st, hashlib, colorsys
D=sys.argv[1]; OUT=sys.argv[2]
R=json.load(open(D+'/raw.json')); I=json.load(open(D+'/intl.json')); TM=json.load(open(D+'/teams.json'))
MON={m:i+1 for i,m in enumerate('January February March April May June July August September October November December'.split())}
COUNTRIES=set('Canada USA United States Brazil France Japan Korea Spain Turkey Russia Philippines Indonesia Thailand Singapore Malaysia Vietnam China Argentina Chile Mexico Germany United Kingdom Sweden Finland Poland Ukraine Australia India Saudi Arabia Portugal Italy Belgium Netherlands Denmark Norway Morocco Egypt'.split('|')) | {'Canada','USA','United States','Brazil','France','Japan','South Korea','Korea','Spain','Turkey','Türkiye','Russia','Philippines','Indonesia','Thailand','Singapore','Malaysia','Vietnam','China','Argentina','Chile','Mexico','Germany','United Kingdom','Sweden','Finland','Poland','Ukraine','Australia','India','Saudi Arabia','Portugal','Italy','Belgium','Netherlands','Denmark','Norway','Morocco','Europe','North America','Team World'}
def ym(s):
    m=re.match(r'(\w+) (\d{4})',s); return int(m.group(2))*12+MON[m.group(1)]-1 if m and m.group(1) in MON else None
def parse(items):
    out=[]
    for tid,txt in items:
        m=re.search(r'\b(January|February|March|April|May|June|July|August|September|October|November|December) \d{4}',txt)
        name=(txt[:m.start()] if m else txt).replace('joined in','').replace('left in','').strip()
        bad='stand-in' in txt.lower() or name in COUNTRIES or name.lower().startswith('team ') and name.split(' ',1)[1] in COUNTRIES
        name=re.sub(r'\s*(stand-in|Inactive.*)$','',name).strip()
        if bad or not m: continue
        dates=re.findall(r'(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4}',txt)
        if '–' in txt and len(dates)>=2: a,b=ym(dates[0]),ym(dates[1])
        elif 'joined' in txt: a,b=ym(dates[0]),2026*12+11
        elif 'left' in txt: a,b=ym(dates[0])-14,ym(dates[0])
        else: continue
        out.append((name,a,b,tid))
    return out
def team_for(pid,y):
    spans=parse(TM.get(str(pid),{}).get('t',[]))
    best=None;bo=0
    for name,a,b,tid in spans:
        o=max(0,min(b,y*12+11)-max(a,y*12)+1)
        if o>bo or (o==bo and o>0 and best and a>best[1]): best=(name,a,tid);bo=o
    return (best[0],best[2]) if best else None
KNOWN={'Sans club':('LIBRE','#5b6672'),'FNATIC':('FNC','#ff5a00'),'Sentinels':('SEN','#ce0037'),'LOUD':('LOUD','#2ad61f'),'LEVIATÁN':('LEV','#5fa8ff'),'MIBR':('MIBR','#c9c9c9'),
'Gambit Esports':('GMB','#c8202b'),'Guild Esports':('GLD','#e6c200'),'Version1':('V1','#f5a400'),'Evil Geniuses':('EG','#2f6fd6'),'NRG':('NRG','#b0b0b0'),
'NRG Esports':('NRG','#b0b0b0'),'Paper Rex':('PRX','#e8248b'),'OpTic Gaming':('OPT','#92c83e'),'Cloud9':('C9','#00aeef'),'Team Liquid':('TL','#1a4aa8'),
'Karmine Corp':('KC','#00a3ff'),'DRX':('DRX','#4d6bff'),'EDward Gaming':('EDG','#dedede'),'Team Heretics':('TH','#f0c419'),'TSM':('TSM','#d0d0d0'),
'100 Thieves':('100T','#e1252a'),'G2 Esports':('G2','#e8e8e8'),'Team Vitality':('VIT','#ffe600'),'Natus Vincere':('NAVI','#ffe14d'),'FUT Esports':('FUT','#ff3b3b'),
'BBL Esports':('BBL','#ff7a00'),'Gen.G':('GEN','#b8960c'),'T1':('T1','#e2012d'),'ZETA DIVISION':('ZETA','#f2f2f2'),'DetonatioN FocusMe':('DFM','#2e5bd8'),
'Global Esports':('GE','#ff6b00'),'Talon':('TLN','#ff8a00'),'Team Secret':('TS','#eeeeee'),'Rex Regum Qeon':('RRQ','#ffcc00'),'Bilibili Gaming':('BLG','#00a1d6'),
'FunPlus Phoenix':('FPX','#e60012'),'KRÜ Esports':('KRÜ','#ff2d8a'),'FURIA':('FUR','#d9d9d9'),'Gentle Mates':('M8','#7b4dff'),'Apeks':('APK','#ff4d00'),
'KOI':('KOI','#7a3cff'),'Movistar KOI':('KOI','#7a3cff'),'Trace Esports':('TE','#00c2a8'),'Titan Esports Club':('TEC','#ff9e1b'),'JDG Esports':('JDG','#d4002a'),
'Dragon Ranger Gaming':('DRG','#e43b3b'),'Wolves Esports':('WOL','#ffb000'),'2GAME eSports':('2G','#16c172'),'Leviatán':('LEV','#5fa8ff'),'Fnatic':('FNC','#ff5a00'),
'ENVY':('NV','#3a6df0'),'Team Envy':('NV','#3a6df0'),'XERXIA Esports':('XIA','#e6007e'),'Acend':('ACE','#ff3b30'),'Team SoloMid':('TSM','#d0d0d0'),'Nongshim RedForce':('NS','#e8262c'),
'Fennel':('FL','#ffd200'),'Crazy Raccoon':('CR','#ff2f2f'),'Northeption':('NTH','#9cff00'),'Akave Esports':('AKV','#8c52ff'),'Team Falcons':('FLC','#1fae5b'),'Giants Gaming':('GIA','#1f6feb'),'BOOM Esports':('BOOM','#ff3355'),'Fancy United Esports':('FUT','#ff3b3b'),'NAVI':('NAVI','#ffe14d'),'Bleed eSports':('BLD','#ff3d3d'),'Team Vikings':('VKS','#2ec4b6'),'KRÜ':('KRÜ','#ff2d8a')}
def tcol(name):
    h=int(hashlib.md5(name.encode()).hexdigest(),16)
    r,g,b=colorsys.hls_to_rgb((h%360)/360,.5,.65); return '#%02x%02x%02x'%(int(r*255),int(g*255),int(b*255))
def ttag(name):
    w=[x for x in re.split(r'[\s\-.]+',name) if x and x.lower() not in ('esports','gaming','team','club','e-sports','esport','gg')]
    if not w: w=[name]
    return (''.join(x[0] for x in w)[:4] if len(w)>1 else w[0][:4]).upper()
AG={}
for r,l in [('D','jett raze phoenix reyna yoru neon iso waylay'),('I','sova breach skye kayo fade gekko tejo'),('C','brimstone omen viper astra harbor clove'),('S','sage cypher killjoy chamber deadlock vyse')]:
    for a in l.split(): AG[a]=r
IGLY={'boaster':(2021,2026),'shahzam':(2021,2022),'saadhak':(2021,2025),'stax':(2021,2025),'johnqt':(2024,2025),'redgar':(2021,2023),
'benkai':(2021,2022),'ethan':(2023,2024),'chichoo':(2023,2025),'valyn':(2024,2025),'riens':(2024,2025),'laz':(2022,2023),'boostio':(2023,2024),
'vanity':(2021,2022),'kingg':(2023,2025),'klaus':(2022,2024),'mrfalin':(2024,2025),'munchkin':(2024,2025),'ange1':(2022,2023),'crws':(2021,2023),'l1nk':(2021,2021)}
def is_igl(n,y):
    r=IGLY.get(n.lower()); return bool(r and r[0]<=y<=r[1])
pool={r['id'] for r in R if r['y'] in (2023,2024,2025)}|{r['id'] for r in I if r['y'] in (2021,2022)}
rows=[r for r in R if r['id'] in pool and r['r'] is not None]
def z(vals):
    m=st.mean(vals); s=st.pstdev(vals) or 1; return [(v-m)/s for v in vals]
def pct(vals):
    o=sorted(vals); n=len(o)
    import bisect
    return [ (bisect.bisect_left(o,v)+bisect.bisect_right(o,v))/2/n for v in vals]
cards=[];teams={};players={}
def tidx(name):
    if name not in teams:
        tg,c=KNOWN.get(name,(ttag(name),tcol(name))); teams[name]=(len(teams),tg,c)
    return teams[name][0]
base={}
for y in range(2021,2027):
    L=[r for r in rows if r['y']==y]
    f=lambda k:[(r[k] or 0) for r in L]
    clu=[(r['clw']+1)/(r['clt']+5) for r in L]
    fkd=[(r['fkpr'] or 0)-(r['fdpr'] or 0) for r in L]
    Z={k:z(f(k)) for k in ('r','acs','kast','adr','kpr','apr','fkpr','hs')}
    Zc=z(clu);Zf=z(fkd);Zcw=z([r['clw'] for r in L])
    comp=[.45*Z['r'][i]+.15*Z['acs'][i]+.1*Z['kast'][i]+.1*Z['adr'][i]+.1*Zf[i]+.1*Zc[i] for i in range(len(L))]
    comp=[c*(L[i]['rnd']/(L[i]['rnd']+500)) for i,c in enumerate(comp)]
    P=pct(comp)
    aim=pct([Z['adr'][i]+Z['kpr'][i]+.5*Z['hs'][i] for i in range(len(L))])
    ent=pct([Z['fkpr'][i]+Zf[i] for i in range(len(L))])
    uti=pct([Z['apr'][i]+Z['kast'][i] for i in range(len(L))])
    cl=pct([Zc[i]+.3*Zcw[i] for i in range(len(L))])
    for i,r in enumerate(L):
        q=P[i]
        ovr=round(55+10*q/.25) if q<.25 else round(65+10*(q-.25)/.3) if q<.55 else round(75+10*(q-.55)/.3) if q<.85 else round(85+9*(q-.85)/.15)
        ovr=min(ovr,94)
        role={}
        for a,p in r['ag']: 
            if a in AG: role[AG[a]]=role.get(AG[a],0)+p
        ro=max(role,key=role.get) if role else 'D'
        t=team_for(r['id'],y)
        tn=t[0] if t else (r['t'] or 'Sans club')
        isigl=is_igl(r['n'],y)
        s=lambda p:round(45+50*p)
        igl=min(97,round(78+10*uti[i]+min(6,y-IGLY[r['n'].lower()][0]+1)+(ovr-70)*.08)) if isigl else round(30+22*uti[i])
        players[r['id']]=r['n']
        c=dict(p=r['id'],y=y,o=ovr,ro=ro,igl=int(isigl),t=tidx(tn),s=[s(aim[i]),s(ent[i]),s(uti[i]),s(cl[i]),igl],
               x=[r['r'],int(r['acs'] or 0),int(r['kast'] or 0),round(r['adr'] or 0),int(r['rnd']),r['clw'],r['clt'],int(r['fkpr'] or 0)],k='')
        base[(r['id'],y)]=c; cards.append(c)
# Event : meilleurs ratings en tournois internationaux de l'année
ev=0
for y in (2021,2022,2024,2025,2026):
    L=sorted([r for r in I if r['y']==y and r['rnd']>=100 and r['r'] is not None and (r['id'],y) in base],key=lambda r:-r['r'])[:8]
    for r in L:
        b=base[(r['id'],y)]; up=max(86,b['o']+4)-b['o']
        cards.append(dict(b,o=min(97,b['o']+up),s=[min(99,v+up) for v in b['s']],k='ev',x=b['x']+[r['r'],int(r['rnd'])])); ev+=1
# Icône : meilleure saison des joueurs absents de la VCT 2026, si note >= 85
act={r['id'] for r in rows if r['y']==2026}
best={}
for c in cards:
    if c['k']=='' and c['p'] not in act and (c['p'] not in best or c['o']>best[c['p']]['o']): best[c['p']]=c
ic=0
for p,c in best.items():
    if c['o']>=85: cards.append(dict(c,o=min(97,c['o']+3),s=[min(99,v+3) for v in c['s']],k='ic')); ic+=1
T=[None]*len(teams)
for n,(i,tg,c) in teams.items(): T[i]=[n,tg,c]
json.dump({'players':{str(k):v for k,v in players.items()},'teams':T,'cards':cards},open(OUT,'w'),ensure_ascii=False,separators=(',',':'))
from collections import Counter
def rar(c): return c['k'] or ('e' if c['o']>=85 else 'o' if c['o']>=75 else 'a' if c['o']>=65 else 'b')
print(len(cards),'events',ev,'icones',ic,Counter(rar(c) for c in cards),len(T))
