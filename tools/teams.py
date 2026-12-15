import re, json, time, subprocess, sys, os, html as H
OUT=sys.argv[1]
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
JAR=OUT+'/jar'
subprocess.run(['curl','-s','-o','/dev/null','-c',JAR,'-b',JAR,'-A',UA,'https://www.vlr.gg/'])  # cookie d'accès
R=json.load(open(OUT+'/raw.json'));I=json.load(open(OUT+'/intl.json'))
pool=sorted({r['id'] for r in R if r['y'] in (2023,2024,2025)}|{r['id'] for r in I if r['y'] in (2021,2022)})
dst=OUT+'/teams.json'
res=json.load(open(dst)) if os.path.exists(dst) else {}
for n,pid in enumerate(pool):
    if str(pid) in res and res[str(pid)]['t']: continue
    h=''
    for a in range(3):
        h=subprocess.run(['curl','-s','-c',JAR,'-b',JAR,'-A',UA,f'https://www.vlr.gg/player/{pid}/'],capture_output=True).stdout.decode('utf-8','replace')
        if '<title' in h: break
        time.sleep(3)
    cand=[x for x in (h.find('Current Team'),h.find('Past Team')) if x>=0]; i=min(cand) if cand else -1
    seg=h[i:i+20000] if i>=0 else ''
    items=[]
    for m in re.finditer(r'<a class="wf-module-item[^"]*" href="/team/(\d+)/[^"]*"[^>]*>(.*?)</a>',seg,re.S):
        txt=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(2))).strip()
        items.append([int(m.group(1)),H.unescape(txt)])
    real=re.search(r'player-real-name[^>]*>([^<]*)',h)
    res[str(pid)]={'t':items,'real':H.unescape(real.group(1).strip()) if real else ''}
    if n%20==0:
        json.dump(res,open(dst,'w'),ensure_ascii=False); print(n,len(pool),flush=True)
    time.sleep(1.2)
json.dump(res,open(dst,'w'),ensure_ascii=False); print('done',len(res))
