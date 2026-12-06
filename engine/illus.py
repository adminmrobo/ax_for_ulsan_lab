# 쉬어 가는 그림 — 강의 내용과 이어진 연구실 식구 장면 (SVG 배경 + 식구 스프라이트 + 말풍선)
# 각 사이트 src/illus.py 가 ILLUS[num] = [Sc(...), Sc(...)] 를 채운다.
# Sc(bg, board, cast, cap): bg = factory|office|class|stage|cafe|studio|news|night
#   board = (kind, title, data)  kind = bars|pareto|line|flow|list|gauge|table|news|chat|tokens|slides|cal|music|poster|vs|clock
#   cast = ['who.mood:대사', ...]  (2~3명)
from html import escape as _e

def Sc(bg, board, cast, cap):
    return dict(bg=bg, board=board, cast=cast, cap=cap)

NAMES = {'doc': '박사', 'asst': '하루', 'fly': '초파리', 'robo': '주판봇', 'sia': '시아', 'moa': '모아', 'x1': 'X1', 'x2': 'X2', 'x3': 'X3'}
INK, TEAL, CORAL, AMB, MUTE = '#21323f', '#0f7b7b', '#e0674f', '#e3a32b', '#8a98a5'

def _t(x, y, s, size=16, fill=INK, anchor='middle', weight='600'):
    return '<text x="%g" y="%g" font-size="%g" fill="%s" text-anchor="%s" font-weight="%s">%s</text>' % (x, y, size, fill, anchor, weight, _e(str(s)))

