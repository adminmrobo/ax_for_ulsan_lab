# 공용 직접 해 보기 위젯 — 챕터 파일에서 step['w'] = [위젯 설정, ...] 로 쓰면 panel HTML과 JS를 만들어 붙인다.
# 종류
#  cls : 항목마다 버튼을 눌러 이름표(labels) 중 하나 고르기. items=[(글, 정답 번호, 맞힌 뒤 꼬리표)]
#  ord : 순서 맞추기. items=[정답 순서 글...], shuf=[보여 줄 순서 번호...]
#  bld : 요소 켜기 → 아래 글이 자라기. head='맨 윗줄', parts=[(버튼 이름, 붙는 줄)]
#  calc: 슬라이더 → f(JS 함수 본문, 슬라이더 키를 변수로 받음)가 HTML을 돌려줌. W.bars([[이름,값],...]) 도움 함수
#  pick: 하나 고르기 → 고른 답의 풀이. opts=[(글, 풀이, 맞음 여부)]
#  html: 직접 쓴 HTML(h)과 JS(js)
# 모든 점수형 위젯(cls·ord·bld·pick)은 window.WS 에 [맞힌 수, 전체]를 등록한다. 대항전 기본 run 이 이 합계를 쓴다.
import json

def _j(x): return json.dumps(x, ensure_ascii=False)

def defaults(P):
    n = int(P['num'])
    P.setdefault('hud', '<b>챕터 %d</b> · %s — 끌어서 둘러보기' % (n, P['short']))
    P.setdefault('cover_alt', '흰 바닥의 3D 작업대. 챕터 %d 「%s」 장면.' % (n, P['title']))
    P.setdefault('desc', '챕터 %d 해설 — %s. %s' % (n, P['title'], P['subtitle']))
    P.setdefault('kicker', '챕터 %d · %s · %s' % (n, P.get('_stage', ''), P.get('_kind', '')))
    P.setdefault('models', ['예시 숫자와 대항전 점수는 설명용 값입니다.'])
    P.setdefault('crew', {'asst': '단계 1 발표', 'x1': '단계 1 질문', 'sia': '단계 2 발표', 'moa': '단계 3 발표', 'x2': '단계 3 질문', 'x3': '단계 4 먼저 눌러 보기'})
    if 'summary' not in P:
        rows = ''.join('<tr><td>%d %s</td><td>%s</td><td>%s</td></tr>' % (i + 1, s['short'], s.get('key', s['concept']), s.get('work', '')) for i, s in enumerate(P['steps']))
        P['summary'] = '<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>%s</tbody></table></div>' % rows + ('<p class="recap"><b>오해를 뒤집는 한 문장 —</b> %s</p>' % P['myth'] if P.get('myth') else '')
    if 'outro' not in P:
        o = P.get('close', {})
        P['outro'] = [('doc', 'verdict', o.get('doc', '오늘 배운 것을 내 업무 하나에 바로 써 보세요.')), ('robo', 'blush', o.get('robo', '처음 생각과 많이 달랐어.')), ('fly', 'coffee', o.get('fly', '숫자로 남겨 두면 다음에 설명하기 쉬워.')),
                      ('sia', 'proud', o.get('sia', '오늘 정리, 팀 폴더에 올렸어요.')), ('moa', 'cheer', o.get('moa', '내일 바로 써 볼래요!')), ('asst', 'proud', o.get('asst', '숫자 정리 끝!')),
                      ('x1', 'hint', o.get('x1', '단계 1이 제일 기억에 남아요.')), ('x2', 'hint', o.get('x2', '직접 눌러 보니 이해가 됐어요.')), ('x3', 'hint', o.get('x3', '다음 챕터도 기대돼요.'))]
    for s in P['steps']:
        s.setdefault('scenes', [])
        s.setdefault('sim', s.get('panel_title', '직접 해 보기'))
        s.setdefault('tag', s['concept'])

