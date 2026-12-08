#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""울산 AX 연구소 — 저장소 맨 위 index.html(세 연구실 바로가기)을 만듭니다.
   각 사이트의 src/site.py · src/plan.py에서 이름과 챕터 수를 읽습니다.  사용: python3 engine/hub.py"""
import os, base64, html, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); E = html.escape
SITES = [  # (폴더, 한글 이름, 아이콘 글자, 색, 한 줄 설명)
    ('common', '공통과정', '공통', '#1e55c8', '디지털 전환과 생성형 AI의 기초 — 모든 과정이 함께 듣는 출발점'),
    ('management', '경영지원', '경영', '#0b7a86', '기획 · 인사 · 회계 · 영업 등 경영지원 업무를 AI로 바꾸는 과정'),
    ('manufacturing', '제조업', '제조', '#a35c00', '공정 · 품질 · 설비 등 제조 현장의 일을 AI로 바꾸는 과정'),
]
def spr(who, e):
    p = os.path.join(HERE, 'sprites', who, '%s_%s.webp' % (who, e))
    return 'data:image/webp;base64,' + base64.b64encode(open(p, 'rb').read()).decode() if os.path.exists(p) else ''
def info(key):
    src = os.path.join(ROOT, key, 'src'); d = {}
    try: exec(open(os.path.join(src, 'site.py'), encoding='utf-8').read(), d)
    except FileNotFoundError: pass
    g = {}
    try: exec(open(os.path.join(src, 'plan.py'), encoding='utf-8').read(), g)
    except FileNotFoundError: pass
    built = len([f for f in os.listdir(src) if f.startswith('ch') and f.endswith('.py')]) if os.path.isdir(src) else 0
    return d.get('SERIES', ''), d.get('COURSE', ''), len(g.get('PLAN', [])), built, d.get('NOTION', ''), os.path.exists(os.path.join(ROOT, key, 'index.html'))
cards = ''; S3 = []
for key, ko, ic, col, line in SITES:
    series, course, n, built, notion, live = info(key)
    meta = ('%d챕터 · 해설 %d개 열림' % (n, built)) if n else '준비 중'
    S3.append({'key': key, 'ko': ko, 'col': col, 'n': n, 'built': built, 'line': line, 'href': key + '/index.html?view=3d'})
    cards += ('<a class="site" href="%s/index.html" style="--c:%s"><span class="ic">%s</span><span class="tx"><b>%s</b><small>%s</small><span class="ln">%s</span>'
              '<span class="mt">%s%s</span></span><span class="go">들어가기 →</span></a>') % (
        key, col, ic, ko, E(course or series or '준비 중'), E(line), meta, '' if live else ' · 준비 중')
CREW = [('doc', '박사', '심판 · 선생님', 'j'), ('asst', '조수 하루', '눈높이 질문 · 발표', 'r'), ('fly', '초파리 연구원', '초파리팀 조장', 'f'), ('sia', '인턴 시아', '정리 담당', 'f'), ('x1', 'X1', '짧은 질문', 'f'),
        ('x2', 'X2', '숫자 확인', 'f'), ('robo', '주판봇', '주판봇팀 조장', 'r'), ('moa', '인턴 모아', '기록 · 응원', 'r'), ('x3', 'X3', '먼저 눌러 보기', 'r')]
def spr1(who):
    d = os.path.join(HERE, 'sprites', who); fs = sorted(os.listdir(d)); f = next((x for x in fs if x.endswith('_e13.webp')), fs[0])
    return 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(d, f), 'rb').read()).decode()
crew = '<section class="crewline"><h4>연구실 식구 아홉 명 <small>세 연구실의 모든 챕터에 함께 나옵니다</small></h4><ul>%s</ul></section>' % ''.join(
    '<li class="cw-%s"><img src="%s" width="56" height="56" alt=""><b>%s</b><span>%s</span></li>' % (t, spr1(w), n, r) for w, n, r, t in CREW)
talk = ''.join('<div class="say"><img src="%s" width="52" height="52" alt=""><p><b>%s</b> %s</p></div>' % (spr(w, e), n, t) for w, e, n, t in [
    ('doc', 'e08', '박사', '세 연구실은 같은 방식으로 만들었습니다. <b>공통과정</b>에서 생성형 AI의 기초를 잡고, 내 일에 맞는 <b>경영지원</b> 또는 <b>제조업</b> 연구실로 넘어가세요.'),
    ('robo', 'e13', '주판봇', '세 곳 다 한 번에 들어가 보면 안 돼?'),
    ('fly', 'e10', '초파리 연구원', '돼. 그래도 순서는 공통과정부터가 덜 헤매.')])
doc = '''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>울산 AX 연구소 — 공통과정 · 경영지원 · 제조업</title>
<meta name="description" content="울산 AX 전문강사 양성 과정의 세 해설 연구실 — 공통과정, 경영지원, 제조업으로 바로 가기.">
<meta property="og:title" content="울산 AX 연구소"><meta property="og:type" content="website"><meta property="og:url" content="https://adminmrobo.github.io/ax_for_ulsan_lab/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{--rule:#d5dbe2;--text:#16212b;--muted:#5b6874}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--text);font-family:"IBM Plex Sans KR",system-ui,sans-serif;font-size:16px;line-height:1.75;overflow-x:hidden}
nav{position:sticky;top:0;z-index:5;height:54px;display:flex;align-items:center;gap:10px;padding:0 clamp(12px,3vw,26px);background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--rule);font-weight:700}
.hex{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:8px;background:#16212b;color:#fff;font-size:12px}
.wrap{max-width:1040px;margin:0 auto;padding:0 clamp(14px,4vw,28px)}
header{padding:42px 0 18px;background:linear-gradient(180deg,#eef3f8,#fff)}
.kicker{font-size:14px;color:var(--muted);letter-spacing:.02em}
h1{font-size:clamp(28px,5vw,44px);line-height:1.25;margin:6px 0 10px}
.q{font-size:18px;border-left:4px solid #f1b646;padding:4px 0 4px 12px;margin:14px 0}
.sites{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:26px 0}
.site{display:flex;flex-direction:column;gap:10px;padding:20px;border:2px solid var(--c);border-radius:18px;text-decoration:none;color:inherit;background:#fff;transition:transform .15s,box-shadow .15s}
.site:hover,.site:focus-visible{transform:translateY(-3px);box-shadow:0 10px 26px rgba(22,33,43,.12)}
.ic{display:grid;place-items:center;width:64px;height:64px;border-radius:16px;background:var(--c);color:#fff;font-weight:700;font-size:20px}
.tx{display:flex;flex-direction:column;gap:4px}.tx b{font-size:24px}.tx small{color:var(--muted);font-size:14px}
.ln{font-size:15px}.mt{font-size:13px;color:var(--c);font-weight:700}
.go{margin-top:auto;font-weight:700;color:var(--c)}
.say{display:flex;gap:10px;align-items:flex-start;margin:10px 0}.say img{border-radius:12px;background:#f6f8fa;border:1px solid var(--rule);flex:none}
.say p{margin:0;background:#f6f8fa;border:1px solid var(--rule);border-radius:12px;padding:8px 12px}
.flow{display:flex;gap:8px;flex-wrap:wrap;align-items:center;font-size:14px;color:var(--muted);margin:6px 0 30px}
.flow span{padding:3px 10px;border-radius:999px;border:1px solid var(--rule);background:#fff;color:var(--text)}
.viewbar{border-bottom:1px solid var(--rule);background:#f9fbfc}.viewbar .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding-top:8px;padding-bottom:8px}
.vb-l{font-size:13px;color:var(--muted);font-weight:700}.vbt{border:1px solid var(--rule);background:#fff;border-radius:999px;padding:6px 14px;font-size:14px;cursor:pointer;color:var(--text);min-height:36px;font-family:inherit}
.vbt.on{background:#16212b;color:#fff;border-color:#16212b}.vb-h{font-size:13px;color:var(--muted)}
.cover3d[hidden]{display:none!important}.cover3d{scroll-margin-top:60px;padding:14px 0 6px;background:linear-gradient(180deg,#eef3f8,#fff)}
.stage{position:relative;height:min(68vh,560px);border-radius:16px;overflow:hidden;border:1px solid var(--rule);background:linear-gradient(180deg,#eef3f8,#fff);touch-action:none}
.stage canvas{display:block;width:100%%;height:100%%}.stage .hud{position:absolute;left:12px;top:10px;background:rgba(255,255,255,.95);border:1px solid var(--rule);border-radius:10px;padding:4px 10px;font-size:14px}
.stage .hud2{position:absolute;right:10px;top:10px}.stage .tip3d{position:absolute;pointer-events:none;background:rgba(255,255,255,.97);color:var(--text);border:1px solid #0b7a86;border-radius:8px;padding:6px 10px;font-size:13px;line-height:1.5;display:none;max-width:240px;z-index:3}.hint3d{font-size:13px;color:var(--muted);margin:6px 0}
#tip{position:fixed;z-index:50;pointer-events:none;background:#16212b;color:#fff;font-size:13px;line-height:1.5;padding:6px 10px;border-radius:8px;display:none;max-width:260px}
.crewline{margin:18px 0 4px;border:1px solid var(--rule);border-radius:14px;background:linear-gradient(180deg,#fff,#f6f8fa);padding:10px 12px}
.crewline h4{margin:0 0 8px;font-size:15px}.crewline h4 small{font-weight:400;color:var(--muted);font-size:13px;margin-left:6px}
.crewline ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:6px}
.crewline li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:2px;padding:6px 2px;border-radius:10px;background:#fff;border:1px solid #e6ebef;line-height:1.3}
.crewline li img{border-radius:50%%;background:#f6f8fa}.crewline li b{font-size:13px}.crewline li span{font-size:11.5px;color:var(--muted)}
.crewline li.cw-f{border-top:3px solid #c93030}.crewline li.cw-r{border-top:3px solid #0b7a86}.crewline li.cw-j{border-top:3px solid #7a3fd6}
@media (max-width:760px){.crewline ul{grid-template-columns:repeat(3,minmax(0,1fr))}}
footer{border-top:1px solid var(--rule);padding:18px 0 34px;font-size:14px;color:var(--muted)}footer a{color:inherit}
@media (max-width:820px){.sites{grid-template-columns:1fr}.site{flex-direction:row;flex-wrap:wrap;align-items:center}.tx{flex:1 1 200px}.go{margin-top:0;width:100%%}}
</style></head>
<body>
<nav><span class="hex">AX</span>울산 AX 연구소</nav>
<div class="viewbar" role="group" aria-label="보기 방식"><div class="wrap"><span class="vb-l">보기</span><button type="button" class="vbt on" data-v="read" aria-pressed="true">📖 읽기 화면</button><button type="button" class="vbt" data-v="3d" aria-pressed="false">🏭 3D 대시보드</button><span class="vb-h">울산 공장단지 — 건물 하나가 연구실 하나</span></div></div>
<header class="cover3d" id="cover" hidden><div class="wrap"><div class="stage" id="stage" data-scene="complex"><canvas aria-label="울산 공장단지 3D 지도. 가운데 교육관(공통과정), 왼쪽 사무동(경영지원), 오른쪽 공장동(제조업)이 있고 광장에 연구실 식구 아홉 명이 서 있다."></canvas><div class="hud"><b>울산 공장단지</b> · 건물을 누르면 그 연구실의 3D 건물로 갑니다</div><div class="hud2" id="hud2"></div></div><p class="hint3d">끌어서 돌리기 · 두 손가락이나 휠로 확대 · 건물에 손을 대면 설명</p></div></header>
<div id="tip" role="tooltip"></div>
<header><div class="wrap">
<div class="kicker">현장형 AX 전문강사 양성 과정 · 해설 연구실 모음</div>
<h1>울산 AX 연구소</h1>
<p class="q">“내 일을 AI로 바꾸고, 그 방법을 동료에게 가르칠 수 있을까?”</p>
<p>세 과정의 해설 연구실을 한곳에 모았습니다. 강의 · 실습 · 움직이는 대시보드가 모두 이 페이지들 안에 있습니다. 들어갈 연구실을 고르세요. 위의 <b>🏭 3D 대시보드</b>를 누르면 세 연구실을 울산 공장단지의 건물로 둘러볼 수 있습니다.</p>
</div></header>
<main class="wrap">
<div class="sites">%s</div>
<div class="flow">권하는 순서 <span>① 공통과정</span>→<span>② 경영지원 또는 제조업</span></div>
%s
%s
</main>
<footer><div class="wrap">글 · 안상선 (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html" target="_blank" rel="noopener">소개</a>) · (주)M-Robo 대표 · <a href="https://ahnboat.xyz" target="_blank" rel="noopener">ahnboat.xyz</a> · 라이선스 CC BY-NC 4.0 · <a href="https://github.com/adminmrobo/ax_for_ulsan_lab">저장소</a><br>기준 형식: <a href="https://adminmrobo.github.io/ax_for_product_lab/">제조 AX 연구실</a> · 캐릭터 그림: 연구실 캐릭터 팩(저작권자 허락 없이 재사용 불가)</div></footer>
<script>window.SITES3D=%s;</script>
<script type="importmap">{"imports":{"three":"./common/assets/vendor/three/three.module.min.js","three/addons/":"./common/assets/vendor/three/addons/"}}</script>
<script type="module">import {mount} from "./common/assets/sf3d.js";import {scenes} from "./common/assets/scenes.js";
var cov=document.getElementById("cover"),bts=document.querySelectorAll(".viewbar .vbt"),done=false;
function m3(){if(done)return;done=true;var st=document.getElementById("stage"),s=scenes.complex;mount(st,function(api){return s.build(api,st);},s.opts||{}).then(function(a){if(a)st.classList.add("ready");}).catch(function(e){console.warn("3d",e);});}
function setv(v,sc){cov.hidden=v!=="3d";bts.forEach(function(b){var on=b.dataset.v===v;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on);});if(v==="3d"){m3();if(sc)cov.scrollIntoView({behavior:"smooth"});}}
bts.forEach(function(b){b.onclick=function(){setv(b.dataset.v,true);};});if(/[?&]view=3d/.test(location.search)||location.hash==="#3d")setv("3d",false);</script>
</body></html>''' % (cards, crew, talk, json.dumps(S3, ensure_ascii=False))
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(doc)
# 아직 src가 없는 사이트는 자리 페이지만 둡니다 (링크가 404가 되지 않도록)
for key, ko, ic, col, line in SITES:
    if os.path.isdir(os.path.join(ROOT, key, 'src')): continue
    os.makedirs(os.path.join(ROOT, key), exist_ok=True)
    stub = doc.split('<body>')[0].replace('<title>울산 AX 연구소 — 공통과정 · 경영지원 · 제조업</title>', '<title>%s AX 연구실 — 울산 AX 연구소</title>' % ko)
    stub += ('<body><nav><a class="hex" href="../index.html" style="text-decoration:none">AX</a>%s AX 연구실</nav><header><div class="wrap"><div class="kicker">울산 AX 연구소</div><h1>%s AX 연구실</h1>'
             '<p class="q">%s</p><p>공통과정 연구실과 같은 형식의 건물 안내도와 해설이 이 자리에 열립니다.</p><p><a href="../index.html">← 울산 AX 연구소로 돌아가기</a> · <a href="../common/index.html">공통과정 연구실 먼저 보기</a></p></div></header></body></html>') % (ko, ko, E(line))
    open(os.path.join(ROOT, key, 'index.html'), 'w', encoding='utf-8').write(stub)
print('index.html', len(doc.encode()) // 1024, 'KB')
