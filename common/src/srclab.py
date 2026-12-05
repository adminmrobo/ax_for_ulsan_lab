# 공통과정 — 원본 실습 블록 (사전교육 교안 MODULE 01-01 ~ 02-03 PDF의 실제 프롬프트 예시)
# 원칙: 교안의 Bad/Good 프롬프트, 계산 예시, 카페 창업 사례를 그대로 옮기고, 수치는 브라우저가 다시 계산한다.
def J(x): return json.dumps(x, ensure_ascii=False)
S = SRCLAB

# ───────────────────────── 01 — 다음 낱말 고르기 · 변수 선언 vs 맥락 제공
S['01'] = [
dict(origin='공통 교안 MODULE 01-01 「쉬운 비유로 생성형 AI의 원리를 이해하고, 프롬프트 엔지니어링을 파이썬 코딩과 비교하여 마스터하기」', title='「사과는 맛있는」 다음에 올 낱말 — 그리고 파이썬 변수와 프롬프트 맥락',
 goal='교안의 첫 그림은 한 줄입니다. 사용자가 「사과는 맛있는」을 넣으면 AI는 문맥(음식, 과일, 긍정)을 보고 다음 낱말 후보에 확률을 매깁니다. 과일 45% · 음식 30% · 간식 10%(교안 예시값). 하나를 고르면 그 낱말을 붙여 다시 다음 낱말을 고릅니다. 한 번에 전체 문장을 만드는 것이 아니라 <b>한 낱말씩 꼬리에 꼬리를 물며</b> 만듭니다.',
 html='<div class="row"><button class="sb" type="button" id="t1b">다음 낱말 고르기</button><button class="sb" type="button" id="t1r">처음부터</button></div><div class="out" id="t1o"></div>'
  '<p style="margin-top:10px"><b>파이썬 변수 선언 vs 프롬프트 맥락 제공</b> — 값을 바꾸면 두 쪽이 함께 바뀝니다.</p><div class="row"><label>target <input id="t1x" value="20대 여성" style="width:7em"></label><label>product <input id="t1y" value="친환경 화장품" style="width:8em"></label><label>platform <input id="t1z" value="Instagram" style="width:7em"></label></div><pre class="ascii" id="t1p" style="white-space:pre-wrap"></pre>',
 js=r'''var C={'사과는 맛있는':[['과일',45],['음식',30],['간식',10],['것',15]],'과일':[['이다',50],['입니다',35],['이에요',15]],'음식':[['이다',60],['입니다',40]],'간식':[['이다',55],['이에요',45]],'것':[['같다',60],['이다',40]]},s=['사과는 맛있는'],last='사과는 맛있는';
function pick(){var c=C[last];if(!c){document.getElementById('t1o').innerHTML+='<br>문장이 끝났습니다.';return}var r=Math.random()*100,a=0,ch=c[c.length-1][0];for(var i=0;i<c.length;i++){a+=c[i][1];if(r<a){ch=c[i][0];break}}
document.getElementById('t1o').innerHTML='후보: '+c.map(function(x){return x[0]+' '+x[1]+'%'}).join(' · ')+'<br>고른 낱말: <b>'+ch+'</b> → 「'+s.concat([ch]).join(' ')+'」';s.push(ch);last=ch}
document.getElementById('t1b').onclick=pick;document.getElementById('t1r').onclick=function(){s=['사과는 맛있는'];last=s[0];document.getElementById('t1o').textContent='「사과는 맛있는」 — 버튼을 눌러 보세요. 같은 문장도 누를 때마다 다르게 이어질 수 있습니다(확률로 고르기 때문).'};document.getElementById('t1r').click();
function v(){var g=function(i){return document.getElementById(i).value};document.getElementById('t1p').textContent='# Python: 값을 명시적으로 고정\ntarget = "'+g('t1x')+'"\nproduct = "'+g('t1y')+'"\nplatform = "'+g('t1z')+'"\n\n# Prompt: 배경 정보로 숨은 변수까지 설정\n"우리는 '+g('t1x')+'을(를) 주요 타겟으로 하는 '+g('t1y')+' 브랜드입니다. '+g('t1z')+'에 올릴 마케팅 전략을 수립해주세요. 브랜드 핵심 가치는 지속가능성입니다."'}['t1x','t1y','t1z'].forEach(function(i){document.getElementById(i).oninput=v});v();''',
 lesson='AI는 다음 낱말을 확률로 고르는 기계다. 그래서 같은 질문에도 답이 달라지고, 맥락을 많이 줄수록 확률이 원하는 쪽으로 기운다.'),
]