def expand(P):
    defaults(P)
    js, any_w = [], False
    for s in P['steps']:
        ws = s.get('w')
        if not ws: continue
        any_w = True
        parts = []
        for k, w in enumerate(ws):
            wid = '%s_%d' % (s['id'], k)
            t = w['t']
            title = ('<h4 style="margin:%s 0 4px">%s</h4>' % ('12px' if k else '0', w['title'])) if w.get('title') else ''
            if t == 'html':
                parts.append(title + w['h']); js.append(w.get('js', '')); continue
            if t == 'calc':
                sl = ''.join('<div class="w-row"><span class="sl">%s</span><input type="range" data-k="%s" min="%s" max="%s" step="%s" value="%s"><b data-v="%s"></b>%s</div>' % (lab, key, mn, mx, st, v, key, unit) for key, lab, mn, mx, st, v, unit in w['sl'])
                parts.append(title + '<div id="%s">%s<div class="w-out" data-o></div></div>' % (wid, sl))
                js.append('W.calc("%s",function(%s){%s});' % (wid, ','.join(x[0] for x in w['sl']), w['f']))
                continue
            parts.append(title + '<div id="%s"></div>' % wid)
            cfg = {k2: v for k2, v in w.items() if k2 not in ('t', 'title')}
            js.append('W.%s("%s",%s);' % (t, wid, _j(cfg)))
        s['panel'] = ''.join(parts) + s.get('panel', '')
        s.setdefault('panel_title', '직접 해 보기')
    if any_w:
        P['js'] = WLIB + '\n'.join(js) + '\n' + P.get('js', '')
        d = P['duel']
        if not d.get('run'):
            lo, hi, rb = d.get('base', 35), d.get('span', 58), d.get('robo', 40)
            d['run'] = 'var r=W.ratio();var fly=Math.round(%d+%d*r),robo=%d;return {fly:fly,robo:robo,flyTxt:fly+"점",roboTxt:robo+"점"};' % (lo, hi, rb)
        if not d.get('announce'):
            d['announce'] = 'return "%s "+r.fly+"점, %s "+r.robo+"점(설명용 값).";' % (d['fly_pick'], d['robo_pick'])
        if not d.get('verdict'):
            d['verdict'] = 'return res==="F"?"초파리팀 승. %s":res==="D"?"무승부. 위 단계의 직접 해 보기를 더 진행해 보세요.":"주판봇팀 승. 위 단계의 직접 해 보기를 아직 덜 했네요.";' % d.get('win', '')