# ───────────── 배경
def _bg(kind):
    if kind == 'factory':
        g = ['<rect width="760" height="300" fill="#e6eef2"/>', '<rect y="214" width="760" height="86" fill="#c9d5dc"/>']
        g += ['<rect x="%d" y="18" width="120" height="44" rx="4" fill="#cfe6f0" stroke="#aac3cf"/>' % x for x in (20, 620)]
        g.append('<path d="M0 205 H760" stroke="#9fb2bd" stroke-width="6"/>')
        g.append('<rect x="0" y="236" width="760" height="20" rx="10" fill="#5d6f7b"/>' + ''.join('<circle cx="%d" cy="246" r="7" fill="#8597a3"/>' % x for x in range(20, 760, 46)))
        g.append('<g class="il-belt">' + ''.join('<rect x="%d" y="214" width="34" height="22" rx="3" fill="%s"/>' % (x, c) for x, c in ((60, '#f2c36b'), (250, '#9fd3c7'), (450, '#f2c36b'), (640, '#9fd3c7'), (840, '#f2c36b'))) + '</g>')
        g.append('<rect x="660" y="120" width="80" height="94" rx="6" fill="#7f95a3"/><rect x="672" y="134" width="56" height="30" rx="3" fill="#bfe3e3"/><circle class="il-lamp" cx="700" cy="186" r="8" fill="#3ccf8e"/>')
        g.append('<rect x="18" y="118" width="70" height="96" rx="6" fill="#8fa5b2"/><circle cx="53" cy="150" r="20" fill="#e6eef2" stroke="#5d6f7b" stroke-width="3"/><path class="il-needle" d="M53 150 L66 140" stroke="' + CORAL + '" stroke-width="3" stroke-linecap="round"/>')
        return ''.join(g)
    if kind == 'office':
        return ('<rect width="760" height="300" fill="#f4efe6"/><rect y="226" width="760" height="74" fill="#d9cdb8"/>'
                '<rect x="26" y="26" width="150" height="100" rx="4" fill="#cfe6f0" stroke="#b9a98f" stroke-width="4"/><path d="M40 126 v-30 h14 v-16 h10 v46 M84 126 v-44 h16 v44 M120 126 v-24 h12 v-22 h6 v46 M150 126 v-36 h12 v36" fill="#9fb2bd"/>'
                '<path d="M120 60 q6 -14 0 -26" stroke="#c9d5dc" stroke-width="4" fill="none" class="il-smoke"/>'
                '<rect x="610" y="150" width="120" height="76" rx="4" fill="#b08a5e"/><rect x="628" y="108" width="80" height="50" rx="4" fill="#3b4b57"/><rect x="634" y="114" width="68" height="36" fill="#9fd3c7"/>'
                '<rect x="40" y="190" width="30" height="36" rx="4" fill="#c86f4f"/><path d="M55 190 q-24 -40 -6 -60 M55 190 q18 -44 4 -66 M55 190 q2 -40 22 -50" stroke="#4f9a6a" stroke-width="7" fill="none" stroke-linecap="round"/>')
    if kind == 'class':
        return ('<rect width="760" height="300" fill="#eef4ea"/><rect y="232" width="760" height="68" fill="#cbb995"/>'
                '<rect x="30" y="40" width="120" height="60" rx="3" fill="#fff" stroke="#c9d5dc"/><path d="M42 58 h80 M42 72 h60 M42 86 h70" stroke="#9fb2bd" stroke-width="5"/>'
                '<rect x="620" y="36" width="104" height="104" rx="52" fill="#fff" stroke="#9fb2bd" stroke-width="5"/><path class="il-hand" d="M672 88 L672 56 M672 88 L696 96" stroke="' + INK + '" stroke-width="5" stroke-linecap="round"/>'
                '<rect x="600" y="196" width="140" height="12" fill="#8b6b45"/><rect x="608" y="208" width="8" height="26" fill="#8b6b45"/><rect x="724" y="208" width="8" height="26" fill="#8b6b45"/>')
    if kind == 'stage':
        return ('<rect width="760" height="300" fill="#2c2f4a"/><path d="M0 0 h110 q-30 120 0 300 h-110z M760 0 h-110 q30 120 0 300 h110z" fill="#8e2f3c"/>'
                '<path class="il-spot" d="M380 0 L250 300 H510 Z" fill="#fff6c9" opacity=".18"/><rect y="236" width="760" height="64" fill="#5a4636"/>'
                '<rect x="612" y="168" width="64" height="70" rx="4" fill="#3b4b57"/><rect x="604" y="160" width="80" height="12" rx="3" fill="#56697a"/>'
                + ''.join('<circle cx="%d" cy="296" r="22" fill="#151729"/>' % x for x in range(40, 760, 70)))
    if kind == 'cafe':
        return ('<rect width="760" height="300" fill="#f7e9d7"/><rect y="226" width="760" height="74" fill="#a7774f"/>'
                '<rect x="24" y="30" width="140" height="110" rx="6" fill="#3b3a36"/><path d="M40 56 h80 M40 76 h100 M40 96 h70 M40 116 h90" stroke="#f1e4c8" stroke-width="5"/>'
                '<rect x="620" y="170" width="110" height="56" rx="6" fill="#8a5a3a"/><path d="M650 170 v-16 h22 v16 M690 170 v-12 h18 v12" fill="#fff"/><path class="il-smoke" d="M661 150 q6 -10 0 -20" stroke="#c9b9a6" stroke-width="3" fill="none"/>')
    if kind == 'studio':
        return ('<rect width="760" height="300" fill="#ece6f6"/><rect y="230" width="760" height="70" fill="#b9add0"/>'
                '<g class="il-note"><text x="60" y="70" font-size="40" fill="#8b6fc4">♪</text><text x="660" y="60" font-size="44" fill="#e0674f">♫</text><text x="120" y="150" font-size="30" fill="#0f7b7b">♩</text></g>'
                '<rect x="640" y="120" width="70" height="110" rx="6" fill="#4a4060"/><circle cx="675" cy="160" r="20" fill="#2c2440"/><circle cx="675" cy="206" r="12" fill="#2c2440"/>')
    if kind == 'news':
        return ('<rect width="760" height="300" fill="#e9edf3"/><rect y="230" width="760" height="70" fill="#c5ccd8"/>'
                '<circle cx="680" cy="80" r="46" fill="#9fd3c7" stroke="#5d6f7b" stroke-width="3"/><path d="M634 80 h92 M680 34 v92 M646 56 q34 14 68 0 M646 104 q34 -14 68 0" stroke="#5d6f7b" stroke-width="2" fill="none"/>'
                '<rect x="30" y="170" width="90" height="60" fill="#fff" stroke="#9fb2bd"/><rect x="40" y="160" width="90" height="60" fill="#fff" stroke="#9fb2bd"/><path d="M50 176 h60 M50 190 h70 M50 204 h50" stroke="#9fb2bd" stroke-width="4"/>')
    # night (야근 · 정리)
    return ('<rect width="760" height="300" fill="#24344a"/><rect y="230" width="760" height="70" fill="#3a4a5e"/>'
            '<circle cx="680" cy="60" r="28" fill="#f7e7a1"/><circle cx="692" cy="52" r="26" fill="#24344a"/>'
            + ''.join('<circle class="il-star" cx="%d" cy="%d" r="2.4" fill="#fff"/>' % p for p in ((60, 40), (140, 80), (220, 30), (560, 90), (600, 30), (720, 120), (90, 130))))

