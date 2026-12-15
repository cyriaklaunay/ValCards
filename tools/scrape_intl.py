import re, json, time, subprocess, sys, html as H
OUT=sys.argv[1]
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
JAR=OUT+'/jar'
subprocess.run(['curl','-s','-o','/dev/null','-c',JAR,'-b',JAR,'-A',UA,'https://www.vlr.gg/'])  # cookie d'accès
def get(url):
    for a in range(4):
        r=subprocess.run(['curl','-s','-c',JAR,'-b',JAR,'-A',UA,url],capture_output=True)
        t=r.stdout.decode('utf-8','replace')
        if '<tbody' in t: return t
        time.sleep(2+a*2)
    return ''
def cell(row,col):
    m=re.search(r'data-col="%s"[^>]*>(.*?)</td>'%col,row,re.S)
    return re.sub(r'<[^>]+>','',m.group(1)).strip() if m else ''
def num(s):
    s=s.replace('%','').strip()
    try: return float(s)
    except: return None
rows=[]
for yr in range(2021,2027):
    page=1
    while True:
        u=f"https://www.vlr.gg/stats/?tier%5B0%5D=vct&region%5B0%5D=intl&span={yr}&min_rounds=60&sort=rating&dir=desc&page={page}"
        h=get(u)
        body=h[h.find('<tbody'):h.find('</tbody>')]
        trs=re.findall(r'<tr>(.*?)</tr>',body,re.S)
        for tr in trs:
            pid=re.search(r'href="/player/(\d+)/',tr)
            name=re.search(r'st-pl-name[^>]*>([^<]*)',tr)
            team=re.search(r'st-pl-country[^>]*>([^<]*)',tr)
            ags=re.findall(r'agents/(\w+)\.png"> <span class="st-agent-n">(\d+)%',re.sub(r'\s+',' ',tr))
            cl=re.search(r'st-cl-x">(\d+)</span>/<span class="st-cl-y">(\d+)',tr)
            rows.append(dict(y=yr,id=int(pid.group(1)),n=H.unescape(name.group(1).strip()),t=H.unescape(team.group(1).strip()) if team else "",
              ag=[[a,int(p)] for a,p in ags],maps=num(cell(tr,'maps')),rnd=num(cell(tr,'rnd')),r=num(cell(tr,'rating')),acs=num(cell(tr,'acs')),
              kd=num(cell(tr,'kd')),kast=num(cell(tr,'kast')),adr=num(cell(tr,'adr')),kpr=num(cell(tr,'kpr')),apr=num(cell(tr,'apr')),
              fkpr=num(cell(tr,'fkpr')),fdpr=num(cell(tr,'fdpr')),hs=num(cell(tr,'hsp')),clp=num(cell(tr,'clp')),
              clw=int(cl.group(1)) if cl else 0,clt=int(cl.group(2)) if cl else 0))
        print(yr,page,len(trs),flush=True)
        if f'page={page+1}' not in h or not trs: break
        page+=1; time.sleep(1.2)
    time.sleep(1.2)
json.dump(rows,open(OUT+'/intl.json','w'),ensure_ascii=False)
print('total',len(rows))