WLIB = r'''
var W=(function(){var $=LAB.$,$$=LAB.$$;window.WS=window.WS||{};
function fmt(n,d){return (d?(+n).toFixed(d):Math.round(n).toLocaleString('ko-KR'));}
function rowBtn(txt,st,lbl,good,tag){return '<div class="w-row"><span style="flex:1">'+txt+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+st.i+'">'+lbl+'</button>'+(good&&tag?'<span class="tag">'+tag+'</span>':'')+'</div>';}
function cls(id,c){var v=c.items.map(function(){return -1;}),el=$('#'+id),n=c.labels.length;
 function r(){var ok=0;el.innerHTML=c.items.map(function(it,i){var st=v[i],g=st<0?null:st===it[1];if(g)ok++;return rowBtn(it[0],{i:i},st<0?(c.ask||'고르기'):c.labels[st],g,it[2]);}).join('')+'<div class="w-out">맞게 고른 것 <b class="big">'+ok+'/'+c.items.length+'</b>'+(ok===c.items.length&&c.done?' — '+c.done:'')+'</div>';
  $$('#'+id+' .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;v[i]=(v[i]+1)%n;r();};});}
 WS[id]=function(){var k=0;v.forEach(function(x,i){if(x===c.items[i][1])k++;});return [k,c.items.length];};r();}
function ord(id,c){var pk=[],wr=-1,el=$('#'+id),sh=c.shuf||c.items.map(function(_,i){return i;}).reverse();
 function r(){el.innerHTML='<div class="chipset">'+sh.map(function(k){var d=pk.indexOf(k)>=0;return '<button type="button" class="bt'+(d?' good':k===wr?' badc':'')+'" data-k="'+k+'"'+(d?' disabled':'')+'>'+c.items[k]+'</button>';}).join('')+'<button type="button" class="bt" data-r="1">다시</button></div><div class="promptbox" style="margin-top:6px">'+(pk.length?pk.map(function(k,i){return (i+1)+'. '+c.items[k];}).join('<br>'):(c.hint||'첫 번째부터 순서대로 누르세요.'))+'</div><div class="w-out">맞게 놓은 것 <b class="big">'+pk.length+'/'+c.items.length+'</b>'+(pk.length===c.items.length&&c.done?' — '+c.done:wr>=0?' · 그것은 아직 차례가 아닙니다.':'')+'</div>';
  $$('#'+id+' .bt[data-k]').forEach(function(b){b.onclick=function(){var k=+b.dataset.k;if(k===pk.length){pk.push(k);wr=-1;}else wr=k;r();};});$('#'+id+' .bt[data-r]').onclick=function(){pk=[];wr=-1;r();};}
 WS[id]=function(){return [pk.length,c.items.length];};r();}
function bld(id,c){var on=c.parts.map(function(_,i){return c.on&&c.on.indexOf(i)>=0?1:0;}),el=$('#'+id);
 function r(){var n=on.reduce(function(a,b){return a+b;},0);el.innerHTML='<div class="chipset">'+c.parts.map(function(p,i){return '<button type="button" class="bt'+(on[i]?' good':'')+'" data-i="'+i+'">'+(on[i]?'✓ ':'')+p[0]+'</button>';}).join('')+'</div><div class="promptbox" style="margin-top:8px;white-space:pre-line"></div><div class="w-out">켠 요소 <b class="big">'+n+'/'+c.parts.length+'</b>'+(n===c.parts.length&&c.done?' — '+c.done:'')+'</div>';
  el.querySelector('.promptbox').textContent=(c.head||'')+(n?'\n'+c.parts.filter(function(_,i){return on[i];}).map(function(p){return p[1];}).join('\n'):'\n(요소를 켜세요)');
  $$('#'+id+' .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;on[i]=on[i]?0:1;r();};});}
 WS[id]=function(){return [on.reduce(function(a,b){return a+b;},0),c.parts.length];};r();}
function pick(id,c){var sel=-1,el=$('#'+id);
 function r(){el.innerHTML=(c.q?'<p style="margin:0 0 6px">'+c.q+'</p>':'')+'<div class="chipset">'+c.opts.map(function(o,i){return '<button type="button" class="bt'+(sel===i?(o[2]?' good':' badc'):'')+'" data-i="'+i+'">'+o[0]+'</button>';}).join('')+'</div><div class="w-out">'+(sel<0?'하나를 골라 보세요.':(c.opts[sel][2]?'<b>좋은 선택</b> — ':'<b>다시 생각해 보기</b> — ')+c.opts[sel][1])+'</div>';
  $$('#'+id+' .bt').forEach(function(b){b.onclick=function(){sel=+b.dataset.i;r();};});}
 WS[id]=function(){return [sel>=0&&c.opts[sel][2]?1:0,1];};r();}
function calc(id,f){var root=$('#'+id),ins=[].slice.call(root.querySelectorAll('input[data-k]'));
 function r(){var a=ins.map(function(x){var v=+x.value;root.querySelector('[data-v="'+x.dataset.k+'"]').textContent=v.toLocaleString('ko-KR');return v;});root.querySelector('[data-o]').innerHTML=f.apply(null,a);}
 ins.forEach(function(x){x.oninput=r;});r();}
function bars(rows,unit,hi){var mx=Math.max.apply(null,rows.map(function(x){return Math.abs(x[1]);}))||1;return rows.map(function(x,i){return '<div class="w-row"><span style="width:110px;font-size:14px">'+x[0]+'</span><div style="flex:1;background:#eef2f6;border-radius:6px;height:18px"><div style="width:'+Math.max(1,Math.abs(x[1])/mx*100)+'%;height:18px;background:'+(x[2]||((hi===i)?'#c2410c':'#0f766e'))+';border-radius:6px"></div></div><b style="min-width:64px;font-size:13px;text-align:right">'+(typeof x[1]==='number'?fmt(x[1],x[1]%1?1:0):x[1])+(unit||'')+'</b></div>';}).join('');}
function ratio(){var g=0,t=0;Object.keys(WS).forEach(function(k){var s=WS[k]();g+=s[0];t+=s[1];});return t?g/t:0;}
return {cls:cls,ord:ord,bld:bld,pick:pick,calc:calc,bars:bars,fmt:fmt,ratio:ratio};})();
'''