# ───────────────────────── 02 — 토큰화 · 임베딩
S['02'] = [
dict(origin='공통 교안 MODULE 01-02 「생성형 AI가 사람의 언어를 이해하는 과정 — NLP 기초」', title='「나는 고양이를 좋아해」를 조각내고, 「행복」과 「기쁨」의 거리를 잰다',
 goal='교안의 두 예시를 그대로 움직여 봅니다. ① 영어 「I love cats」는 띄어쓰기로 잘라도 되지만, 한국어 「나는 고양이를 좋아해」는 조사와 어미가 붙어 있어 <b>형태소</b>로 더 잘게 잘라야 뜻이 보입니다. ② 단어는 숫자 묶음(벡터)이 됩니다. 교안의 예시 벡터 행복 [0.2, 0.8] · 기쁨 [0.3, 0.7] · 슬픔 [−0.2, −0.6]으로 가까움을 계산해 봅니다.',
 html='<div class="row"><label style="flex:1 1 100%">문장 <input id="z2" value="나는 고양이를 좋아해" style="width:70%"></label></div><div class="out" id="z2o"></div><p><b>단어 벡터 가까움</b> (코사인 유사도, 1에 가까울수록 비슷)</p><div class="row"><select id="z2a"><option>행복</option><option>기쁨</option><option>슬픔</option></select><select id="z2b"><option>행복</option><option selected>기쁨</option><option>슬픔</option></select><b id="z2c"></b></div>',
 js=r'''var M={'나는 고양이를 좋아해':['나','는','고양이','를','좋아하','아'],'오늘 날씨가 너무 좋아서 산책을 했어요':['오늘','날씨','가','너무','좋','아서','산책','을','했','어요']};function t(){var s=document.getElementById('z2').value.trim();document.getElementById('z2o').innerHTML='띄어쓰기로 자르기: ['+s.split(/\s+/).map(function(x){return '"'+x+'"'}).join(', ')+']'+(M[s]?'<br>형태소로 자르기(교안 예시): ['+M[s].map(function(x){return '"'+x+'"'}).join(', ')+']':'<br>교안 예시 문장(「오늘 날씨가 너무 좋아서 산책을 했어요」)을 넣으면 형태소 결과도 보입니다.')}document.getElementById('z2').oninput=t;t();
var V={'행복':[0.2,0.8],'기쁨':[0.3,0.7],'슬픔':[-0.2,-0.6]};function c(){var a=V[document.getElementById('z2a').value],b=V[document.getElementById('z2b').value],d=a[0]*b[0]+a[1]*b[1],n=Math.hypot(a[0],a[1])*Math.hypot(b[0],b[1]);document.getElementById('z2c').textContent=' = '+(d/n).toFixed(3)}document.getElementById('z2a').onchange=c;document.getElementById('z2b').onchange=c;c();''',
 lesson='글자가 조각(토큰)이 되고, 조각이 숫자(벡터)가 되고, 숫자 사이의 거리가 뜻의 가까움이 된다.'),
]

