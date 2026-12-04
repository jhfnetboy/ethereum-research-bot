import json,csv,collections
U=json.load(open('data/users.json'))
D=json.load(open('data/vposts.json'))
mc=collections.Counter()
for p in D['posts'].values():
    for m in p.get('entities',{}).get('mentions',[]): mc[m['username'].lower()]+=1
R=[l.split('|') for l in open('data/manual.txt').read().strip().split('\n')]
rows=[]
import os
FOCUS={'yoavw','AndyGuzmanEth','PrivacyEthereum','decentrek','aztecnetwork','ameensol','zooko','lightclients','danceratopz','EIPsInsight','eth_systems','CPerezz19'}
INC=set()
if os.path.exists('data/prev_top100.txt'): INC=set(open('data/prev_top100.txt').read().split())
for h,cat,rel,sig,why in R:
    u=U[h]; ds=u['days_since']; ppy=u['ppy']
    rec=10 if ds<=1 else 9 if ds<=3 else 8 if ds<=7 else 7 if ds<=14 else 5 if ds<=30 else 3 if ds<=90 else 1
    vol=10 if ppy>=1000 else 8 if ppy>=400 else 6 if ppy>=150 else 4 if ppy>=60 else 2
    act=round(0.7*rec+0.3*vol)
    rel=int(rel);sig=int(sig)
    n=mc.get(h.lower(),0)
    if n and h!='VitalikButerin': why+=f"；Vitalik 2026 年推文抽样中提及/回复/转推 {n} 次"
    why+=f"；最近发帖 {u['last'] or '未知'}"
    tot=round((0.45*rel+0.25*act+0.30*sig)*10,1)
    rk=tot
    if h in FOCUS: tot=round(tot+3,1); rk=tot; why+='；重点话题（账户/gas/隐私）加权 +3'
    if h in INC: rk+=4
    if ds>60 and h not in INC: rk-=100  # GATE: 60 天未发帖的非在任账号不入选
    rows.append([ '@'+u['username'],u['name'].replace('\n',' '),cat,rel,act,sig,tot,why,rk])
rows.sort(key=lambda r:(-r[8], r[0][1:] not in INC))  # 同分时在任优先
rows=[r[:8] for r in rows]
print(len(rows))
top=rows[:100]
with open('x_top100.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['rank','handle','名字','类别','相关度','活跃度','信号质量','总分','入选理由'])
    for i,r in enumerate(top,1): w.writerow([i]+r)
with open('data/x_candidates_cut.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['handle','名字','类别','相关度','活跃度','信号质量','总分','入选理由'])
    for r in rows[100:]: w.writerow(r)
for i,r in enumerate(rows,1): print(i,r[0],r[2],r[3],r[4],r[5],r[6])
