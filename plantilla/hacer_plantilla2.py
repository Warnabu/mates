import pymupdf as fitz, sys
src, dst = sys.argv[1], sys.argv[2]
d = fitz.open(src); out = fitz.open()
COLS = [(15.59,199.46),(205.70,389.57),(395.81,579.68)]
LIN = (0.80,0.80,0.80); LW = 0.09
BOX = (0.68,0.68,0.68); BW = 0.12
def col_of(x):
    for i,(a,b) in enumerate(COLS):
        if a-3 <= x <= b+3: return i
for page in d:
    np_ = out.new_page(width=page.rect.width, height=page.rect.height); sh = np_.new_shape()
    info = page.get_text("dict")
    base = [[] for _ in COLS]; titles = {}; chunks = []
    for b in info['blocks']:
        for l in b.get('lines', []):
            sp = [s for s in l['spans'] if s['text'].strip()]
            if not sp: continue
            if all(s['color']==16777215 for s in sp): continue
            norm = [s for s in sp if abs(s['size']-7.0)<0.3 and 'Extension' not in s['font']]
            if norm:
                c = col_of(norm[0]['bbox'][0])
                if c is not None: base[c].append(norm[0]['origin'][1])
            for s in sp:
                if 'LMSans' in s['font'] and s['color']!=0:
                    titles.setdefault(round(s['origin'][1]),[]).append(fitz.Rect(s['bbox']) + (0,0,0,0))
            cur=None
            for s in sorted(sp,key=lambda s:s['bbox'][0]):
                m = any(k in s['font'] for k in ('Math','MSBM','Extension'))
                x0,y0,x1,y1 = s['bbox']
                if m:
                    if cur and x0-cur[2]<2.2: cur[2]=max(cur[2],x1); cur[1]=min(cur[1],y0); cur[3]=max(cur[3],y1)
                    else:
                        if cur: chunks.append(cur)
                        cur=[x0,y0,x1,y1]
                else:
                    if cur and len(s['text'].strip())<=3 and x0-cur[2]<2.2 and s['color']==0 and 'Sans' not in s['font']: cur[2]=max(cur[2],x1)
                    else:
                        if cur: chunks.append(cur); cur=None
            if cur: chunks.append(cur)
    # cabeceras de tema (rectángulos rellenos)
    for dr in page.get_drawings():
        if dr.get('fill') and dr['rect'].width>150 and dr['rect'].height<22:
            sh.draw_rect(dr['rect']); sh.finish(color=BOX, width=BW*1.3)
    # renglones
    for ci,(a,b) in enumerate(COLS):
        merged=[]
        for y in sorted(base[ci]):
            if not merged or y-merged[-1]>1.2: merged.append(y)
        for y in merged:
            sh.draw_line((a,y+0.6),(b,y+0.6)); sh.finish(color=LIN, width=LW)
    # recuadros de título (runs de sans-bold de color, juntando contiguos)
    for k,ts in titles.items():
        ts.sort(key=lambda r:r.x0); cur=fitz.Rect(ts[0])
        for t in ts[1:]:
            if t.x0-cur.x1<5: cur|=t
            else:
                if cur.width>9: sh.draw_rect(fitz.Rect(cur.x0-0.6,cur.y0+0.4,cur.x1+0.6,cur.y1-0.3)); sh.finish(color=BOX,width=BW)
                cur=fitz.Rect(t)
        if cur.width>9: sh.draw_rect(fitz.Rect(cur.x0-0.6,cur.y0+0.4,cur.x1+0.6,cur.y1-0.3)); sh.finish(color=BOX,width=BW)
    # recuadros de fórmulas
    for x0,y0,x1,y1 in chunks:
        if x1-x0>=38:
            sh.draw_rect(fitz.Rect(x0-1.2,y0-0.8,x1+1.2,y1+0.8)); sh.finish(color=LIN,width=BW)
    for xs in (202.58,392.69):
        sh.draw_line((xs,15.6),(xs,827.6)); sh.finish(color=LIN,width=LW)
    sh.commit()
out.save(dst, garbage=3, deflate=True); print("ok", len(out))