# ───────────── 칠판(보드)
def _board(b):
    kind, title, data = b
    X, Y, W, H = 220, 22, 320, 168
    g = ['<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#ffffff" stroke="#2a5d63" stroke-width="5"/>' % (X, Y, W, H), _t(X + W / 2, Y + 28, title, 19, TEAL, weight='800')]
    x0, y0, w, h = X + 22, Y + 44, W - 44, H - 58
    if kind in ('bars', 'pareto'):
        vals = [v[1] if isinstance(v, (list, tuple)) else v for v in data]
        labs = [v[0] if isinstance(v, (list, tuple)) else '' for v in data]
        if kind == 'pareto':
            pr = sorted(zip(vals, labs), reverse=True); vals = [p[0] for p in pr]; labs = [p[1] for p in pr]
        mx = max(vals) or 1; n = len(vals); bw = w / n
        for i, v in enumerate(vals):
            bh = (h - 18) * v / mx
            g.append('<rect class="il-bar" x="%g" y="%g" width="%g" height="%g" rx="3" fill="%s" style="animation-delay:%gs"/>' % (x0 + i * bw + bw * .15, y0 + h - 18 - bh, bw * .7, bh, CORAL if v == mx else TEAL, i * .12))
            if labs[i]: g.append(_t(x0 + i * bw + bw / 2, y0 + h - 2, labs[i], 12, INK, weight='600'))
        if kind == 'pareto':
            tot = sum(vals); c = 0; pts = []
            for i, v in enumerate(vals):
                c += v; pts.append('%g,%g' % (x0 + i * bw + bw / 2, y0 + (h - 18) * (1 - c / tot)))
            g.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="3"/>' % (' '.join(pts), AMB))
    elif kind == 'line':
        vals, hi = data
        mx, mn = max(vals), min(vals); n = len(vals)
        pts = [(x0 + i * w / (n - 1), y0 + 6 + (h - 12) * (1 - (v - mn) / ((mx - mn) or 1))) for i, v in enumerate(vals)]
        g.append('<polyline class="il-draw" points="%s" fill="none" stroke="%s" stroke-width="3.5" stroke-linejoin="round"/>' % (' '.join('%g,%g' % p for p in pts), TEAL))
        for i in (hi if isinstance(hi, list) else [hi]):
            if i is not None: g.append('<circle class="il-ping" cx="%g" cy="%g" r="8" fill="none" stroke="%s" stroke-width="3"/>' % (pts[i][0], pts[i][1], CORAL))
    elif kind == 'flow':
        n = len(data); bw = (w - (n - 1) * 16) / n
        for i, s in enumerate(data):
            x = x0 + i * (bw + 16)
            g.append('<rect x="%g" y="%g" width="%g" height="56" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y0 + 20, bw, '#e7f3f2' if i < n - 1 else '#fdeee9', TEAL if i < n - 1 else CORAL))
            g.append(_t(x + bw / 2, y0 + 53, s, min(15, (bw - 8) / max(1, len(s)) * 1.05)))
            if i < n - 1: g.append('<path d="M%g %g l12 0 m-5 -5 l5 5 l-5 5" stroke="%s" stroke-width="2.5" fill="none"/>' % (x + bw + 2, y0 + 48, INK))
    elif kind == 'list':
        for i, s in enumerate(data[:4]):
            ok = not s.startswith('✗')
            g.append(_t(x0 + 4, y0 + 18 + i * 27, s, min(15, w / max(1, len(s)) * 1.0), INK if ok else CORAL, 'start', '600'))
    elif kind == 'gauge':
        v = data; cx, cy, r = X + W / 2, y0 + h - 8, 70
        import math
        a = math.pi * (1 - v / 100)
        g.append('<path d="M%g %g A%d %d 0 0 1 %g %g" stroke="#dfe7ea" stroke-width="16" fill="none"/>' % (cx - r, cy, r, r, cx + r, cy))
        g.append('<path class="il-draw" d="M%g %g A%d %d 0 0 1 %g %g" stroke="%s" stroke-width="16" fill="none"/>' % (cx - r, cy, r, r, cx + r * math.cos(a), cy - r * math.sin(a), TEAL if v >= 60 else CORAL))
        g.append(_t(cx, cy - 10, '%g%%' % v, 26, INK, weight='800'))
    elif kind == 'table':
        rh = min(26, h / len(data))
        for i, row in enumerate(data):
            cw = w / len(row)
            for j, c in enumerate(row):
                g.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" stroke="#c9d5dc"/>' % (x0 + j * cw, y0 + i * rh, cw, rh, '#e7f3f2' if i == 0 else '#fff'))
                g.append(_t(x0 + j * cw + cw / 2, y0 + i * rh + rh * .68, str(c).lstrip('!'), 13, CORAL if str(c).startswith('!') else INK, weight='800' if str(c).startswith('!') else '600'))
    elif kind == 'news':
        g.append('<rect x="%g" y="%g" width="%g" height="%g" fill="#faf8f2" stroke="#c9c2ad"/>' % (x0, y0, w, h))
        g.append(_t(x0 + 10, y0 + 26, data[0], 17, INK, 'start', '800'))
        for i, s in enumerate(data[1:4]): g.append(_t(x0 + 10, y0 + 52 + i * 22, s, 13, '#4b5a66', 'start', '500'))
    elif kind == 'chat':
        for i, s in enumerate(data[:3]):
            right = i % 2 == 1; tw = min(w - 20, 14 * len(s) + 24)
            x = x0 + w - tw if right else x0
            g.append('<rect x="%g" y="%g" width="%g" height="28" rx="14" fill="%s"/>' % (x, y0 + i * 34, tw, '#fdeee9' if right else '#e7f3f2'))
            g.append(_t(x + tw / 2, y0 + i * 34 + 19, s, 13))
    elif kind == 'tokens':
        x, y = x0, y0 + 10
        for i, s in enumerate(data):
            tw = 15 * len(s) + 18
            if x + tw > x0 + w: x, y = x0, y + 40
            g.append('<rect class="il-pop" x="%g" y="%g" width="%g" height="30" rx="8" fill="%s" style="animation-delay:%gs"/>' % (x, y, tw, ['#e7f3f2', '#fdeee9', '#fff4dc'][i % 3], i * .15))
            g.append(_t(x + tw / 2, y + 20, s, 15)); x += tw + 8
    elif kind == 'slides':
        n = len(data); sw = (w - (n - 1) * 10) / n
        for i, s in enumerate(data):
            g.append('<rect x="%g" y="%g" width="%g" height="%g" rx="4" fill="%s" stroke="%s"/>' % (x0 + i * (sw + 10), y0 + 16, sw, sw * .7, '#e7f3f2' if i else '#2a5d63', TEAL))
            g.append(_t(x0 + i * (sw + 10) + sw / 2, y0 + 16 + sw * .42, s, 12, '#fff' if i == 0 else INK))
    elif kind == 'cal':
        n, k = data; cols = 10 if n > 20 else 7; rows = -(-n // cols); cw = w / cols; rh = min(22, h / rows)
        for i in range(n):
            g.append('<rect x="%g" y="%g" width="%g" height="%g" rx="3" fill="%s"/>' % (x0 + (i % cols) * cw + 1.5, y0 + (i // cols) * rh + 1.5, cw - 3, rh - 3, CORAL if i == k - 1 else (TEAL if i < k else '#dfe7ea')))
    elif kind == 'music':
        for i in range(5): g.append('<path d="M%g %g h%g" stroke="#9fb2bd" stroke-width="1.5"/>' % (x0, y0 + 20 + i * 12, w))
        for i, s in enumerate(data):
            x = x0 + 30 + i * (w - 40) / max(1, len(data)); y = y0 + 64 - (i % 3) * 14
            g.append('<circle cx="%g" cy="%g" r="7" fill="%s"/><path d="M%g %g v-30" stroke="%s" stroke-width="2.5"/>' % (x, y, INK, x + 6.5, y, INK))
            g.append(_t(x, y0 + h - 4, s, 12, TEAL))
    elif kind == 'poster':
        g.append('<rect x="%g" y="%g" width="%g" height="%g" fill="#1f3550"/>' % (X + W / 2 - 70, y0 - 4, 140, h))
        g.append(_t(X + W / 2, y0 + 40, data[0], 18, '#ffd166', weight='800'))
        for i, s in enumerate(data[1:3]): g.append(_t(X + W / 2, y0 + 70 + i * 22, s, 12, '#e7f3f2', weight='500'))
    elif kind == 'vs':
        a, b2 = data
        g.append('<rect x="%g" y="%g" width="%g" height="70" rx="10" fill="#fdeee9"/>' % (x0, y0 + 14, w / 2 - 22))
        g.append('<rect x="%g" y="%g" width="%g" height="70" rx="10" fill="#e7f3f2"/>' % (x0 + w / 2 + 22, y0 + 14, w / 2 - 22))
        fs = lambda q: min(15, (w / 2 - 34) / max(1, len(q)) * 1.15)
        g.append(_t(x0 + w / 4 - 11, y0 + 55, a, fs(a), CORAL)); g.append(_t(x0 + 3 * w / 4 + 11, y0 + 55, b2, fs(b2), TEAL)); g.append(_t(x0 + w / 2, y0 + 56, 'VS', 18, INK, weight='900'))
    elif kind == 'clock':
        cx, cy = X + W / 2, y0 + 40
        g.append('<circle cx="%g" cy="%g" r="36" fill="#fff" stroke="%s" stroke-width="5"/>' % (cx, cy, TEAL))
        g.append('<path class="il-hand2" d="M%g %g v-26" stroke="%s" stroke-width="4" stroke-linecap="round" style="transform-origin:%gpx %gpx"/>' % (cx, cy, CORAL, cx, cy))
        g.append(_t(cx, Y + H - 12, data, 14, INK))
    return ''.join(g)

POS = {2: [(2, 0), (77, 1)], 3: [(0, 0), (13, 2), (79, 1)]}

def illus_html(sc, face, k=0):
    cast = [c.split(':', 1) for c in sc['cast']]
    who = [(c[0].split('.')[0], c[0].split('.')[1], c[1]) for c in cast]
    pos = POS[min(3, max(2, len(who)))]
    if sc.get('img'):
        bubs = ''.join('<div class="il-b il-%s"><b>%s</b>%s</div>' % (w, NAMES[w], _e(t)) for w, m, t in who)
        return ('<figure class="illus il-photo"><div class="il-stage"><img src="%s" width="1200" height="675" loading="lazy" alt="%s"></div><div class="il-bubs">%s</div><figcaption>%s</figcaption></figure>'
                % (sc['img'], _e('쉬어 가는 그림: ' + sc['cap'] + ' — ' + ', '.join(NAMES[w] for w, m, t in who) + '이(가) 나오는 장면'), bubs, _e(sc['cap'])))
    imgs = ''.join('<span class="il-c" style="left:%g%%;animation-delay:%gs">%s</span>' % (pos[i][0], i * .4, face(w, m, 160)) for i, (w, m, _) in enumerate(who))
    bubs = ''.join('<div class="il-b il-%s"><b>%s</b>%s</div>' % (w, NAMES[w], _e(t)) for w, m, t in who)
    svg = '<svg viewBox="0 0 760 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">%s%s</svg>' % (_bg(sc['bg']), _board(sc['board']))
    return ('<figure class="illus" role="img" aria-label="%s"><div class="il-stage">%s%s</div><div class="il-bubs">%s</div><figcaption>%s</figcaption></figure>'
            % (_e('쉬어 가는 그림: ' + sc['cap']), svg, imgs, bubs, _e(sc['cap'])))

CSS = r'''
.illus{margin:26px auto;max-width:780px;background:#fff;border:1px solid #d8e2e6;border-radius:18px;padding:10px 10px 12px;box-shadow:0 6px 18px rgba(20,50,60,.07)}
.il-stage{position:relative;aspect-ratio:760/300;border-radius:12px;overflow:hidden}
.il-photo .il-stage{aspect-ratio:16/9}.il-photo .il-stage img{width:100%;height:100%;object-fit:cover;display:block}
.il-stage svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.il-c{position:absolute;bottom:2%;width:20%;max-width:170px;animation:ilbob 3.2s ease-in-out infinite}
.il-c img{width:100%;height:auto;display:block;filter:drop-shadow(0 4px 3px rgba(0,0,0,.18))}
.il-bubs{display:flex;gap:10px;flex-wrap:wrap;margin-top:10px}
.il-b{flex:1 1 200px;position:relative;background:#f3f8f8;border:2px solid #cfe2e2;border-radius:14px;padding:8px 12px;font-size:15px;line-height:1.5;color:#21323f}
.il-b:before{content:"";position:absolute;top:-9px;left:22px;width:14px;height:14px;background:inherit;border-left:2px solid #cfe2e2;border-top:2px solid #cfe2e2;transform:rotate(45deg)}
.il-b b{display:block;font-size:12px;color:#0f7b7b;margin-bottom:1px}
.il-b.il-robo,.il-b.il-moa,.il-b.il-asst,.il-b.il-x3{background:#fdf3ef;border-color:#f1d2c8}.il-b.il-robo:before,.il-b.il-moa:before,.il-b.il-asst:before,.il-b.il-x3:before{border-color:#f1d2c8}
.il-b.il-robo b,.il-b.il-moa b,.il-b.il-asst b,.il-b.il-x3 b{color:#c4553e}
.il-b.il-doc{background:#fbf6e6;border-color:#eadcb0}.il-b.il-doc:before{border-color:#eadcb0}.il-b.il-doc b{color:#9a7a1c}
.illus figcaption{font-size:13px;color:#5b6874;margin-top:8px;text-align:center}
.il-belt{animation:ilbelt 9s linear infinite}
.il-lamp{animation:illamp 1.6s steps(2) infinite}
.il-needle{transform-origin:53px 150px;animation:ilneedle 2.4s ease-in-out infinite alternate}
.il-smoke,.il-note{animation:ilfloat 3s ease-in-out infinite alternate}
.il-spot{animation:illamp 4s ease-in-out infinite alternate}
.il-star{animation:illamp 2.2s ease-in-out infinite alternate}
.il-bar{transform-box:fill-box;transform-origin:bottom;animation:ilgrow 1.2s ease-out both}
.il-pop{animation:ilpop .6s ease-out both}
.il-ping{transform-box:fill-box;transform-origin:center;animation:ilping 1.6s ease-in-out infinite}
.il-hand,.il-hand2{transform-origin:672px 88px;animation:ilspin 12s linear infinite}
.il-hand2{animation-duration:6s}
@keyframes ilbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}
@keyframes ilbelt{from{transform:translateX(0)}to{transform:translateX(-200px)}}
@keyframes illamp{from{opacity:1}to{opacity:.35}}
@keyframes ilneedle{from{transform:rotate(-30deg)}to{transform:rotate(40deg)}}
@keyframes ilfloat{from{transform:translateY(0)}to{transform:translateY(-8px)}}
@keyframes ilgrow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes ilpop{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@keyframes ilping{0%,100%{transform:scale(1)}50%{transform:scale(1.5)}}
@keyframes ilspin{to{transform:rotate(360deg)}}
@media (max-width:560px){.il-b{flex-basis:100%;font-size:14px}.il-c{width:26%}}
@media (prefers-reduced-motion:reduce){.illus *{animation:none!important}}
'''
