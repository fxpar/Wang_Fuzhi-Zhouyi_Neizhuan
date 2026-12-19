import sys,fitz,re
sys.stdout.reconfigure(encoding='utf8')
src,out=sys.argv[1],sys.argv[2]
d=fitz.open(src)
LAT=re.compile(r'^[\sa-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü\'’]+$')
TY={0:'今',0xff0000:'異',0xb050:'添'}
allrows=[]
for pn in range(7,d.page_count):
    p=d[pn]; H=p.rect.height
    greys=[x['rect'] for x in p.get_drawings() if x.get('fill') and abs(x['fill'][0]-0.85)<0.05 and x['rect'].height>20]
    main=[];boxes=[];whites=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                t=s['text'];r=fitz.Rect(s['bbox'])
                if r.y0<60 or r.y1>H-45: continue
                if t=='■': boxes.append([r,TY.get(s['color'],'?'),'']); continue
                if s['color']==0xffffff: whites.append((r,t)); continue
                if s['size']<12 or LAT.match(t): continue
                # découper en caractères
                n=len(t); w=r.width/max(n,1)
                for i,ch in enumerate(t):
                    main.append([fitz.Rect(r.x0+i*w,r.y0,r.x0+(i+1)*w,r.y1),ch,''])
    for bx in boxes:
        for r,t in whites:
            if bx[0].intersects(r): bx[2]+=t
        # caractère principal juste à gauche, même ligne
        cand=[m for m in main if abs(m[0].y0-bx[0].y0)<15 and m[0].x1<=bx[0].x0+3]
        if cand:
            m=max(cand,key=lambda m:m[0].x1); m[2]+='〖'+bx[1]+':'+bx[2]+'〗'
    for m in main:
        if m[1].strip() and any(g.intersects(m[0]) and g.contains(fitz.Point((m[0].x0+m[0].x1)/2,(m[0].y0+m[0].y1)/2)) for g in greys):
            m[1]='〖去:'+m[1]+'〗'
    # lignes
    main.sort(key=lambda m:(round(m[0].y0/10),m[0].x0))
    rows={}
    for m in main: rows.setdefault(round(m[0].y0/10),[]).append(m[1]+m[2])
    for k in sorted(rows): allrows.append(''.join(rows[k]).replace(' ',''))
res=[];cur=''
for t in allrows:
    if not t: continue
    if re.match(r'^[○◎●]|^.{1,6}卦第|^周易|^第.{1,3}章',t) and cur: res.append(cur); cur=t
    else: cur+=t
res.append(cur)
open(out,'w',encoding='utf8',newline='').write('\n'.join(res)+'\n'); print(len(res))
