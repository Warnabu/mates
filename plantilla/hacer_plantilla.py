import fitz, sys
src, dst = sys.argv[1], sys.argv[2]
d = fitz.open(src); orig = fitz.open(src)
COLS = [(15.59,199.46),(205.70,389.57),(395.81,579.68)]
GRIS = (0.80,0.80,0.80)      # color de las líneas
GROSOR = 0.09                # muy finas
def col_of(x):
    for i,(a,b) in enumerate(COLS):
        if a-3 <= x <= b+3: return i
    return None
for page in d:
    info = page.get_text("dict")
    raw = page.get_text("rawdict")
    keep, kill = [], []
    baselines = [[] for _ in COLS]
    chunks = []
    for b in info['blocks']:
        for l in b.get('lines', []):
            spans = [s for s in l['spans'] if s['text'].strip() != '']
            if not spans: continue
            allwhite = all(s['color'] == 16777215 for s in spans)
            for s in spans:
                titulo = ('LMSans' in s['font']) or (s['color'] not in (0,))
                (keep if titulo else kill).append(fitz.Rect(s['bbox']))
            if allwhite: continue
            norm = [s for s in spans if abs(s['size']-7.0) < 0.3 and 'Extension' not in s['font']]
            if not norm: continue
            c = col_of(norm[0]['bbox'][0])
            if c is None: continue
            baselines[c].append(norm[0]['origin'][1])
            # cadenas de matemáticas (para recuadros de fórmulas)
            ms = sorted(spans, key=lambda s: s['bbox'][0])
            cur = None
            for s in ms:
                esmath = any(k in s['font'] for k in ('Math','MSBM','Extension'))
                x0,y0,x1,y1 = s['bbox']
                if esmath:
                    if cur and x0 - cur[2] < 2.2: cur[2] = max(cur[2], x1); cur[1] = min(cur[1], y0); cur[3] = max(cur[3], y1)
                    else:
                        if cur: chunks.append(cur)
                        cur = [x0,y0,x1,y1]
                else:
                    if cur and len(s['text'].strip()) <= 3 and x0 - cur[2] < 2.2 and 'Sans' not in s['font'] and s['color']==0:
                        cur[2] = max(cur[2], x1)
                    else:
                        if cur: chunks.append(cur); cur = None
            if cur: chunks.append(cur)
    # 1) quitar el texto del cuerpo, dejar títulos
    sh = page.new_shape()
    for b in raw['blocks']:
        for l in b.get('lines',[]):
            for sp in l['spans']:
                if ('LMSans' in sp['font']) or sp['color']!=0: continue
                for ch in sp['chars']:
                    x0,y0,x1,y1 = ch['bbox']; ox,oy = ch['origin']
                    sh.draw_rect(fitz.Rect(x0-0.6, oy-sp['size']*1.15, x1+0.6, oy+sp['size']*0.6))
    sh.finish(color=None, fill=(1,1,1)); sh.commit()
    lines = {}
    for t in keep:
        lines.setdefault(round(t.y1/2), []).append(t)
    keep2 = []
    for k, ts in lines.items():
        ts.sort(key=lambda r: r.x0); cur = fitz.Rect(ts[0])
        for t in ts[1:]:
            if t.x0 - cur.x1 < 6: cur |= t
            else: keep2.append(cur); cur = fitz.Rect(t)
        keep2.append(cur)
    sh2 = page.new_shape()
    for t in keep2: sh2.draw_rect(fitz.Rect(t.x0-0.6, t.y0+0.5, t.x1+0.6, t.y1-0.3))
    sh2.finish(color=None, fill=(1,1,1)); sh2.commit()
    for dr in page.get_drawings():
        if dr.get('fill') and dr['rect'].width>150 and dr['rect'].height<22:
            r = dr['rect']; page.draw_rect(r, color=None, fill=(1,1,1))
            page.draw_rect(r, color=GRIS, width=GROSOR*1.5)
    # 2) tapar rayitas de fracciones y las líneas verticales negras
    for dr in page.get_drawings():
        if dr['type'] == 's':
            r = dr['rect']
            page.draw_rect(fitz.Rect(r.x0-0.6, r.y0-0.6, r.x1+0.6, r.y1+0.6), color=None, fill=(1,1,1))
    # 3) líneas de escritura, finas, una por renglón
    for ci,(a,b) in enumerate(COLS):
        ys = sorted(baselines[ci]); merged = []
        for y in ys:
            if not merged or y - merged[-1] > 1.2: merged.append(y)
        for y in merged:
            page.draw_line((a, y+0.6), (b, y+0.6), color=GRIS, width=GROSOR)
    for t in keep2:
        if t.height<9: page.draw_rect(fitz.Rect(t.x0-0.8,t.y0-0.2,t.x1+0.8,t.y1+0.4), color=(0.62,0.62,0.62), width=0.12)
    # 4) recuadros de fórmulas largas
    for x0,y0,x1,y1 in chunks:
        if x1 - x0 >= 38:
            page.draw_rect(fitz.Rect(x0-1.2, y0-1.0, x1+1.2, y1+1.0), color=GRIS, width=GROSOR, radius=0.12)
    # 5) separadores de columna muy finos
    for xs in (202.58, 392.69):
        page.draw_line((xs, 15.6), (xs, 827.6), color=GRIS, width=GROSOR)
d.save(dst, garbage=3, deflate=True)
print("ok", len(d))