# ───────────────────────── 03 — Bad/Good 프롬프트 다섯 쌍
_P3 = [['광합성', '광합성에 대해 알려줘.', '고등학교 2학년 생물 수업을 위해 광합성 과정을 5단계로 나누어 각 단계별로 2-3문장으로 설명해줘. 전문 용어는 괄호 안에 풀이도 함께 제공해줘.', '대상 · 분량 · 구조 · 용어 풀이'],
 ['시간 관리', '대학생을 위한 시간 관리 팁을 알려줘.', '대학생을 위한 시간 관리 팁을 다음 형식으로 제공해줘: 1. 각 팁은 3-5개 단어로 된 제목을 가질 것 2. 각 팁 설명은 2-3문장으로 제한할 것 3. 총 5개의 팁을 표 형태로 정리할 것 4. 각 팁마다 실천 난이도(상/중/하)를 표시할 것', '형식 · 개수 · 표 · 난이도 표시'],
 ['양자역학', '양자역학에 대해 설명해줘.', '양자역학의 기본 원리를 물리학을 전공하지 않은 대학생이 이해할 수 있게 설명해줘. 일상생활에서 볼 수 있는 예시를 들고, 5단계로 나눠서 설명하면 좋겠어. 각 단계마다 핵심 개념은 굵은 글씨로 표시해줘.', '내 배경지식 · 예시 · 단계 · 강조'],
 ['좋은 코드', '좋은 코드를 작성해줘', 'Python으로 버블 정렬 알고리즘을 구현해주세요. PEP 8 스타일 가이드를 따르고, 코드에 주석을 포함하여 가독성을 높여주세요.', '「좋은」 대신 언어 · 알고리즘 · 스타일 기준'],
 ['회의 정리', '지난주 마케팅 회의 내용을 그냥 정리해줘.', '회의 내용을 [일시/안건/결정/향후계획] 항목으로 나누어 개조식(Bullet points)으로 요약해줘.', '출력 항목을 미리 지정'],
 ['모순', '이 주제에 대해 아주 짧고 간결하게 설명해줘. 그리고 모든 세부 사항을 빠짐없이 포함해서 작성해.', '핵심 요점 3가지를 중심으로 간결하게 설명해주세요. 각 요점에 대해 한 문장의 부연 설명을 추가해주세요.', '충돌하는 요구(간결 vs 전부) 없애기']]
S['03'] = [
dict(origin='공통 교안 MODULE 01-03 「대학생 공식 가이드로 본 프롬프트 엔지니어링의 기초」 + MODULE 01-01 규칙 2~5', title='❌ 모호한 프롬프트 → ⭕ 명확한 프롬프트 — 교안의 여섯 쌍',
 goal='교안의 쌍을 고르고, 먼저 <b>❌ 프롬프트에서 무엇이 빠졌는지</b> 스스로 말해 본 다음 ⭕를 펼치세요. 아래 판독기는 내가 쓴 프롬프트에 대상 · 분량 · 형식 · 예시 같은 요소가 들어 있는지 표시합니다(규칙 기반 설명용).',
 html='<div class="row" id="b3b"></div><div id="b3o"></div><p style="margin-top:10px"><b>내 프롬프트 판독기</b></p><textarea id="b3t" rows="3" style="width:100%">마케팅 전략을 세워줘.</textarea><div class="out" id="b3r"></div>',
 js=('var P=%s;' % J(_P3)) + r'''var b=document.getElementById('b3b');P.forEach(function(p){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=p[0];x.onclick=function(){[].forEach.call(b.children,function(y){y.classList.remove('on')});x.classList.add('on');document.getElementById('b3o').innerHTML='<p><span class="bad">❌</span> "'+p[1]+'"</p><details><summary>⭕ 펼치기 — 먼저 빠진 것을 말해 보세요</summary><p>"'+p[2]+'"</p><p class="out">더한 것: '+p[3]+'</p></details>'};b.appendChild(x)});b.children[0].click();
function r(){var s=document.getElementById('b3t').value,K=[['대상',/대상|학생|고객|타겟|여성|남성|직장인|대학생|임원|초보/],['분량',/\d+\s*(문장|자|단계|개|줄|쪽|분)/],['형식',/표|목록|개조식|항목|형식|JSON|단계별/],['맥락',/위해|우리는|상황|배경|브랜드|목적/],['예시',/예:|예시|처럼|예를 들/]],o=K.map(function(k){return (k[1].test(s)?'<span class="ok">✓ ':'<span class="bad">✗ ')+k[0]+'</span>'}),bad=/(짧고|간결).*(모든|빠짐없이)|(미니멀).*(복잡)/.test(s);document.getElementById('b3r').innerHTML=o.join(' · ')+(bad?'<br><span class="bad">모순된 지시가 있습니다</span>':'')}document.getElementById('b3t').oninput=r;r();''',
 lesson='「좋은」, 「예쁜」, 「그냥」은 AI에게 아무 정보도 주지 않는다. 대상 · 분량 · 형식을 숫자와 이름으로 바꾼다.'),
]

