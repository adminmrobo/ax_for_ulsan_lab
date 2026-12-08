#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""울산 AX 연구소 — 공통 빌드 엔진 (기준: adminmrobo/ax_for_product_lab의 build/build.py)
   <사이트>/src/site.py(설정) + plan.py(계획표) + index.py(첫 화면) + chNN.py(챕터 원고) + fx_data.py(움직이는 화면, 선택) + practice.py(실전 연습장, 선택)
   → <사이트>/chapters/chNN_slug.html, <사이트>/index.html, <사이트>/practice/index.html, <사이트>/assets/
   사용: python3 engine/build.py common   (또는 management, manufacturing, all)"""
import os, re, json, base64, html, glob, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); REPO_ROOT = os.path.dirname(HERE)
SITE_KEY = sys.argv[1] if len(sys.argv) > 1 else 'common'
if SITE_KEY == 'all':
    import subprocess
    rc = 0
    for k in ('common', 'management', 'manufacturing'):
        print('==', k); rc |= subprocess.call([sys.executable, os.path.abspath(__file__), k])
    sys.exit(rc)
ROOT = os.path.join(REPO_ROOT, SITE_KEY); SRC = os.path.join(ROOT, 'src')
sys.path.insert(0, HERE)
CSS = ''.join(open(os.path.join(HERE, f), encoding='utf-8').read() for f in ('lab.css', 'ml.css', 'ax.css'))
import sys as _sys; _sys.path.insert(0, HERE)
import illus as ILL
CSS += ILL.CSS
JS = open(os.path.join(HERE, 'lab.js'), encoding='utf-8').read() + '\n' + open(os.path.join(HERE, 'fx.js'), encoding='utf-8').read()
KGX = open(os.path.join(HERE, 'kgx.js'), encoding='utf-8').read()
# 사이트별 설정 (src/site.py) — 빠진 값은 아래 기본값
CFG = dict(TODAY='2026-12-05', SITE='https://adminmrobo.github.io/ax_for_ulsan_lab/%s/' % SITE_KEY, REPO='https://github.com/adminmrobo/ax_for_ulsan_lab',
           SERIES='AX 연구실', COURSE='AX 과정', NOTION='', AUTHOR='안상선', AUTHOR_URL='https://adminmrobo.github.io/who_am_i/who_am_i.html', AFFIL='(주)M-Robo 대표',
           LICENSE='CC BY-NC 4.0', HUB_TITLE='울산 AX 연구소', HUB_URL='../index.html', AREA=('AX', 'AI transformation', '일하는 방식을 AI로 바꾸는 일. 도구 도입이 아니라 업무 흐름의 변화를 뜻한다.'),
           DOMAIN=['ax'], STAGE={'도입': ('intro', '#1e55c8'), '특화': ('spec', '#0b7a86'), '실습': ('prac', '#a35c00')}, STAGE_H=None, HOURS_NOTE='', CEO_SEC=None, ROI_CFG=None,
           PRACTICE_DESC='', DEFAULT_ROBO='', DEFAULT_DOC='', SLOT_SUB='')
exec(open(os.path.join(SRC, 'site.py'), encoding='utf-8').read(), CFG)
TODAY, SITE, REPO, SERIES, COURSE, NOTION = CFG['TODAY'], CFG['SITE'], CFG['REPO'], CFG['SERIES'], CFG['COURSE'], CFG['NOTION']
AUTHOR, AUTHOR_URL, AFFIL, LICENSE = CFG['AUTHOR'], CFG['AUTHOR_URL'], CFG['AFFIL'], CFG['LICENSE']
HAS_PRACTICE = os.path.exists(os.path.join(SRC, 'practice.py'))
SKILL = 'ai-lab-explainer-plain 1.6'
E = html.escape
EXM = {k: v['key'] for k, v in json.load(open(os.path.join(HERE, 'expression_map.json'), encoding='utf-8')).items() if isinstance(v, dict) and 'key' in v}
for w in ('x1', 'x2', 'x3'):
    EXM.update({w + '_smile': w + '_e13', w + '_joy': w + '_e01', w + '_think': w + '_e09', w + '_proud': w + '_e16', w + '_shock': w + '_e24', w + '_wow': w + '_e04'})
EXM.update({'sia_sleepy': 'sia_e17', 'robo_calc': EXM.get('robo_calc', 'robo_e09')})
NAMES = {'doc': '박사', 'asst': '조수 하루', 'fly': '초파리 연구원', 'robo': '주판봇', 'sia': '인턴 시아', 'moa': '인턴 모아', 'x1': 'X1', 'x2': 'X2', 'x3': 'X3'}
TEAM = {'sia': 'f', 'x1': 'f', 'x2': 'f', 'fly': 'f', 'moa': 'r', 'asst': 'r', 'x3': 'r', 'robo': 'r', 'doc': 'j'}
DUEL_KEYS = ['fly_point', 'robo_coin', 'fly_arms', 'robo_sigh', 'doc_judge', 'asst_spark', 'fly_cry', 'fly_coffee', 'robo_happy', 'doc_think', 'asst_smile', 'robo_meh', 'asst_report', 'robo_calc', 'asst_shock', 'robo_blush', 'doc_front', 'asst_firm']
BANNED = ['사다리', '관통', '칸', '수포자', '통포자', '수학 포기', '수학을 포기', '쉽죠', '당연히', '기초인데', 'API 키', '[통계 삽입]', '[인용']
STAGE = CFG['STAGE']
IMPORTMAP = '<script type="importmap">{"imports":{"three":"%sassets/vendor/three/three.module.min.js","three/addons/":"%sassets/vendor/three/addons/"}}</script>'

def key_of(k):
    return EXM.get(k, k)

def sprite_b64(key):
    k = key_of(key); who = k.split('_')[0]
    p = os.path.join(HERE, 'sprites', who, k + '.webp')
    if not os.path.exists(p):
        base = {'doc': 'doc_e08', 'asst': 'asst_e13', 'fly': 'fly_e10', 'robo': 'robo_e13', 'sia': 'sia_e13', 'moa': 'moa_e13', 'x1': 'x1_e13', 'x2': 'x2_e13', 'x3': 'x3_e13'}.get(who)
        p = os.path.join(HERE, 'sprites', who, (base or '') + '.webp')
        if not base or not os.path.exists(p): return None, None
        k = base
    return k, 'data:image/webp;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

def face(who, mood='smile', size=56, cls=''):
    return '<img data-who="%s" data-mood="%s" width="%d" height="%d" alt="" aria-hidden="true"%s>' % (who, mood, size, size, (' class="%s"' % cls) if cls else '')

def say(who, mood, text):
    tag = {'f': ' · 초파리팀', 'r': ' · 주판봇팀', 'j': ' · 심판'}.get(TEAM.get(who), '') if who not in ('fly', 'robo') else ' · 조장'
    return '<div class="say">%s<div class="bub"><span class="who w-%s">%s</span><p>%s</p></div></div>' % (face(who, mood), who if who in ('doc', 'asst', 'fly', 'robo', 'sia', 'moa') else 'sia', NAMES[who] + tag, text)

def slugify(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
def esc_json(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')

def scene_chip(sc):
    kind, team, who = sc
    cls = 'team-f' if team == '초파리팀' else 'team-r' if team == '주판봇팀' else 'judge' if team in ('심판', '전체', '두 팀') else 'talk-s'
    return '<span class="scene %s">%s · %s%s</span>' % (cls, kind, team, (' · ' + who) if who else '')

def teams_html():
    def mem(w, m, role): return '<div class="mem">%s<div><b>%s</b> — %s</div></div>' % (face(w, m, 40), NAMES[w], role)
    return ('<div class="teams"><div class="team f"><h4>🔴 초파리팀 — “현장부터 의심하고 짚어 본다”</h4>%s%s%s%s</div>'
            '<div class="team r"><h4>🔵 주판봇팀 — “도구를 크게, 많이, 빨리 써 본다”</h4>%s%s%s%s</div></div>'
            '<div class="judgebar">%s<div><b>박사 — 심판</b> · 팀 발표가 끝나면 숫자로 판정하고, 처음 오신 분이 막힐 곳을 짚어 주는 선생님 역할도 함께 맡습니다.</div></div>') % (
        mem('fly', 'clip', '조장. 그럴듯한 AI 답을 일단 의심한다'), mem('sia', 'smile', '인턴 1. 조용하고 꼼꼼한 정리 담당 (가끔 졸음)'), mem('x1', 'smile', '미공개 연구원. 질문이 짧고 날카롭다'), mem('x2', 'smile', '미공개 연구원. 숫자 확인 담당'),
        mem('robo', 'smile', '조장. 최신 도구와 큰 숫자를 좋아한다'), mem('moa', 'smile', '인턴 2. 기록을 모으고 응원이 제일 크다'), mem('asst', 'smile', '조수. 처음 배우는 사람의 눈높이로 묻고 숫자를 발표'), mem('x3', 'smile', '미공개 연구원. 막내, 버튼을 먼저 눌러 본다'),
        face('doc', 'front', 52))

# ── 지식 그래프 ─────────────────────────────────
def build_kg(P):
    page = P['id']; nodes, edges, seen = [], [], set()
    def N(id, type, ko, en, anchor, **kw):
        if id in seen: return
        seen.add(id); n = {'id': id, 'type': type, 'label': {'ko': ko, 'en': en}, 'page': page, 'anchor': anchor, 'domain': CFG['DOMAIN'], 'status': 'known', 'confidence': kw.pop('confidence', 'high')}
        n.update({k: v for k, v in kw.items() if v is not None}); nodes.append(n)
    def Lk(s, p, o, anchor, conf='high'): edges.append({'s': s, 'p': 'lab:' + p, 'o': o, 'anchor': anchor, 'confidence': conf})
    topic = 'lab:topic/' + SITE_KEY + '-ch%s' % P['num']
    N(topic, 'Topic', P['title'], P['title_en'], '#top', definition={'ko': P['question']})
    AREA_ID = 'lab:topic/' + slugify(CFG['AREA'][1])
    N(AREA_ID, 'Area', CFG['AREA'][0], CFG['AREA'][1], '#top', definition={'ko': CFG['AREA'][2]})
    Lk(topic, 'broader', AREA_ID, '#top')
    cids = []
    for i, s in enumerate(P['steps']):
        cid = s.get('cid') or ('lab:concept/' + slugify(s['en'])); cids.append(cid); anc = '#' + s['id']
        N(cid, s.get('ctype', 'Concept'), s['concept'], s['en'], anc, definition={'ko': s.get('def', s['title'])}, level=i + 1, family='ax')
        Lk(cid, 'broader', topic, anc)
        sec = 'lab:section/%s-%s' % (page, s['id']); N(sec, 'Section', '%s 단계 %d' % (P['short'], i + 1), 'step %d' % (i + 1), anc); Lk(cid, 'explainedIn', sec, anc)
        if i > 0: Lk(cids[i - 1], 'prerequisiteOf', cid, anc)
        if s.get('limit'):
            lid = 'lab:limitation/%s-%s' % (page, s['id']); N(lid, 'Limitation', s.get('limit_label', '이 단계의 한계'), 'limitation of ' + s['en'], anc, definition={'ko': re.sub('<[^>]+>', '', s['limit'])[:160]})
            Lk(cid, 'hasLimitation', lid, anc)
            if i + 1 < len(P['steps']):
                nx = P['steps'][i + 1]; Lk(lid, 'addressedBy', nx.get('cid') or ('lab:concept/' + slugify(nx['en'])), '#' + nx['id'])
        if s.get('pair'):
            aid = 'lab:analogy/%s-%s' % (page, s['id']); N(aid, 'Analogy', s.get('analogy', '일상 비유'), 'analogy: ' + s['en'], anc, definition={'ko': re.sub('<[^>]+>', '', s['pair'][0][1])[:160]}); Lk(aid, 'analogyOf', cid, anc)
        if s.get('sim'):
            sid = 'lab:simulation/%s-%s' % (page, s['id']); N(sid, 'Simulation', s['sim'], 'simulation: ' + s['en'], anc); Lk(cid, 'demonstratedBy', sid, anc)
        for qi, q in enumerate(s.get('quiz', [])):
            qid = 'lab:quiz/%s-%s-%d' % (page, s['id'], qi + 1); N(qid, 'QuizItem', re.sub('<[^>]+>', '', q['q'])[:60], 'quiz %s-%d' % (s['id'], qi + 1), anc); Lk(qid, 'assesses', cid, anc)
    sid_list = [s['id'] for s in P['steps']]
    for k, g in P.get('gloss', {}).items():
        tid = 'lab:term/' + g[3]; stepid = g[4] if len(g) > 4 and g[4] in sid_list else sid_list[0]; ci = sid_list.index(stepid)
        N(tid, 'Term', k, g[3].replace('-', ' '), '#' + stepid, definition={'ko': g[2]})
        Lk(tid, 'explainedIn', 'lab:section/%s-%s' % (page, stepid), '#' + stepid); Lk(tid, 'partOf', cids[ci], '#' + stepid)
    for r in P['refs']: N('lab:work/' + r['id'], 'Work', r['title'], r.get('title_en', r['title']), '#sources')
    used = set()
    for f in P.get('facts', []):
        fid, text, kind, ref, stepid, loc = f; stepid = stepid if stepid in sid_list else sid_list[0]; ci = sid_list.index(stepid)
        cl = 'lab:claim/%s-%s' % (page, fid.lower())
        if kind == '미확인':
            q = cl.replace('claim', 'question'); N(q, 'Question', text, 'open question ' + fid, '#' + stepid, confidence='low'); Lk(cids[ci], 'raises', q, '#' + stepid, 'low'); continue
        N(cl, 'Claim', text, 'claim ' + fid, '#' + stepid, evidence=[fid], source=[{'ref': ref, 'loc': loc}]); Lk(cl, 'supports', cids[ci], '#' + stepid); Lk(cl, 'assertedIn', 'lab:work/' + ref, '#' + stepid); used.add(ref)
    for r in P['refs']:
        if r['id'] not in used: Lk(topic, 'derivedFrom', 'lab:work/' + r['id'], '#sources')
    N('lab:question/%s-core' % page, 'Question', P['question'], 'core question', '#top'); Lk(topic, 'raises', 'lab:question/%s-core' % page, '#top')
    d = P['duel']; dq = 'lab:question/%s-duel' % page; N(dq, 'Question', d['q'], 'duel question', '#duel'); Lk(cids[-1], 'raises', dq, '#duel')
    m1, m2, mt = 'lab:method/%s-fly' % page, 'lab:method/%s-robo' % page, 'lab:metric/%s' % page
    N(m1, 'Method', d['fly_pick'], 'option A (team fruit fly)', '#duel', definition={'ko': d['fly_line']}); N(m2, 'Method', d['robo_pick'], 'option B (team abacus bot)', '#duel', definition={'ko': d['robo_line']}); N(mt, 'Metric', d['metric'], 'duel metric', '#duel')
    st = min(d.get('step', len(cids) - 1), len(cids) - 1)
    Lk(m1, 'contrastsWith', m2, '#duel'); Lk(m1, 'evaluatedBy', mt, '#duel'); Lk(m2, 'evaluatedBy', mt, '#duel'); Lk(m1, 'relatedTo', cids[st], '#duel'); Lk(m2, 'relatedTo', cids[st], '#duel')
    for pre in P.get('prereq', []):
        pid = 'lab:topic/' + SITE_KEY + '-ch%s' % pre; N(pid, 'Topic', '챕터 %d' % int(pre), 'chapter %d' % int(pre), '#top'); Lk(pid, 'prerequisiteOf', topic, '#top')
    ids = {n['id'] for n in nodes}
    for e in edges: assert e['s'] in ids and e['o'] in ids, (page, e)
    deg = {i: 0 for i in ids}
    for e in edges: deg[e['s']] += 1; deg[e['o']] += 1
    iso = [i for i, v in deg.items() if v == 0]; assert not iso, (page, iso)
    return {'version': '1.0', 'page': page, 'domain': CFG['DOMAIN'], 'nodes': nodes, 'edges': edges}

def jsonld(kg, meta):
    ctx = {'@vocab': 'urn:lab:', 'lab': 'urn:lab:', 'skos': 'http://www.w3.org/2004/02/skos/core#', 'schema': 'https://schema.org/'}
    g = []
    for n in kg['nodes']:
        t = ['lab:' + n['type']] + (['skos:Concept', 'schema:DefinedTerm'] if n['type'] in ('Concept', 'Method', 'Term', 'Limitation', 'Metric', 'Topic', 'Area') else [])
        o = {'@id': n['id'], '@type': t, 'skos:prefLabel': [{'@value': n['label']['ko'], '@language': 'ko'}, {'@value': n['label']['en'], '@language': 'en'}]}
        if n.get('definition'): o['skos:definition'] = {'@value': n['definition']['ko'], '@language': 'ko'}
        g.append(o)
    for e in kg['edges']: g.append({'@id': e['s'], e['p']: {'@id': e['o']}})
    g.append({'@id': meta['url'], '@type': 'schema:LearningResource', 'schema:name': meta['title'], 'schema:inLanguage': 'ko', 'schema:author': {'@type': 'schema:Person', 'schema:name': AUTHOR}, 'schema:license': LICENSE})
    return {'@context': ctx, '@graph': g}

# ── 3D 무대 표지 ─────────────────────────────────
CREW_ORDER = ['doc', 'asst', 'fly', 'sia', 'x1', 'x2', 'robo', 'moa', 'x3']
CREW_ROLE = {'doc': '심판 · 선생님', 'asst': '눈높이 질문 · 발표', 'fly': '초파리팀 조장 · 의심', 'sia': '정리 담당', 'x1': '짧은 질문', 'x2': '숫자 확인',
             'robo': '주판봇팀 조장 · 도구', 'moa': '기록 · 응원', 'x3': '먼저 눌러 보기'}

def crewline(roles=None, title='오늘의 연구실 식구'):
    roles = dict(CREW_ROLE, **(roles or {}))
    cells = ''.join('<li class="cw-%s">%s<b>%s</b><span>%s</span></li>' % (TEAM.get(w, 'j'), face(w, 'smile' if w not in ('doc',) else 'front', 56), NAMES[w], roles[w]) for w in CREW_ORDER)
    return '<section class="crewline" aria-label="%s"><h4>%s <small>아홉 식구가 모두 나옵니다</small></h4><ul>%s</ul></section>' % (title, title, cells)

def viewbar(hint='건물 · 작업대를 3D로 둘러봅니다'):
    return ('<div class="viewbar" role="group" aria-label="보기 방식"><div class="wrap"><span class="vb-l">보기</span>'
            '<button type="button" class="vbt on" data-v="read" aria-pressed="true">📖 읽기 화면</button>'
            '<button type="button" class="vbt" data-v="3d" aria-pressed="false">🏭 3D 대시보드</button><span class="vb-h">%s</span></div></div>') % hint

def stage3d(scene, alt, hud, chip, cast=(('fly', 'point'), ('sia', 'smile'), ('doc', 'front'), ('moa', 'cheer'), ('robo', 'coin')), extra='', hint='건물 · 작업대를 3D로 둘러봅니다'):
    shelf = ''.join(face(w, m, 64) for w, m in cast)
    return viewbar(hint) + ('<!-- lab-cover --><header class="cover3d" id="cover" hidden><div class="wrap"><div class="stage" id="stage" data-scene="%s"%s><canvas aria-label="%s"></canvas>'
            '<div class="hud">%s</div><div class="hud2" id="hud2"></div></div>'
            '<div class="stagebar"><span class="cover-chip">%s</span><span class="shelf">%s</span><span class="hint3d">끌어서 돌리기 · 두 손가락이나 휠로 확대 · 물건에 손을 대면 설명</span></div></div></header><!-- /lab-cover -->') % (
        scene, extra, E(alt), hud, chip, shelf)

VIEW_JS = ('''var cov=document.getElementById("cover"),bts=document.querySelectorAll(".viewbar .vbt"),done=false;
function m3(){if(done)return;done=true;document.querySelectorAll(".stage[data-scene]").forEach(function(st){var s=scenes[st.dataset.scene]||scenes.slot;
mount(st,function(api){return s.build(api,st);},s.opts||{}).then(function(a){if(a)st.classList.add("ready");}).catch(function(e){console.warn("3d",e);});});}
function setv(v,scroll){if(!cov)return;cov.hidden=v!=="3d";bts.forEach(function(b){var on=b.dataset.v===v;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on);});
if(v==="3d"){m3();if(scroll)cov.scrollIntoView({behavior:"smooth",block:"start"});}}
bts.forEach(function(b){b.onclick=function(){setv(b.dataset.v,true);};});
if(/[?&]view=3d/.test(location.search)||location.hash==="#3d")setv("3d",false);''')

def stage_script(rel):
    return (IMPORTMAP % (rel, rel)) + ('<script type="module">import {mount} from "%sassets/sf3d.js";import {scenes} from "%sassets/scenes.js";' % (rel, rel)) + VIEW_JS + '</script>'

def whymath(s):
    h = ['<div class="whymath">']
    if s.get('why'):
        w = s['why']
        h.append('<div class="whybox"><h4>왜 이 방법을 쓰나</h4><ol><li><b>문제 상황</b> — %s</li><li><b>앞 방법의 한계</b> — %s</li><li><b>그래서 이렇게</b> — %s</li></ol><div class="easy"><b>쉽게 말하면</b> %s</div></div>' % (w['problem'], w['limit'], w['solution'], w['easy']))
    if s.get('math'):
        m = s['math']
        rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in m['rows'])
        h.append('<div class="mathbox"><h4>수학 수식을 어려워하는 조수가 대신 물어봅니다</h4><div class="q">%s<p>“%s”</p></div>'
                 '<p><b>학교 수학으로 보면</b> — %s</p>%s<table><thead><tr><th>식 조각</th><th>읽는 법과 뜻</th></tr></thead><tbody>%s</tbody></table>'
                 '<div class="calc"><b>숫자로 한 번 해 보기</b><br>%s</div><div class="q">%s<p>%s</p></div></div>' % (
            face('asst', 'shock', 44), m['q'], m['school'], ('<div class="eqline">%s</div>' % m['eq']) if m.get('eq') else '', rows, m['calc'], face('asst', 'spark', 44), m['comment']))
    h.append('</div>')
    return ''.join(h) if len(h) > 2 else ''

def fold(title, sub, inner, open_=False):
    if not inner.strip(): return ''
    return '<details class="fold"%s><summary>%s<small>%s</small></summary><div class="in">%s</div></details>' % (' open' if open_ else '', title, sub, inner)

def fx_html(items):
    h = []
    for it in items or []:
        if 'linesim' in it: h.append('<div class="linesim" data-cfg="%s"></div>' % E(json.dumps(it['linesim'], ensure_ascii=False)))
        for w in ('aidemo', 'fxbars', 'fxroi', 'fxflow', 'fxtrend', 'fxoee', 'fxtrain', 'fxsort', 'fxpareto'):
            if w in it: h.append('<div class="%s fxw" data-cfg="%s"></div>' % (w, E(json.dumps(it[w], ensure_ascii=False))))
        if 'html' in it: h.append(it['html'])
        if it.get('caption'): h.append('<p class="fxcap">%s</p>' % it['caption'])
    return ''.join(h)

def pxcover(key, alt, rel='../'):
    if not os.path.exists(os.path.join(ROOT, 'assets', 'img', 'cover', key + '.webp')): return ''
    return '<figure class="pxcover"><img src="%sassets/img/cover/%s.webp" width="1280" height="720" alt="%s" fetchpriority="high"></figure>' % (rel, key, E(alt))

def deep(title, sub, inner, open_=False):
    if not inner.strip(): return ''
    return '<details class="deep"%s><summary><span class="dt">%s</span><span class="ds">%s</span></summary><div class="in">%s</div></details>' % (' open' if open_ else '', title, sub, inner)

def step_html(P, i, s):
    h = ['<section class="level" id="%s"><div class="wrap">' % s['id']]
    h.append('<div class="lvhead"><span class="hex">%d</span><div><h2>%s</h2>%s<span class="tag m">개념: %s</span><span class="tag a">%s</span></div></div>' % (
        i + 1, s['title'], ''.join(scene_chip(sc) for sc in s.get('scenes', [])), s['concept'], s['tag']))
    if s.get('situation'): h.append('<p class="kicker" style="margin-top:4px">상황</p>' + say('doc', 'think', s['situation']))
    if s.get('bridge'): h.append('<p class="bridge-line"><b>지도에서 지금 위치 —</b> %s</p>' % s['bridge'])
    h.append(fx_html(s.get('fx')))
    if s.get('pair'):
        (lt, lb), (rt, rb) = s['pair']; h.append('<div class="pair"><div><h4>%s</h4><p>%s</p></div><div><h4>%s</h4><p>%s</p></div></div>' % (lt, lb, rt, rb))
    if s.get('body'): h.append(s['body'])
    if s.get('talk'): h.append('<div class="stalk">%s</div>' % ''.join(say(*t) for t in s['talk']))
    if s.get('panel'): h.append('<div class="panel"><p class="ptitle">%s</p>%s</div>' % (s.get('panel_title', '직접 해 보기'), s['panel']))
    if s.get('interp'): h.append('<p class="interp-card"><b>이 숫자는 업무에서 —</b> %s</p>' % s['interp'])
    h.append(fold('왜 이 방법을 쓰나 · 조수의 수식 질문', '원리와 숫자 계산을 펼쳐 보기', whymath(s)))
    if s.get('explain'):
        h.append(fold('풀어서 보면', '자세한 설명과 이 단계의 한계', '<div class="explain">%s%s</div>' % (s['explain'], ('<p class="limit"><b>이 단계의 한계 —</b> %s</p>' % s['limit']) if s.get('limit') else '')))
    if s.get('changed'): h.append('<p class="changed"><b>원자료와 다른 값 —</b> %s</p>' % s['changed'])
    if s.get('say'): h.append(say(*s['say']))
    if s.get('aicheck'): h.append(deep('AI 판단 코너', 'AI가 낸 답에서 이상한 점 찾기', s['aicheck']))
    if s.get('code'):
        rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(c), m) for c, m in s['code'])
        h.append(deep(s.get('code_title', '교안의 프롬프트로 보면'), '몰라도 됩니다', '<div class="tbl"><table><thead><tr><th>원문 한 줄</th><th>뜻</th></tr></thead><tbody>%s</tbody></table></div>' % rows))
    if s.get('check'):
        c = s['check']; h.append('<div class="selfcheck"><p class="sct">✓ %s</p><ol>%s</ol><p class="ask"><b>막혔다면 이렇게 물어봐 —</b> <q>%s</q></p></div>' % (c['title'], ''.join('<li>%s</li>' % x for x in c['items']), c['ask']))
    if s.get('quiz'): h.append('<div class="quiz" data-quiz="%s"></div>' % s['id'])
    h.append('</div></section>')
    return '\n'.join(x for x in h if x)

def duel_html(d):
    return '''<section class="level" id="duel"><div class="wrap">
<h2>팀 대항전 — %s</h2><p>%s</p>
<div class="duel" id="duelbox">
 <div class="head"><div>%s<div><b>초파리팀</b><br><span style="font-size:13px">%s</span></div></div><div class="vs">VS</div><div>%s<div><b>주판봇팀</b><br><span style="font-size:13px">%s</span></div></div></div>
 <div class="cards"><div><b>초파리팀의 선택: %s</b><p>“%s”</p></div><div><b>주판봇팀의 선택: %s</b><p>“%s”</p></div></div>
 <p style="margin:6px 0 4px;font-size:14px;color:#5b6874">먼저 맞혀 보기 — 심판 박사의 판정 기준: <b>%s</b></p>
 <div class="ctrl guess"><button type="button" class="bt" aria-pressed="false">초파리팀이 이길 것 같다</button><button type="button" class="bt" aria-pressed="false">주판봇팀이 이길 것 같다</button><span class="gnote" style="font-size:13px;color:#5b6874"></span></div>
 <div class="ctrl"><button type="button" class="bt primary go">결과 보기</button><button type="button" class="bt reset">다시 닫기</button></div>
 <div class="res" aria-live="polite">
  <div class="bars"><div class="bar f"><span>초파리팀</span><i><s></s></i><b></b></div><div class="bar r"><span>주판봇팀</span><i><s></s></i><b></b></div></div>
  <div class="say">%s<div class="bub"><span class="who w-asst">조수 하루 · 점수판</span><p class="ann"></p></div></div>
  <div class="say">%s<div class="bub"><span class="who w-doc">박사 · 심판</span><p class="ver"></p></div></div>
 </div>
</div>
%s
</div></section>''' % (d['q'], d['intro'], face('fly', 'point', 84), d.get('fly_who', '발표: 시아 · X1 · X2'), face('robo', 'coin', 84), d.get('robo_who', '발표: 모아 · 하루 · X3'),
       d['fly_pick'], d['fly_line'], d['robo_pick'], d['robo_line'], d['metric'], face('asst', 'firm'), face('doc', 'front'), d.get('after', ''))

def collect_sprites(body, duel=False):
    keys = set(re.findall(r'data-who="(\w+)" data-mood="(\w+)"', body)); want = {'%s_%s' % k for k in keys} | (set(DUEL_KEYS) if duel else set())
    sp = {}
    for k in sorted(want):
        kk, b = sprite_b64(k)
        if b: sp[kk] = b
    exmap = {k: key_of(k) for k in sorted(want)}
    return sp, exmap

def head(title, desc, og_title, url, extra='', og='cover_index'):
    return ('<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            '<title>%s</title><meta name="description" content="%s"><meta name="ahnboat:skill" content="%s"><meta property="og:title" content="%s"><meta property="og:type" content="article"><meta property="og:url" content="%s">'
            '<meta property="og:image" content="%sassets/img/og/%s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">%s'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet"><style>%s</style></head>') % (
        E(title), E(desc), SKILL, E(og_title), url, SITE, og if os.path.exists(os.path.join(ROOT, 'assets', 'img', 'og', og + '.jpg')) else 'cover_index', extra, CSS)

def footer(P, prev, nxt, rel='../'):
    src_rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (E(r['title']), E(r.get('by', '')), ('<a href="%s" target="_blank" rel="noopener">열기</a>' % E(r['URL'])) if r.get('URL') else '') for r in P.get('refs', []))
    pager = '<div class="pager">%s%s</div>' % (('<a href="%s"><small>← 앞 챕터</small>%s</a>' % (prev[0], E(prev[1]))) if prev else '<span></span>',
                                               ('<a href="%s" style="text-align:right"><small>다음 챕터 →</small>%s</a>' % (nxt[0], E(nxt[1]))) if nxt else (('<a href="%spractice/index.html" style="text-align:right"><small>마지막 장 →</small>실전 연습장</a>' % rel) if HAS_PRACTICE else '<span></span>'))
    return ('<footer id="sources"><div class="wrap">%s<h4>예시값 · 설명용 모형인 것</h4><ul>%s</ul><h4>이 페이지</h4>'
            '<p>글 · %s (<a href="%s" target="_blank" rel="noopener">소개</a>) · %s · <a href="https://ahnboat.xyz" target="_blank" rel="noopener">ahnboat.xyz</a> · 시리즈 「%s」 · 라이선스 %s · <a href="%s">저장소</a> · <a href="%sindex.html">연구실 지도</a> · <a href="%s%s">%s</a></p>'
            '<p>캐릭터 그림: 연구실 캐릭터 팩(fruitfly-lab-expressions, 저작권자 허락 없이 재사용 불가). 3D 무대: three.js 0.170(MIT) · 스마트 제조 연구실 3D 모듈을 흰 배경용으로 고친 판. 페이지 안 실험은 브라우저에서 계산하는 교육용 모형입니다.</p>%s</div></footer>') % (
        ('<h4>출처</h4><div class="tbl"><table><thead><tr><th>자료</th><th>저자·발행</th><th>링크</th></tr></thead><tbody>%s</tbody></table></div>' % src_rows) if src_rows else '',
        ''.join('<li>%s</li>' % x for x in P.get('models', ['페이지 안 실험의 숫자는 설명용 예시입니다.'])), AUTHOR, AUTHOR_URL, AFFIL, SERIES, LICENSE, REPO, rel, rel, CFG['HUB_URL'], E(CFG['HUB_TITLE']), pager)

def topnav(P, navs, rel='../'):
    return '<nav class="top" aria-label="이 페이지 차례"><a class="brand" href="%sindex.html"><span class="hex">%s</span>%s</a><div class="links">%s</div></nav>' % (rel, P['badge'], SERIES, ''.join('<a href="#%s">%s</a>' % a for a in navs))

# ── 수업 시간 추정 · 경영 메모 · 강사용 진행 가이드 ──
STAGE_H = CFG['STAGE_H'] or {}  # 단계 이름: (단계 시간, 그 단계 수업 수)

def class_time(P):
    h, n = STAGE_H.get(P['_stage'], (1.5, 1)); per = h / n * P.get('sessions', 1)
    lec = 0.6 if P['_kind'] == '이론' else 0.3
    return per, per * lec, per * (1 - lec)

def read_min(html):
    t = re.sub(r'<(script|style)[^>]*>.*?</\\1>', '', html, flags=re.S); t = re.sub(r'<details class="(fold|deep)[^"]*".*?</details>', '', t, flags=re.S)
    t = re.sub(r'<[^>]+>', '', t); n = len(re.sub(r'\\s+', '', t))
    return max(5, int(round(n / 450 / 5.0)) * 5)

def fmt_h(x):
    return ('%.1f' % x).rstrip('0').rstrip('.') + '시간'

def time_badge(P, rmin):
    per, lec, prac = class_time(P)
    return ('<p class="timebar"><button type="button" class="bt quickbt" aria-pressed="false">⚡ 핵심만 보기</button><span>📖 읽기 약 %d분</span><span>🎓 수업 약 %s</span><span>강의 %s · 실습 %s</span>'
            '<small>수업 시간은 추정값입니다 — %s 이론 챕터는 강의 60%%, 실습 챕터는 실습 70%%로 나눴습니다.</small></p>') % (rmin, fmt_h(per), fmt_h(lec), fmt_h(prac), CFG['HOURS_NOTE'])

def ceo_box(P, rel='../'):
    ks = P['kpis']; pref = [x for x in ks if re.search(r'→|vs|%|×', x[0])]
    k = (pref + [x for x in ks if x not in pref])[:2]
    return ('<div class="ceo"><p class="ceo-h">대표님께 — 투자 판단 메모</p><ul><li><b>효과를 재는 숫자</b> %s</li><li><b>현장에서 먼저 할 일</b> %s</li><li><b>망설여질 때</b> 파일럿 한 건으로 전후 숫자를 재고, <a href="%sindex.html#ceo">투자 회수 계산기</a>에 넣어 보세요.</li></ul></div>') % (
        ' · '.join('%s(%s)' % (a, b) for a, b in k), P['first3'][2], rel)

def guide_html(P):
    per, lec, prac = class_time(P); tot = int(round(per * 60)); st = P['steps']; n = len(st)
    duel, wrap = round(tot * .1), round(tot * .1); each = (tot - duel - wrap - round(tot * .1)) // max(1, n); body = each * n; intro = tot - duel - wrap - body
    rows = []
    for i, s in enumerate(st):
        fx = s.get('fx') or []
        show = []
        for it in fx:
            for k in ('fxflow', 'fxtrend', 'fxoee', 'fxtrain', 'fxsort', 'fxpareto', 'fxbars', 'aidemo', 'linesim'):
                if k in it: show.append((it[k].get('title') if isinstance(it[k], dict) and it[k].get('title') else '공정 라인 시뮬레이터'))
        if s.get('panel'): show.append(re.sub(r'^직접 해 보기 — ', '', s.get('panel_title', '직접 해 보기')))
        myth = next((t[2] for t in s.get('talk', []) if t[0] == 'robo'), '')
        q = s.get('quiz', [{}])[0].get('q', '') if s.get('quiz') else ''
        rows.append('<tr><td><b>%d. %s</b><br><small>%d분</small></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            i + 1, s['short'], each, re.sub(r'<[^>]+>', '', s.get('situation', ''))[:120], ' → '.join(E(x) for x in show) or '—', E(re.sub(r'<[^>]+>', '', myth)) or '—', E(q) or '—'))
    links = ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (E(u), t) for t, u, d in P.get('links', []))
    return ('<div class="guide"><p>이 챕터 수업 약 <b>%s</b>(약 %d분, 추정)을 기준으로 나눈 진행안입니다. 강의 시간표가 다르면 비율만 따르세요.</p>'
            '<div class="tbl"><table><thead><tr><th>순서</th><th>시간</th><th>하는 일</th></tr></thead><tbody>'
            '<tr><td>도입</td><td>%d분</td><td>질문 “%s”를 던지고, 3줄 요약으로 오늘의 목표를 말합니다.</td></tr>'
            '<tr><td>단계 %d개</td><td>%d분</td><td>아래 표 순서대로. 화면을 돌리기 <b>전에</b> 결과를 먼저 예측하게 하고, 돌린 뒤 예측과 비교합니다.</td></tr>'
            '<tr><td>팀 대항전</td><td>%d분</td><td>두 팀의 선택을 읽고 손을 들어 승자를 예측한 뒤 결과를 엽니다.</td></tr>'
            '<tr><td>정리</td><td>%d분</td><td>정리 표를 함께 읽고, 내 현장에 쓸 한 가지를 각자 적게 합니다.</td></tr></tbody></table></div>'
            '<div class="tbl"><table><thead><tr><th>단계</th><th>처음 던질 상황</th><th>보여 줄 화면</th><th>나올 오해(주판봇 대사)</th><th>확인 질문</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p><b>진행 팁</b> ① 움직이는 화면은 ▶ 전에 멈춘 상태에서 예측부터 ② “예시 출력” 화면은 같은 지시문을 실제 도구에 넣어 결과가 달라지는 것을 함께 보여 주기 ③ 숫자는 모두 교안 예시값이라고 먼저 밝히기</p>%s</div>') % (
        fmt_h(per), tot, intro, E(re.sub(r'<[^>]+>|[“”]', '', P['question'])), n, body, duel, wrap, ''.join(rows), ('<p><b>준비물</b></p><ul>%s</ul>' % links) if links else '')

CEO_SEC = CFG['CEO_SEC']; ROI_CFG = CFG['ROI_CFG']

def srclab_html(P):
    """원본 실습 — 교안·노션 원문 프롬프트와 데이터를 그대로 따라 하는 블록 (src/srclab.py 의 SRCLAB[num])"""
    blocks = P.get('srclab') or []
    if not blocks: return ''
    h = ['<section class="level srclab" id="src"><div class="wrap"><h2>원본 실습 — 교안 그대로 따라 하기</h2>'
         '<p class="sl-lead">강의에서 실제로 쓴 프롬프트·데이터·현장 사례를 손대지 않고 옮겼습니다. <b>복사</b> 버튼으로 프롬프트를 가져가 AI 채팅창에 그대로 붙여 넣어 보세요. 데이터는 모두 교육용 가상 데이터입니다.</p>']
    for k, b in enumerate(blocks):
        h.append('<article class="sl-card" id="src%d"><p class="sl-origin">%s</p><h3>%s</h3>' % (k + 1, b.get('origin', '교안 원문'), b['title']))
        if b.get('goal'): h.append('<p class="sl-goal">%s</p>' % b['goal'])
        if b.get('situation'): h.append('<div class="sl-sit"><b>상황</b>%s</div>' % b['situation'])
        if b.get('talk'): h.append('<div class="stalk">%s</div>' % ''.join(say(*t) for t in b['talk']))
        if b.get('steps'): h.append('<ol class="sl-steps">%s</ol>' % ''.join('<li>%s</li>' % x for x in b['steps']))
        if b.get('html'): h.append('<div class="sl-live">%s</div>' % b['html'])
        for pr in b.get('prompts', []):
            lab, txt = pr[0], pr[1]; note = pr[2] if len(pr) > 2 else ''
            h.append('<div class="pbox"><div class="pbh"><b>%s</b><button type="button" class="cpy" aria-label="프롬프트 복사">복사</button></div><pre>%s</pre>%s</div>' % (lab, E(txt), ('<p class="pn">%s</p>' % note) if note else ''))
        if b.get('watch'): h.append('<div class="sl-watch"><b>이렇게 흔들리면 이렇게</b><ul>%s</ul></div>' % ''.join('<li>%s</li>' % x for x in b['watch']))
        if b.get('lesson'): h.append('<p class="sl-lesson"><b>교안의 한 줄 —</b> %s</p>' % b['lesson'])
        if b.get('js'): h.append('<script>(function(){%s})();</script>' % b['js'])
        h.append('</article>')
    h.append('<script>(function(){document.querySelectorAll(".pbox .cpy").forEach(function(b){b.addEventListener("click",function(){var t=b.closest(".pbox").querySelector("pre").textContent;'
             'var done=function(){b.textContent="복사됨";setTimeout(function(){b.textContent="복사"},1500)};'
             'if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,function(){sel(t);done()})}else{sel(t);done()}});});'
             'function sel(t){var a=document.createElement("textarea");a.value=t;document.body.appendChild(a);a.select();try{document.execCommand("copy")}catch(e){}a.remove()}})();</script>')
    h.append('</div></section>')
    return '\n'.join(h)

def page_html(P, prev, nxt, fname):
    import widgets; widgets.expand(P)
    P['links'] = [l for l in P.get('links', []) if 'notion' not in l[1]]  # 노션 링크는 지금은 싣지 않음 (나중에 바로가기만)
    kg = build_kg(P); url = SITE + 'chapters/' + fname
    meta = {'title': P['title'] + ' — ' + P['subtitle'], 'series': SERIES, 'number': P['num'], 'creator': [{'name': AUTHOR + ' (' + AFFIL + ')', 'role': 'author'}],
            'contributor': [{'name': 'AI 보조 제작', 'role': 'assistant'}], 'date': TODAY, 'version': '1.0', 'language': ['ko'], 'license': LICENSE, 'url': url,
            'about': [n['id'] for n in kg['nodes'] if n['type'] == 'Concept'][:6], 'educationalLevel': CFG.get('LEVEL', '입문 (AI를 처음 배우는 재직자)'), 'learningResourceType': 'interactive explainer',
            'basedOn': [r['id'] for r in P['refs']], 'registry': 'data/KG_00_registry.json',
            'suggestedCitation': '%s (2026). %s — %s. %s 챕터 %d, v1.0. %s' % (AUTHOR, P['title'], P['subtitle'], SERIES, int(P['num']), url)}
    P['refs'] = [dict({k: v for k, v in r.items() if not (k == 'URL' and 'notion' in v)}) for r in P['refs']]
    refs = []
    for r in P['refs']:
        c = {k: v for k, v in r.items() if k in ('id', 'type', 'title', 'author', 'issued', 'publisher', 'URL', 'note')}
        c.setdefault('type', 'document'); c['lab'] = {'work': 'lab:work/' + r['id'], 'role': r.get('role', 'background'), 'supports': [], 'verified': {'title': True, 'authors': True, 'year': True}, 'checkedBy': '저자 자료 확인 ' + TODAY, 'note': r.get('note', '')}
        refs.append(c)
    B = []
    navs = [('top', '처음'), ('first', '3줄'), ('crew', '두 팀'), ('why', '왜')] + ([('src', '원본 실습')] if P.get('srclab') else []) + [(s['id'], '%d %s' % (i + 1, s['short'])) for i, s in enumerate(P['steps'])] + [('duel', '대항전'), ('summary', '정리'), ('more', '색인')]
    B.append(topnav(P, navs))
    B.append(stage3d(P['scene'], P['cover_alt'], P['hud'], '%s · %s' % (SERIES, P['chip']), P.get('cover_cast', (('fly', 'point'), ('sia', 'smile'), ('doc', 'front'), ('moa', 'cheer'), ('robo', 'coin'))),
                       ' data-title="%s" data-stage="%s" data-num="%s"' % (E(P['title']), P['_stage'], P['num'])))
    kp = ''.join('<div><b>%s</b><span>%s</span></div>' % kv for kv in P['kpis'])
    B.append('<main id="top"><header class="hero"><div class="wrap"><div class="kicker">%s</div><h1>%s<br><span style="font-size:.55em;color:#5b6874">%s</span></h1><p class="question">%s</p>%s%s@@TIME@@<section class="kpis" aria-label="이 챕터의 숫자 요약">%s</section><p style="font-size:13px;color:#5b6874">%s</p>@@CEO@@<div class="talk">%s</div>@@CREW@@</div></header>' % (
        P['kicker'], P['title'], P['subtitle'], P['question'], pxcover('cover_' + P['num'], P['title'] + ' 표지 그림. ' + P.get('px_alt', '흰 공장 연구실에서 연구실 캐릭터들이 이 챕터의 장면을 보여 주는 픽셀아트')), P['intro'], kp, P.get('kpi_note', ''), ''.join(say(*t) for t in P['hero_talk'])))
    f3 = P['first3']
    abbr = ''.join('<li><b>%s</b> — %s</li>' % a for a in P.get('abbr', []))
    B.append('<section class="level" id="first" style="padding-top:20px"><div class="wrap"><div class="first3"><h3>처음 오신 분께 — 이 챕터를 3줄로</h3><ol><li><b>무엇을</b> %s</li><li><b>왜 중요한가</b> %s</li><li><b>업무에서는</b> %s</li></ol>'
             '<span class="nocode">코드·수식을 몰라도 됩니다. 버튼을 누르고 숫자가 어떻게 바뀌는지만 보세요.</span>%s</div></div></section>' % (f3[0], f3[1], f3[2], ('<details><summary>이 챕터에 나오는 영어 약어 풀이</summary><ul>%s</ul></details>' % abbr) if abbr else ''))
    B.append('<section class="level" id="guide" style="padding-top:0"><div class="wrap">' + fold('강사용 진행 가이드', '수업 시간 배분 · 단계별 질문과 화면 · 준비물', guide_html(P)) + '</div></section>')
    notion = ''.join('<div class="notion"><span class="nb">↗</span><a href="%s" target="_blank" rel="noopener">%s</a><span>%s</span></div>' % (E(u), t, d) for t, u, d in P.get('links', []))
    B.append('<section class="level" id="crew"><div class="wrap"><details class="fold"><summary>오늘의 두 팀과 심판 · 이 페이지 쓰는 법<small>펼쳐 보기</small></summary><div class="in">%s<div class="steps"><div><b>밑줄 친 낱말</b>점선 밑줄을 누르거나 손가락으로 대면 뜻이 나옵니다.</div><div><b>직접 해 보기</b>버튼과 손잡이는 눌러도 아무것도 망가지지 않습니다.</div><div><b>진행 표시</b><span id="qprog">퀴즈 0/0</span> · 맨 위 초록 막대는 읽은 만큼 차오릅니다.</div></div></div></details>%s%s</div></section>' % (
        teams_html(), ('<div class="recap"><b>30초 복습 — </b>%s</div>' % P['recap']) if P.get('recap') else '', notion))
    why = ''.join('<div><span class="n">%d</span><b>%s</b>%s</div>' % (i + 1, a, b) for i, (a, b) in enumerate(P['why']))
    B.append('<section class="level" id="why"><div class="wrap"><h2>%s</h2><div class="steps">%s</div>%s%s</div></section>' % (P.get('why_title', '왜 이 챕터에 왔나'), why, P.get('bigpicture', ''), say(*P['why_say']) if P.get('why_say') else ''))
    B.append(srclab_html(P))
    IL = P.get('illus') or []
    for i, s in enumerate(P['steps']):
        B.append(step_html(P, i, s))
        if IL and i == 1: B.append('<div class="wrap">' + ILL.illus_html(IL[0], face) + '</div>')
    if len(IL) > 1: B.append('<div class="wrap">' + ILL.illus_html(IL[1], face, 1) + '</div>')
    for xs in P.get('extra_sections', []): B.append(xs)
    B.append(duel_html(P['duel']))
    B.append('<section class="level" id="summary"><div class="wrap"><h2>정리 — 한 장으로</h2>%s</div></section>' % P['summary'])
    B.append('<section class="level outro" id="outro"><div class="wrap"><h2>오늘의 마무리</h2><div class="talk">%s</div>%s</div></section>' % (''.join(say(*t) for t in P['outro']), P.get('next_note', '')))
    B.append('<section class="level" id="more"><div class="wrap"><details class="deep more"><summary><span class="dt">더 공부하고 싶은 분께 — 지식 색인 · 자료 꾸러미</span><span class="ds">이 챕터의 개념 지도와 내려받기 (몰라도 됩니다)</span></summary><div class="in">')
    B.append('<section class="kgx kgx-sec level" id="kg"><div class="kgx-wrap"><h2>지식 색인 — 이 챕터에서 찾아보기</h2><p class="kgx-sub">이 챕터에 나온 개념, 용어, 주장, 열린 질문을 한곳에 모았습니다. 검색하고, 항목을 눌러 관계를 보고, “본문”으로 돌아갑니다.</p><div id="kg-mount"></div></div></section>')
    B.append('<section class="kgx kgx-sec level" id="export"><div class="kgx-wrap"><h2>온톨로지·서지 꾸러미 — 이 챕터의 지식을 가져가기</h2><p class="kgx-sub">지식 색인을 출처와 함께 파일로 내려받습니다. Zotero(BibTeX·RIS), Protégé(Turtle), Neo4j·Gephi(CSV), 여러 페이지 합치기(kg.json)에 씁니다.</p><div id="export-mount"></div></div></section></div></details></div></section></main>')
    B.append(footer(P, prev, nxt))
    body = '\n'.join(B)
    body = body.replace('@@CREW@@', crewline(P.get('crew'))).replace('@@CEO@@', ceo_box(P) if CEO_SEC else '').replace('@@TIME@@', time_badge(P, read_min(body)))
    sp, exmap = collect_sprites(body, True)
    quiz = {s['id']: s['quiz'] for s in P['steps'] if s.get('quiz')}
    data_js = 'var SPRITE=%s;\nvar EXMAP=%s;\nvar QUIZ=%s;\nvar GL=%s;\n' % (esc_json(sp), esc_json(exmap), esc_json(quiz), esc_json({k: v[:3] for k, v in P.get('gloss', {}).items()}))
    d = P['duel']
    duel_js = 'var DUEL={el:"#duelbox",higherIsBetter:%s,drawMargin:%s,run:function(){%s},announce:function(r){%s},verdict:function(res,r){%s}};' % ('true' if d.get('higher', True) else 'false', d.get('margin', 0), d['run'], d['announce'], d['verdict'])
    doc = head('%s — %s · %s' % (P['title'], P['subtitle'], SERIES), P['desc'], meta['title'], url, '<meta name="citation_title" content="%s"><meta name="citation_author" content="%s"><meta name="dc.language" content="ko"><meta name="dc.rights" content="%s">' % (E(meta['title']), AUTHOR, LICENSE), og='cover_%s' % P['num'])
    doc += ('<body data-root="../"><div id="prog"></div><div id="tip" role="tooltip"></div>\n%s\n<script type="application/json" id="kg-raw">%s</script><script type="application/ld+json" id="kg-ld">%s</script>'
            '<script type="application/json" id="refs-csl">%s</script><script type="application/json" id="page-meta">%s</script>'
            '<script>%s%s\nvar PAGE={init:function(LAB){%s}};</script><script>%s</script><script>%s</script>%s</body></html>') % (
        body, esc_json(kg), esc_json(jsonld(kg, meta)), esc_json(refs), esc_json(meta), data_js, duel_js, P.get('js', ''), JS, KGX, stage_script('../'))
    return doc, kg

def slot_html(P, prev, nxt, fname, built):
    url = SITE + 'chapters/' + fname
    st = P['stage']
    rel_links = ''.join('<li><a href="%s">%s</a> — %s</li>' % (h, E(t), d) for t, h, d in P.get('related', []))
    body = (topnav(P, [('top', '처음'), ('plan', '계획'), ('prep', '미리 보기')]) +
            stage3d('slot', '%s 챕터 %s의 준비 중인 3D 작업대' % (st, P['num']), '<b>%s</b> · %s 단계 · 준비 중' % (E(P['title']), st), '%s · %s' % (SERIES, P['chip']), (('robo', 'smile'), ('doc', 'front'), ('x3', 'smile')),
                    ' data-title="%s" data-stage="%s" data-num="%s"' % (E(P['title']), st, P['num'])) +
            '<main id="top"><header class="hero"><div class="wrap"><div class="kicker">%s</div><h1>%s<br><span style="font-size:.55em;color:#5b6874">준비 중인 챕터 — 강의 자료가 올라오면 해설을 엽니다</span></h1>'
            '<div class="talk">%s%s</div>' + crewline(None, '이 챕터를 함께 준비하는 식구') + '</div></header><section class="level" id="plan"><div class="wrap"><div class="slotbox"><h2>이 챕터의 계획</h2>'
            '<div class="tbl"><table><tbody><tr><th>단계</th><td>%s</td></tr><tr><th>주제</th><td>%s</td></tr><tr><th>주요 내용</th><td>%s</td></tr><tr><th>구분</th><td>%s</td></tr></tbody></table></div>%s</div></div></section>'
            '<section class="level" id="prep"><div class="wrap"><h2>그동안 미리 보면 좋은 곳</h2><ul class="rel">%s%s</ul></div></section></main>') % (
        P['kicker'], E(P['title']), say('robo', 'smile', P['robo']), say('doc', 'front', P['doc']), st, E(P['title']), P['content'], P['kind_ko'], P.get('note', ''), rel_links, ('<li><a href="../practice/index.html">마지막 장 · 실전 연습장</a> — %s</li>' % CFG['PRACTICE_DESC']) if HAS_PRACTICE else '')
    body += footer(P, prev, nxt)
    sp, exmap = collect_sprites(body)
    return (head('%s · %s' % (P['title'], SERIES), P['desc'], P['title'], url, og='cover_index') +
            '<body data-root="../"><div id="prog"></div><div id="tip"></div>%s<script>var SPRITE=%s;var EXMAP=%s;</script><script>%s</script>%s</body></html>' % (body, esc_json(sp), esc_json(exmap), JS, stage_script('../')))

def index_html(chaps, IDX):
    names = [st for st in STAGE if any(c['stage'] == st for c in chaps)]
    floors = ''
    for fi, st in reversed(list(enumerate(names))):
        k, col = STAGE[st]
        L = [c for c in chaps if c['stage'] == st]
        rows = ''.join('<a class="fl %s" href="chapters/%s"><span class="no">%s</span><span class="ti"><b>%s</b><span>%s</span></span><span class="st">%s<small>%s</small></span></a>' % (
            'built' if c['built'] else 'slot', c['file'], c['label'], E(c['title']) + (' <em class="srcb">원본 실습 %d</em>' % len(c['srclab']) if c.get('srclab') else ''), E(c['content']), '해설 열림' if c['built'] else '준비 중', c['kind_ko']) for c in L)
        nb = sum(1 for c in L if c['built'])
        floors += ('<details class="floor %s" open><summary><span class="fno">%dF</span><span class="fnm"><b>%s</b> · 챕터 %s ~ %s <small>%s</small></span><span class="fct">%d개 중 %d개 열림</span></summary><div class="rooms">%s</div></details>') % (
            k, fi + 1, st, L[0]['label'], L[-1]['label'], IDX['stage_desc'].get(st, ''), len(L), nb, rows)
    grid = '<div class="tower"><div class="roof">%s · %d층 건물 안내도 — 층을 접고 펼 수 있습니다</div>%s<div class="base"></div></div>' % (E(SERIES), len(names), floors)
    if HAS_PRACTICE:
        grid += '<a class="chx built pracx" href="practice/index.html"><span class="hx">★</span><span class="ct"><b>마지막 장 · 실전 연습장</b><span>%s</span></span><span class="cm">연습 · 열림</span></a>' % CFG['PRACTICE_DESC']
    chaps_js = [{'num': c['label'], 'n': int(c['num']), 'title': c['title'], 'stage': c['stage'], 'built': c['built'], 'href': 'chapters/' + c['file'], 'kind': c['kind_ko']} for c in chaps]
    nch = len(chaps)
    body = IDX['body'].replace('{{CHAPTERS}}', grid).replace('{{CREW}}', crewline(IDX.get('crew'), '연구실 식구 아홉 명')).replace('{{TEAMS}}', teams_html()).replace('{{N}}', str(nch))
    SC = [c for c in chaps if c.get('srclab')]
    if SC:
        items = ''.join('<li><a href="chapters/%s"><b>%s</b> %s</a><ul>%s</ul></li>' % (c['file'], c['label'], E(c['title']), ''.join('<li>%s <small>— %s</small></li>' % (E(b['title']), E(b.get('origin', ''))) for b in c['srclab'])) for c in SC)
        nb = sum(len(c['srclab']) for c in SC)
        srcsec = ('<section class="level" id="srcmap"><div class="wrap"><h2>원본 실습 지도 — 교안 그대로 따라 하기</h2>%s'
                  '<p>%d개 챕터에 원본 실습 %d개가 있습니다. 각 챕터의 「원본 실습」 부분에는 교안의 실제 프롬프트 · 실습 데이터 · 사례가 그대로 들어 있고, 숫자는 브라우저가 교안 데이터로 다시 계산합니다.</p>'
                  '<details class="srcmap"><summary>챕터별 목록 펼치기</summary><ol class="srcl">%s</ol></details></div></section>') % (IDX.get('src_intro', ''), len(SC), nb, items)
        body = body.replace('<section class="level" id="chapters"', srcsec + '<section class="level" id="chapters"', 1)
    if CEO_SEC:
        body = body.replace('<section class="level" id="chapters"', CEO_SEC.replace('{{ROI}}', E(json.dumps(ROI_CFG, ensure_ascii=False))) + '<section class="level" id="chapters"', 1)
    cov = stage3d('hub', IDX['cover_alt'], '<b>%d챕터 건물</b> · %s — 방을 누르면 그 챕터로 갑니다' % (nch, ' · '.join(STAGE)), SERIES + ' · 연구실 지도',
                  (('fly', 'point'), ('sia', 'smile'), ('x1', 'smile'), ('doc', 'front'), ('x3', 'smile'), ('moa', 'cheer'), ('robo', 'coin')),
                  ' data-series="%s" data-practice="%d"' % (E(SERIES), 1 if HAS_PRACTICE else 0), '층마다 단계, 방마다 챕터인 건물 대시보드')
    links = [('#course', '강좌 안내')] + ([('#ceo', '대표님용')] if CEO_SEC else []) + ([('#srcmap', '원본 실습 지도')] if 'id="srcmap"' in body else []) + [('#chapters', '건물 안내도')] + ([('#check', '원자료 점검')] if 'id="check"' in body else []) + [('#teams', '두 팀'), ('#how', '공부하는 법')] + ([('practice/index.html', '실전 연습장')] if HAS_PRACTICE else []) + [(CFG['HUB_URL'], '↖ ' + CFG['HUB_TITLE'])]
    full = ('<nav class="top"><a class="brand" href="index.html"><span class="hex">AX</span>%s</a><div class="links">%s</div></nav>%s<main id="top"><div class="wrap" style="padding-top:14px">%s</div>%s</main>') % (
        SERIES, ''.join('<a href="%s">%s</a>' % (h, t) for h, t in links), cov, pxcover('cover_index', IDX.get('pxcover_alt', '연구실 지도 표지 그림'), ''), body)
    full += footer({'refs': [{k: v for k, v in r.items() if not (k == 'URL' and 'notion' in v)} for r in IDX['refs']], 'models': IDX['models']}, None, None, '')
    sp, exmap = collect_sprites(full)
    stj = {k: v[1] for k, v in STAGE.items()}
    return (head(SERIES + ' — ' + COURSE + ' 해설', IDX['desc'], SERIES, SITE) +
            '<body data-root="./"><div id="prog"></div><div id="tip"></div>%s<script>var SPRITE=%s;var EXMAP=%s;window.CHAPS=%s;window.STAGECOL=%s;</script><script>%s</script>%s</body></html>' % (full, esc_json(sp), esc_json(exmap), esc_json(chaps_js), esc_json(stj), JS, stage_script('./')))

def check(name, doc):
    text = re.sub(r'<script[^>]*>.*?</script>', ' ', doc, flags=re.S)
    text = re.sub(r'<style>.*?</style>', ' ', text, flags=re.S)
    bad = [w for w in BANNED if w in text]
    js_bad = [w for w in BANNED if w in ''.join(re.findall(r'var (?:QUIZ|GL|DUEL|PAGE)=.*?;\n', doc, flags=re.S))]
    if bad or js_bad:
        print('  !! 금지어', name, bad, js_bad); return False
    return True

def main():
    g = {}; exec(open(os.path.join(SRC, 'plan.py'), encoding='utf-8').read(), g); PLAN = g['PLAN']
    built = {}
    for f in sorted(glob.glob(os.path.join(SRC, 'ch*.py'))):
        g = {'say': say, 'face': face, 'E': E, 'json': json, '__file__': f}
        exec(open(f, encoding='utf-8').read(), g); P = g['PAGE']; built[P['num']] = P
    FX = {}; fxp = os.path.join(SRC, 'fx_data.py')
    if os.path.exists(fxp): exec(open(fxp, encoding='utf-8').read(), {'FX': FX, 'json': json, '__file__': fxp})
    for num, d in FX.items():
        for st in built.get(num, {}).get('steps', []):
            if st['id'] in d: st['fx'] = d[st['id']]
    SL = {}; slp = os.path.join(SRC, 'srclab.py')
    if os.path.exists(slp): exec(open(slp, encoding='utf-8').read(), {'SRCLAB': SL, 'json': json, 'E': E, '__file__': slp})
    for num, blocks in SL.items():
        if num in built: built[num]['srclab'] = blocks
    ILD = {}; ilp = os.path.join(SRC, 'illus.py')
    if os.path.exists(ilp): exec(open(ilp, encoding='utf-8').read(), {'ILLUS': ILD, 'Sc': ILL.Sc, '__file__': ilp})
    _pre = {'manufacturing': 'mf', 'management': 'mg', 'common': 'cm'}.get(os.path.basename(os.path.normpath(ROOT)), 'x')
    for num, sc in ILD.items():
        for k, one in enumerate(sc):
            key = 'il_%s_%s_%d' % (_pre, num, k)
            one['key'] = key
            if os.path.exists(os.path.join(ROOT, 'assets', 'img', 'illus', key + '.webp')): one['img'] = '../assets/img/illus/%s.webp' % key
        if num in built: built[num]['illus'] = sc
    chaps = []
    for row in PLAN:
        num, label, stage, title, content, kind, slug = row[:7]
        c = {'num': num, 'label': label, 'stage': stage, 'title': title, 'content': content, 'kind_ko': kind, 'slug': slug, 'built': num in built, 'srclab': (built.get(num) or {}).get('srclab') or []}
        c['file'] = 'ch%s_%s.html' % (num, slug)
        chaps.append(c)
    os.makedirs(os.path.join(ROOT, 'chapters'), exist_ok=True)
    for f in glob.glob(os.path.join(ROOT, 'chapters', '*.html')): os.remove(f)
    reg = {'version': '1.0', 'series': SERIES, 'updated': TODAY, 'domain': 'ax', 'ids': {}}; rep = []; ok = True
    rel = {c['num']: c for c in chaps}
    for i, c in enumerate(chaps):
        prev = (chaps[i - 1]['file'], '챕터 %s %s' % (chaps[i - 1]['label'], chaps[i - 1]['title'])) if i else None
        nxt = (chaps[i + 1]['file'], '챕터 %s %s' % (chaps[i + 1]['label'], chaps[i + 1]['title'])) if i + 1 < len(chaps) else None
        if c['built']:
            P = built[c['num']]; P.setdefault('id', SITE_KEY + '_ch' + P['num']); P.setdefault('chip', '챕터 %s · %s' % (c['label'], c['stage'])); P.setdefault('badge', c['label']); P['_stage'] = c['stage']; P['_kind'] = c['kind_ko']
            doc, kg = page_html(P, prev, nxt, c['file'])
            for n in kg['nodes']:
                if n['type'] in ('Concept', 'Term', 'Topic', 'Area', 'Method', 'Work'):
                    reg['ids'].setdefault(n['id'], {'ko': n['label']['ko'], 'en': n['label']['en'], 'type': n['type'], 'pages': []})
                    if P['id'] not in reg['ids'][n['id']]['pages']: reg['ids'][n['id']]['pages'].append(P['id'])
            nq = sum(len(s.get('quiz', [])) for s in P['steps']); nn = len(kg['nodes'])
        else:
            extra = next((r for r in PLAN if r[0] == c['num']), None)
            S = {'num': c['num'], 'badge': c['label'], 'title': c['title'], 'stage': c['stage'], 'content': c['content'], 'kind_ko': c['kind_ko'],
                 'chip': '챕터 %s · %s' % (c['label'], c['stage']), 'kicker': '챕터 %s · %s 단계 · %s' % (c['label'], c['stage'], c['kind_ko']),
                 'desc': '%s 챕터 %s「%s」 — %s (준비 중)' % (COURSE, c['label'], c['title'], c['content']),
                 'robo': extra[7] if len(extra) > 7 and extra[7] else (CFG['DEFAULT_ROBO'] or '여기는 강의 자료를 정리하는 중이야! 계획표부터 같이 보자.'),
                 'doc': extra[8] if len(extra) > 8 and extra[8] else (CFG['DEFAULT_DOC'] or '이 챕터는 강의 자료를 바탕으로 해설을 쓰는 중입니다. 아래 계획과 미리 볼 곳을 먼저 확인해 두세요.'),
                 'note': extra[9] if len(extra) > 9 else '',
                 'related': [('챕터 %s · %s' % (rel[r]['label'], rel[r]['title']), rel[r]['file'], '해설 열림') for r in (extra[10] if len(extra) > 10 else [x['num'] for x in chaps if x['built'] and x['num'] != c['num']][:2]) if r in rel],
                 'refs': [dict(id='plan', title='과정 계획표', by=AUTHOR)],
                 'models': ['이 챕터는 계획만 있습니다. 세부 내용은 강의 진행 중에 달라질 수 있습니다.']}
            doc = slot_html(S, prev, nxt, c['file'], built); nq = 0; nn = '-'
        open(os.path.join(ROOT, 'chapters', c['file']), 'w', encoding='utf-8').write(doc); ok &= check(c['file'], doc)
        rep.append('%s %-44s %6.0f KB  nodes %3s quiz %2d' % (c['label'], c['file'], len(doc.encode()) / 1024, nn, nq))
    IDX = {}; exec(open(os.path.join(SRC, 'index.py'), encoding='utf-8').read(), {'face': face, 'say': say, 'E': E, 'IDX': IDX, 'COURSE': COURSE})
    doc = index_html(chaps, IDX); open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(doc); ok &= check('index.html', doc)
    # 3D 무대 모듈 · three.js를 사이트 폴더로 복사 (GitHub Pages가 사이트 폴더만으로 동작하도록)
    shutil.copytree(os.path.join(HERE, 'assets_src'), os.path.join(ROOT, 'assets'), dirs_exist_ok=True)
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    json.dump(reg, open(os.path.join(ROOT, 'data', 'KG_00_registry.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    g = {'say': say, 'face': face, 'E': E, 'head': head, 'footer': footer, 'collect_sprites': collect_sprites, 'esc_json': esc_json, 'JS': JS, 'SERIES': SERIES, 'SITE': SITE, 'check': check, 'ROOT': ROOT,
         'stage3d': stage3d, 'stage_script': stage_script, 'chaps': chaps, 'pxcover': pxcover}
    if HAS_PRACTICE:
        exec(open(os.path.join(SRC, 'practice.py'), encoding='utf-8').read(), g); ok &= g.get('OK', True)
    print('\n'.join(rep))
    print('금지어 검사:', '통과' if ok else '실패')
    if not ok: sys.exit(1)

if __name__ == '__main__':
    main()