# ───────────────────────── 04 — 이미지 · 슬라이드 · 음악 프롬프트
S['04'] = [
dict(origin='공통 교안 MODULE 02-01 「다양한 생성형 AI 도구 및 프롬프트를 활용한 강의 콘텐츠 만들기」 — 이미지 생성 · AI 기반 PPT · 텍스트 to 뮤직', title='「예쁜 포스터 만들어줘」 → 문구 · 스타일 · 색 · 구도를 낱말로',
 goal='교안의 이미지 프롬프트 원칙은 넷입니다. <b>① 주제와 화풍</b>(조명 · 구도 · 색감 포함) <b>② 넣을 글자는 따옴표로</b>, 짧고 명료하게 <b>③ 모순 회피</b>(「미니멀하면서 복잡한」 금지) <b>④ 부정 프롬프트</b>(흐릿함 · 왜곡 · 낮은 품질 제외). 아래 조립기는 교안의 Good Example을 기본값으로 둡니다. 값을 바꾸면 프롬프트가 다시 조립되고, 모순이 있으면 표시합니다.',
 html='<div class="row"><label>글자 <input id="i4a" value="AI WEEK" style="width:7em"></label><label>종류 <input id="i4b" value="행사 포스터" style="width:7em"></label><label>스타일 <input id="i4c" value="미니멀" style="width:6em"></label><label>배경 <input id="i4d" value="흰 배경" style="width:6em"></label><label>폰트 <input id="i4e" value="산세리프 폰트" style="width:7em"></label><label>포인트 색 <input id="i4f" value="네온 블루" style="width:6em"></label><label>구도 <input id="i4g" value="그리드 레이아웃, 상단 로고 공간 확보" style="width:14em"></label><label>제외 <input id="i4h" value="흐릿함, 왜곡, 낮은 품질" style="width:12em"></label></div><pre class="ascii" id="i4o" style="white-space:pre-wrap"></pre><div class="out" id="i4m"></div>'
  '<p style="margin-top:10px"><b>음악(텍스트 to 뮤직)</b> — 단순 프롬프트는 장르 · 템포 · 악기만, 커스텀 모드는 가사와 구조 태그까지.</p><pre class="ascii" style="white-space:pre-wrap">단순: "upbeat electronic, 120bpm, bright synths"\n커스텀: [Verse] 봄바람 같은... [Chorus] (반복)</pre>',
 js=r'''function u(){var g=function(i){return document.getElementById(i).value.trim()};document.getElementById('i4o').textContent='"'+g('i4a')+'" 문구가 중앙에 있는 '+g('i4c')+'한 '+g('i4b')+', '+g('i4d')+', '+g('i4e')+', '+g('i4f')+' 포인트, '+g('i4g')+(g('i4h')?'\n제외: '+g('i4h'):'');var all=['i4a','i4b','i4c','i4d','i4e','i4f','i4g'].map(g).join(' '),m=[];if(/미니멀/.test(all)&&/복잡|화려|빽빽/.test(all))m.push('모순: 미니멀 + 복잡/화려');if(/예쁜|멋진|좋은/.test(all))m.push('「예쁜 · 멋진 · 좋은」은 기준이 주관적입니다');if(g('i4a').length>15)m.push('넣을 글자가 길면 오타가 생기기 쉽습니다');document.getElementById('i4m').innerHTML=m.length?'<span class="bad">'+m.join(' · ')+'</span>':'<span class="ok">모순 없음 · 글자 짧음 · 제외 항목 있음</span>'}
['i4a','i4b','i4c','i4d','i4e','i4f','i4g','i4h'].forEach(function(i){document.getElementById(i).oninput=u});u();''',
 prompts=[('Bad Example(원문)', '"예쁜 포스터 만들어줘"', '모호한 형용사(「예쁜」의 기준이 주관적) · 세부 정보 부재(내용, 스타일, 용도 누락) · 결과 예측 불가'),
  ('Good Example(원문)', '"AI WEEK 문구가 중앙에 있는 미니멀한 행사 포스터, 흰 배경, 산세리프 폰트, 네온 블루 포인트, 그리드 레이아웃, 상단 로고 공간 확보"')],
 lesson='결과물 모양이 바뀌면 지시서의 낱말이 바뀐다. 그림은 구도와 색, 슬라이드는 개요, 음악은 장르 · 템포 · 악기.'),
]

# ───────────────────────── 05 — 제로샷 · 원샷 · 퓨샷 · CoT
S['05'] = [
dict(origin='공통 교안 MODULE 02-02 「고급 프롬프트 엔지니어링 기법」 — 퓨샷 감정 분류 · Chain of Thought 사과와 배', title='예시 세 개로 감정을 가르고, 「단계별로」 한마디로 사과와 배 값을 푼다',
 goal='교안의 퓨샷 예시는 감정 분류입니다. 긍정 · 부정 · 중립 예시를 하나씩 보여 준 뒤 새 리뷰를 분류하게 합니다. 먼저 아래 리뷰를 직접 분류해 보세요. 그다음 CoT 문제를 단계별로 풀어 봅니다.',
 html='<p><b>퓨샷 예시(교안 원문)</b></p><pre class="ascii" style="white-space:pre-wrap">"이번 여름 휴가는 정말 완벽했어요! 날씨도 좋고 음식도 맛있었습니다." → 긍정적\n"오늘 시험을 망쳤어요. 열심히 준비했는데 너무 실망스럽습니다." → 부정적\n"다음 주에 회의가 있습니다. 자료 준비 부탁드립니다." → 중립적</pre><p>새 리뷰: "디자인은 마음에 드는데 생각보다 크기가 작네요. 그래도 사용감은 나쁘지 않습니다."</p><div class="row" id="f5b"></div><div class="out" id="f5o"></div>'
  '<p style="margin-top:10px"><b>CoT — 사과 3개와 배 2개는 1,900원, 사과 2개와 배 3개는 2,000원. 사과 1개와 배 1개의 가격은?</b></p><div class="row"><label>내 답 <input id="c5g" type="number" style="width:6em">원</label><button class="sb" type="button" id="c5b">단계별로 풀기</button></div><div class="out" id="c5o"></div>',
 js=r'''var b=document.getElementById('f5b');['긍정적','부정적','중립적'].forEach(function(l){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=l;x.onclick=function(){document.getElementById('f5o').innerHTML=(l==='중립적'?'<span class="ok">교안 AI 응답과 같음</span>':'<span class="bad">교안 AI 응답은 중립적</span>')+' — 긍정 측면(「디자인은 마음에 드는」, 「사용감은 나쁘지 않습니다」)과 부정 측면(「생각보다 크기가 작네요」)이 함께 있어 균형을 이룹니다.'};b.appendChild(x)});
document.getElementById('c5b').onclick=function(){var a1=3,b1=2,s1=1900,a2=2,b2=3,s2=2000,D=a1*b2-a2*b1,x=(s1*b2-s2*b1)/D,y=(a1*s2-a2*s1)/D,g=+document.getElementById('c5g').value;document.getElementById('c5o').innerHTML='1) 사과를 x원, 배를 y원이라 하면 3x + 2y = 1900, 2x + 3y = 2000<br>2) 두 식을 더하면 5x + 5y = 3900 → x + y = '+(x+y)+'<br>3) 두 식을 빼면 y − x = 100 → y = '+y+', x = '+x+'<br>4) 사과 1개와 배 1개는 <b>'+(x+y)+'원</b>'+(g?(g===x+y?' <span class="ok">내 답 ✓</span>':' <span class="bad">내 답 '+g+'원</span>'):'')+'<br>단계를 드러내면 어느 단계에서 틀렸는지 찾을 수 있습니다.'};''',
 prompts=[('원샷 Before(원문) — 예시 없는 프롬프트', '"회사 내 모든 직원들에게 금요일 오후 3시에 있을 전체 회의를 안내하는 이메일을 작성해 줘."', '예시 없음 · 구조 부족 · 정보 불충분 → 원하는 형식의 메일 한 통을 예시로 붙이면 톤과 구조가 맞춰집니다.'),
  ('CoT 지시문(원문)', '이 문제를 단계별로 풀어봅시다. / 차근차근 생각해봅시다.')],
 watch=['교안의 방식별 정확도 수치(제로샷 · 원샷 · 퓨샷 비교)는 슬라이드마다 조금씩 다른 예시값입니다. 「예시가 늘수록 분류가 안정된다」는 방향만 가져갑니다.'],
 lesson='예시는 2~5개, 서로 다른 경우를 섞어서. 계산 · 판단 문제는 「단계별로」를 붙여 과정을 드러내게 한다.'),
]

# ───────────────────────── 12 — 카페 창업 사례: 역할 · 대상 · 제약 · 원샷 · CoT · Self-Consistency · 샘플링 투표
S['12'] = [
dict(origin='공통 교안 MODULE 02-03 「카페 창업 사례로 보는 프롬프트 기법」 — 역할 · 대상 · 스타일 · 제약 · Zero/One-shot · CoT · Self-Consistency · 샘플링 투표', title='카페 하나를 차리는 결정들 — 교안 프롬프트 그대로, 숫자는 직접 다시 계산',
 goal='교안은 카페 창업 하나로 기법 여덟 가지를 잇습니다. 아래에서 기법을 고르면 교안 원문 프롬프트가 나오고, 숫자가 있는 기법은 계산기가 함께 열립니다.',
 html='<div class="row" id="k12b"></div><div id="k12o"></div>',
 js=r'''var T=[['역할','당신은 5년 경력의 전문 바리스타로, 여러 시그니처 메뉴를 개발하고 카페 챔피언십에서 수상한 경험이 있습니다. 저는 서울 홍대 인근에 문학 컨셉의 카페를 창업하려고 합니다. 주 고객층은 20-30대 대학생과 직장인이며, 평균 체류 시간은 1-2시간입니다.\n저희 카페의 시그니처 메뉴가 될 수 있는 창의적인 음료 레시피를 3가지 개발해 주세요. 각 음료는:\n1. 문학적 영감을 담은 이름\n2. 재료 및 레시피 (6단계 이내)\n3. 특별한 영감의 원천이 된 문학 작품\n4. 원가 및 적정 판매가격\n위 요소를 포함하고, 카페에서 실제 제작 가능해야 합니다.',''],
['대상','당신은 고객 세그먼테이션 전문가입니다. 다음 정보를 바탕으로 우리 문학 테마 카페의 주요 타겟층 3가지를 정의하고, 각 타겟층의 특성과 선호도를 분석해 주세요:\n- 위치: 대학가 인접 주거지역\n- 카페 콘셉트: 문학작품 테마의 조용한 독서 공간\n- 가격대: 중상위 (5,000원~8,000원)\n- 운영시간: 오전 10시~오후 11시',''],
['스타일','브랜드 톤: 따뜻하고 진정성 있는 스타일. 이모티콘은 최소화하고 60자 이내로 초가을 시즌 신메뉴 \'단호박 라떼\'에 대한 인스타그램 캡션 5개를 작성해주세요.','len'],
['제약','월 임대료 300만원, 초기 투자금 5000만원 이내로 가능한 카페 창업 계획을 수립해줘. 장비 구매와 인테리어 비용을 포함한 모든 비용을 항목별로 제시해줘.\n\n(예산 배분 예) 총 예산 5천만원(인테리어 3천만원, 설비 1천만원, 초기재고 500만원, 마케팅 500만원)','bud'],
['원샷','다음 시그니처 메뉴를 참고하여 유사한 스타일의 신규 메뉴 3개를 개발해주세요.\n예시: 흑임자 라떼 - 고소한 흑임자 페이스트와 저당 시럽을 활용한 부드러운 라떼. 당도는 낮고 고소함은 강조됨. 원가 3,200원, 판매가 5,800원, 마진율 45%.\n위와 유사한 특성(저당, 고소함 강조, 마진 40% 이상)을 가진 시그니처 음료 3종을 개발해주세요. 각 메뉴마다 이름, 주요 재료, 맛 특성, 원가, 판매가, 마진율을 포함해주세요.','mar'],
['CoT 입지','A, B, C 세 지역의 카페 입지를 단계별로 평가해주세요. 1) 유동인구 분석, 2) 경쟁점포 분석, 3) 임대료 대비 수익성, 4) 타겟 고객(직장인/학생) 접근성 순으로 검토하고, 각 단계별 점수(1-10)를 부여한 후 최종 추천 지역을 선정해주세요.','loc'],
['Self-Consistency','유기농 원두와 수제 바닐라 시럽을 사용한 시그니처 라떼 가격을 3가지 다른 접근법으로 책정해주세요: 1. 원가 기준(원가율 30% 목표) 2. 경쟁사 기준(반경 500m 내 5개 카페 참고) 3. 고객 가치 기준(프리미엄 포지셔닝) 각 방법의 장단점과 최종 추천 가격 범위도 제시해주세요.','sc'],
['샘플링 투표','편안함과 수공예 가치를 담은 동네 카페 이름 7개를 생성한 후, 다음 기준으로 각각 평가해주세요: 1)기억하기 쉬움(30점) 2)차별성(25점) 3)발음 편의성(15점) 4)의미 적합성(30점). 각 후보별 총점과 추천 순위를 함께 제시하세요.','vote']],b=document.getElementById('k12b');
var W={len:'<p><b>60자 검사기</b></p><input id="k12x" value="단호박처럼 포근한 오후, 한 잔의 계절을 천천히 읽어 보세요." style="width:100%"><p class="out" id="k12y"></p>',bud:'<p><b>예산 배분</b> (만원)</p><div class="row"><label>인테리어 <input data-b type="number" value="3000" style="width:5em"></label><label>설비 <input data-b type="number" value="1000" style="width:5em"></label><label>초기재고 <input data-b type="number" value="500" style="width:5em"></label><label>마케팅 <input data-b type="number" value="500" style="width:5em"></label></div><p class="out" id="k12y"></p>',mar:'<p><b>마진율 계산기</b></p><div class="row"><label>원가 <input id="k12c" type="number" value="3200" style="width:6em">원</label><label>판매가 <input id="k12p" type="number" value="5800" style="width:6em">원</label></div><p class="out" id="k12y"></p>',loc:'<p><b>입지 점수표</b> (교안 예시 점수 · 고쳐 보세요)</p><div id="k12l"></div><p class="out" id="k12y"></p>',sc:'<p class="out">교안 결과: 원가 기반 3,600원(최소 4,500원 판매 필요) · 경쟁사 기반 주변 5곳 평균 5,600원(프리미엄 6,300 · 체인 4,900) · 가치 기반 6,500원 → 세 결과를 겹쳐 <b>5,300~5,800원</b> 범위를 추천했습니다. 세 방법이 서로 다른 답을 내기 때문에 범위로 좁히는 것이 이 기법의 핵심입니다.</p>',vote:'<p><b>가중 채점표</b> (30 · 25 · 15 · 30점 만점, 점수는 예시값)</p><div id="k12v"></div><p class="out" id="k12y"></p>'};
function show(i){[].forEach.call(b.children,function(y,j){y.classList.toggle('on',j===i)});var t=T[i];document.getElementById('k12o').innerHTML='<pre class="ascii" style="white-space:pre-wrap">'+t[1]+'</pre>'+(W[t[2]]||'');var y=function(h){var e=document.getElementById('k12y');if(e)e.innerHTML=h};
if(t[2]==='len'){var f=function(){var s=document.getElementById('k12x').value,n=s.length;y(n+'자 '+(n<=60?'<span class="ok">60자 이내</span>':'<span class="bad">60자 초과</span>')+' · 이모티콘 '+((s.match(/[\u{1F300}-\u{1FAFF}☀-➿]/gu)||[]).length)+'개')};document.getElementById('k12x').oninput=f;f()}
if(t[2]==='bud'){var g=function(){var v=[].map.call(document.querySelectorAll('#k12o [data-b]'),function(e){return +e.value||0}),s=v.reduce(function(a,x){return a+x},0);y('합계 '+s.toLocaleString()+'만원 '+(s<=5000?'<span class="ok">초기 투자금 5,000만원 이내</span>':'<span class="bad">'+(s-5000).toLocaleString()+'만원 초과</span>')+' · 월 임대료 300만원은 별도 운영비')};[].forEach.call(document.querySelectorAll('#k12o [data-b]'),function(e){e.oninput=g});g()}
if(t[2]==='mar'){var h=function(){var c=+document.getElementById('k12c').value,p=+document.getElementById('k12p').value,m=(p-c)/p*100;y('마진율 = (판매가 − 원가) ÷ 판매가 = <b>'+m.toFixed(1)+'%</b> '+(m>=40?'<span class="ok">조건(40% 이상) 충족</span>':'<span class="bad">조건 미달</span>')+(c===3200&&p===5800?' · 교안 표기 45%는 반올림하면 약 '+m.toFixed(0)+'%입니다':''))};['k12c','k12p'].forEach(function(i){document.getElementById(i).oninput=h});h()}
if(t[2]==='loc'){var L=[['유동인구',7,9,5],['경쟁점포',5,4,8],['임대료 대비 수익성',6,3,8],['타겟 접근성',9,7,6]];document.getElementById('k12l').innerHTML='<table><thead><tr><th>단계</th><th>A</th><th>B</th><th>C</th></tr></thead><tbody>'+L.map(function(r,i){return '<tr><td>'+r[0]+'</td>'+[1,2,3].map(function(j){return '<td><input type="number" min="1" max="10" value="'+r[j]+'" data-r="'+i+'" data-c="'+j+'" style="width:3.5em"></td>'}).join('')+'</tr>'}).join('')+'</tbody></table>';var k=function(){var s=[0,0,0];[].forEach.call(document.querySelectorAll('#k12l input'),function(e){s[+e.dataset.c-1]+=+e.value||0});var mx=Math.max.apply(null,s),top=['A','B','C'].filter(function(x,i){return s[i]===mx});y('총점 A '+s[0]+' · B '+s[1]+' · C '+s[2]+' → 최고 '+top.join(', ')+(top.length>1?' (동점 — 교안 결론처럼 세부 목표에 따라 최종 선택)':''))};document.getElementById('k12l').oninput=k;k()}
if(t[2]==='vote'){var N=['손맛 다방','쉼표 공방','느린 오후','나무결 카페'],Sx=[[26,18,13,25],[24,20,14,27],[22,15,15,22],[25,21,12,26]];document.getElementById('k12v').innerHTML='<table><thead><tr><th>후보</th><th>기억(30)</th><th>차별(25)</th><th>발음(15)</th><th>의미(30)</th></tr></thead><tbody>'+N.map(function(n,i){return '<tr><td>'+n+'</td>'+Sx[i].map(function(v,j){return '<td><input type="number" min="0" max="'+[30,25,15,30][j]+'" value="'+v+'" data-i="'+i+'" style="width:3.5em"></td>'}).join('')+'</tr>'}).join('')+'</tbody></table>';var q=function(){var s=N.map(function(){return 0});[].forEach.call(document.querySelectorAll('#k12v input'),function(e){s[+e.dataset.i]+=+e.value||0});var o=N.map(function(n,i){return [n,s[i]]}).sort(function(a,b){return b[1]-a[1]});y('순위: '+o.map(function(x,i){return (i+1)+'위 '+x[0]+' '+x[1]+'점'}).join(' · '))};document.getElementById('k12v').oninput=q;q()}}
T.forEach(function(t,i){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=t[0];x.onclick=function(){show(i)};b.appendChild(x)});show(0);''',
 lesson='기법은 따로 외우는 것이 아니라 결정 하나에 하나씩 꽂는다. 숫자가 나오는 답은 반드시 다시 계산한다(흑임자 라떼 마진율처럼).'),
]
