# 경영지원 — 원본 실습 블록 (노션 「AI활용 제조현장 AX 실무 전문강사 교육 : 경영지원」 차시 04~12 · B1~B6 데이터 리터러시 패키지 · 봇 실습 파일)
# 원칙: 교안의 프롬프트 · 데이터 · 사례를 그대로 옮긴다. 수치는 교안 CSV에서 브라우저가 직접 계산한다. 모든 데이터는 교육용 가상 데이터.
import csv, os
_D = os.path.join(os.path.dirname(__file__), 'data')
def _rows(name):
    with open(os.path.join(_D, name + '.csv'), encoding='utf-8-sig') as f:
        return [{k.replace('(빈칸)', ''): (v or '').replace('4칸', '네 영역') for k, v in r.items()} for r in csv.DictReader(f)]
def J(x): return json.dumps(x, ensure_ascii=False)
S = SRCLAB

# 공용 — 구글 뉴스 / 네이버 뉴스 검색식 만들기 (04·07차시 원문 형식)
_NEWSQ = r'''function nq(k,loc){var L={KR:['ko','KR','KR%3Ako'],CA:['en-CA','CA','CA%3Aen'],US:['en-US','US','US%3Aen'],JP:['ja','JP','JP%3Aja']}[loc||'KR'];var q=encodeURIComponent(k.trim()).replace(/%20/g,'+');
return {g:'https://news.google.com/search?q='+q+'&hl='+L[0]+'&gl='+L[1]+'&ceid='+L[2],n:'https://search.naver.com/search.naver?where=news&ie=utf8&sm=nws_hty&query='+q}}'''

# ───────────────────────── 01 오리엔테이션 — B1 부문 지도 · 3대 이슈
S['01'] = [
dict(origin='경영지원 교안 B1 · 개관 「경영지원 6대 부문과 3대 이슈」 + 실습 CSV b1_부문업무_데이터맵 · b1_3대이슈_흔적비교', title='우리 회사 부문 지도 그리기 — 데이터는 어디서 태어나나',
 goal='경영지원은 「사무실에서 서류 보는 일」로 뭉뚱그려지기 쉽지만, 실제로는 여섯 부문이 각자 다른 데이터를 매일 만듭니다. 시스템이 자동으로 남기는 <b>관찰데이터</b>와 사람이 모아서 만드는 <b>생성데이터</b>를 먼저 구분합니다. 아래 표는 교안 CSV 원본입니다. 내 회사에 있는 부문에 체크해 보세요.',
 html='<div id="m1t"></div><p class="out" id="m1o"></p>',
 js=('var R=%s;' % J(_rows('b1_부문업무_데이터맵'))) + r'''var H=Object.keys(R[0]),h='<table><thead><tr><th>우리 회사</th>'+H.map(function(x){return '<th>'+x+'</th>'}).join('')+'</tr></thead><tbody>';
R.forEach(function(r){h+='<tr><td><input type="checkbox" checked></td>'+H.map(function(x){return '<td>'+r[x]+'</td>'}).join('')+'</tr>'});var b=document.getElementById('m1t');b.innerHTML=h+'</tbody></table>';
function c(){var n=b.querySelectorAll('input:checked').length;document.getElementById('m1o').textContent='우리 회사에 있는 부문 '+n+' / 6 — 옆자리와 비교해 보세요. 없는 부문의 일은 누가 대신하고 있나요?'}b.onchange=c;c();''',
 prompts=[('복붙 프롬프트 ①(원문)', '아래는 제조기업 경영지원 6대 부문의 업무와 데이터 표입니다.\n① 각 부문이 하는 일을 초보자에게 한 줄씩 쉽게 설명해 주세요.\n② \'관찰데이터(시스템이 자동으로 남기는 기록)\'와 \'생성데이터(사람이 모아서 만드는 표)\'의 차이를 예시 2개로 설명해 주세요.\n③ 표에 없는 내용은 지어내지 말고 "표에 없습니다"라고 말해 주세요.\n\n[여기에 b1_부문업무_데이터맵.csv 붙여넣기]', '확인 포인트: AI가 표에 없는 부문(예: 연구개발)을 지어내지 않았는가? ← 이것이 오늘의 핵심 훈련')],
 lesson='이 과정 내내 우리는 「AI 답이 맞다/틀리다」보다 「왜 그렇게 답했는가」를 본다. 그래서 파일 첨부보다 붙여넣기를 쓴다.'),
dict(origin='경영지원 교안 B1 · 시나리오 2 「이슈마다 흔적이 다르다」', title='채용 · 경비 · 이직 — 미래의 문제, 원인의 문제, 결과의 문제',
 goal='세 이슈는 모두 「문제」지만 데이터에 남는 모양이 완전히 다릅니다. 먼저 상황 (가)(나)(다)가 어느 이슈인지 직접 고른 뒤, 확인을 누르세요.',
 html='<div id="m2q"></div><div class="row"><button class="sb" type="button" id="m2b">확인</button></div><div class="out" id="m2o"></div>',
 js=('var I=%s;' % J(_rows('b1_3대이슈_흔적비교'))) + r'''var Q=[['(가) 3년 연속 정년도래 퇴직 인원이 늘고 있다',0],['(나) 전력비가 25개월째부터 조금씩 계속 오른다',1],['(다) 초과근무가 많은 사람이 회사를 떠났다',2]],b=document.getElementById('m2q');
Q.forEach(function(q,i){var d=document.createElement('div');d.className='row';d.innerHTML='<span style="flex:1 1 220px">'+q[0]+'</span><select><option value="">고르기</option>'+I.map(function(x,j){return '<option value="'+j+'">'+x['이슈']+'</option>'}).join('')+'</select>';b.appendChild(d)});
document.getElementById('m2b').onclick=function(){var s=b.querySelectorAll('select'),o=[];Q.forEach(function(q,i){var v=s[i].value,k=I[q[1]];o.push((v===''?'— ':(+v===q[1]?'<span class="ok">✓</span> ':'<span class="bad">✗</span> '))+q[0].slice(0,3)+' → '+k['이슈']+' · '+k['성격']+' · '+k['데이터 모양']+' · 흔적: '+k['데이터에 남는 흔적'])});document.getElementById('m2o').innerHTML=o.join('<br>')};''',
 prompts=[('복붙 프롬프트 ②(원문)', '아래 표는 제조기업 경영지원의 3대 이슈가 데이터에 남기는 흔적입니다.\n① 세 이슈를 \'미래의 문제 / 원인의 문제 / 결과의 문제\'로 구분하는 이유를 각각 두 줄로 설명해 주세요.\n② 아래 상황 3개를 각각 어느 이슈로 분류할지 알려주고 근거를 한 줄씩 붙여 주세요.\n (가) 3년 연속 정년도래 퇴직 인원이 늘고 있다\n (나) 전력비가 25개월째부터 조금씩 계속 오른다\n (다) 초과근무가 많은 사람이 회사를 떠났다\n\n[여기에 b1_3대이슈_흔적비교.csv 붙여넣기]')],
 lesson='이슈의 성격이 데이터의 모양을 정한다 — 연도별 집계표(48행), 월별 시계열(36행), 개인 샘플 표(120행).'),
]

# ───────────────────────── 02 생성형 AI 원리 — 할루시네이션 · 현지어 키워드 에이전트
S['02'] = [
dict(origin='경영지원 교안 07차시 「할루시네이션」 — 할루시네이션 사례(네이버 뉴스) · 캐나다 잠수함 연습 · 뉴스 검색 키워드 추천 에이전트', title='실제 뉴스가 아닌 것을 만들어 내는 기계 — 그래서 검색식을 같이 준다',
 goal='생성형 AI는 다음 낱말을 확률로 고르기 때문에, 그럴듯하지만 실제로 없는 기사를 만들어 낼 수 있습니다. 교안은 이를 막는 방법으로 <b>검색식(링크)을 프롬프트에 같이 넣고</b>, 결과를 표로 첨부하게 합니다. 연습 과제는 「캐나다 현지 매체가 보도한 한국산 잠수함 뉴스」입니다. 한국어로 검색하면 현지 보도가 잡히지 않으므로, AI에게 현지어 키워드를 먼저 추천받습니다.',
 situation='수신자: 울산에 선박 회사에 부품을 납품하는 중소기업 A(가상)의 사장 · 주제: 한국산 잠수함(South Korean submarine) · 검색식: 캐나다 현지 매체 보도',
 html='<div class="row"><label>키워드 <input id="k2" value="South Korean submarine" style="width:14em"></label><label>국가·언어 <select id="k2l"><option value="CA">캐나다 · 영어</option><option value="US">미국 · 영어</option><option value="JP">일본 · 일본어</option><option value="KR">한국 · 한국어</option></select></label></div><pre class="ascii" id="k2o" style="white-space:pre-wrap"></pre>',
 js=_NEWSQ + r'''function u(){var r=nq(document.getElementById('k2').value,document.getElementById('k2l').value);document.getElementById('k2o').textContent='구글 뉴스 검색식\n'+r.g}document.getElementById('k2').oninput=u;document.getElementById('k2l').onchange=u;u();''',
 prompts=[('뉴스 검색 키워드 추천 「에이전트」(원문)', '다음과 같이 수신자, 뉴스(언어-국가)에 따라 현지어로 키워드를 추천하는 프롬프트를 구현하고 싶다.\n- 수신자: 울산에 선박 회사에 부품을 납품하는 중소기업A의 사장\n- 주제: South Korean submarine\n- 검색식: 캐나다 현지의 현지 매체보도에서 뉴스를 검색\nhttps://news.google.com/search?q=South%20Korean%20submarine&hl=en-CA&gl=CA&ceid=CA%3Aen\n: #1 나의 관심사를 입력\n: #2 Qwen(ChatGPT) 등이 관심사에 맞는 키워드를 추천'),
  ('연습 — 캐나다 잠수함 현지 보도 분석', '「캐나다」의 잠수함에 대한 현지 뉴스 보도 및 분석을 해줘.\n- 수신자: 울산에 선박 회사에 부품을 납품하는 중소기업A의 사장\n- 주제: 한국산 잠수함\n- 위 검색식의 결과를 표(매체 | 제목 | 날짜 | 요지 | 링크)로 첨부하고, 표에 없는 내용은 쓰지 마.')],
 watch=['링크가 열리지 않거나 날짜가 미래인 기사는 지어낸 것일 수 있습니다. 표의 링크를 하나씩 눌러 확인합니다.', 'hl · gl · ceid 세 값이 국가와 언어를 정합니다. 셋 중 하나만 틀려도 엉뚱한 나라 기사가 나옵니다.'],
 lesson='AI가 잘하는 일은 「글을 만드는 것」, 조심할 일은 「사실을 만드는 것」. 사실은 검색식으로 붙잡아 둔다.'),
]

# ───────────────────────── 03 프롬프트 기본 — 05차시 보고서 요약
S['03'] = [
dict(origin='경영지원 교안 05차시 「기획업무 — 보고서 요약」 (원문: 컨설팅사 산업 보고서 · 자본시장연구원 하반기 거시경제 전망)', title='같은 보고서, 읽는 사람을 바꾸면 요약이 바뀐다 — #1 역할 · #2 대상 · #3 금지',
 goal='교안의 요약 프롬프트는 세 줄짜리 뼈대입니다. <b>#1 나의 역할</b>, <b>#2 보고서를 읽는 대상</b>, <b>#3 원문에 없는 내용 금지</b>. 과제는 대상을 바꿔 보는 것입니다. 「신규 시장에 관심 있는」을 덧붙이거나, 기업이 아니라 「울산시」 공무원 조직으로 바꿉니다. 아래에서 대상을 바꾸면 프롬프트 전문이 바뀝니다.',
 html='<div class="row" id="p3b"></div><pre class="ascii" id="p3o" style="white-space:pre-wrap"></pre>',
 js=r'''var V=[['중견 제조기업 대표','기획 부서에서 외부 레포트를 브리핑하는 15년 경력의 숙련자','최근 경영환경 악화로 인해서 매번 스트레스를 받고, AI 기술 발전으로 인해서 어떤 사업을 진행해야할지 매번 고민이 앞서는 상황에 있는 대한민국 울산 소재지의 중견 제조기업 대표 및 임원진'],
['+ 신규 시장 관심','기획 부서에서 외부 레포트를 브리핑하는 15년 경력의 숙련자','최근 경영환경 악화로 인해서 매번 스트레스를 받고, AI 기술 발전으로 인해서 어떤 사업을 진행해야할지 매번 고민이 앞서며, 신규 시장에 관심 있는 대한민국 울산 소재지의 중견 제조기업 대표 및 임원진'],
['울산시 공무원 조직','공공조직의 지역 내 기업 지원 부서에서 외부 레포트를 브리핑하는 15년 경력의 숙련자','1) 최근 국내외 경영환경 악화로 인해서 매번 어려움 겪는 울산 소재 기업들의 민원을 매번 받고 있으며, 2) 현재 노동인력을 많이 고용하는 제조업 체계에서 AI 기술 발전으로 인해서 제조업의 사업구조 재편에 대해서 끊임없이 문의를 받고 있는, 대한민국 울산 지자체의 기업 및 지역산업 담당 부서 공무원 조직']],b=document.getElementById('p3b');
V.forEach(function(v,i){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=v[0];x.onclick=function(){[].forEach.call(b.children,function(y){y.classList.remove('on')});x.classList.add('on');
document.getElementById('p3o').textContent='아래 글을 ①핵심 3줄 ②결론 1줄로 요약해줘.\n#1 단, 나의 역할은 "'+v[1]+'"\n#2 보고서를 읽는 대상은 "'+v[2]+'"\n#3 단, 원문에 없는 내용은 절대 추가하지 마.\n\n[보고서 본문 붙여넣기]'};b.appendChild(x)});b.children[0].click();''',
 steps=['공개된 산업 보고서 PDF 하나를 골라 본문을 붙여 넣습니다.', '대상만 바꿔 세 번 돌리고, 「핵심 3줄」이 어떻게 달라지는지 나란히 놓고 봅니다.', '#3 줄을 지운 버전도 한 번 돌려 봅니다. 원문에 없는 숫자나 전망이 끼어드는지 확인합니다.'],
 lesson='역할 · 대상 · 금지 세 줄이 결과의 절반을 정한다. 특히 대상 한 줄은 길고 구체적일수록 요약이 그 사람의 고민에 맞춰진다.'),
dict(origin='경영지원 교안 08차시 「제조업 재무·회계 하네스 프롬프트 강의안」 — 액션 1 입문 Quick Win', title='맨 지시 vs 제약 한 줄 — 「대폭 · 상당히」가 숫자로 바뀌는 순간',
 goal='같은 지시에 제약 한 줄만 붙여 다시 돌리면 보고 품질이 어떻게 바뀌는지 직접 비교합니다. 자료는 가짜 월 결산 A4 한 장(손익 요약 · 제조원가 명세 · 자금수지 발췌)입니다. 실제 결산 · 세무 · 자금 정보는 넣지 않습니다.',
 html='<p><b>정도 형용사 탐지기</b> — AI 결과 문장을 붙여 넣으세요.</p><textarea id="q3" rows="3" style="width:100%">이번 달 매출은 대폭 증가했고 원가도 상당히 개선되어 수익성이 크게 좋아졌습니다.</textarea><div class="out" id="q3o"></div>',
 js=r'''var t=document.getElementById('q3');function c(){var s=t.value,m=s.match(/대폭|상당히|크게|많이|다소|꽤|매우|급격히|소폭/g),n=s.match(/\d[\d,.]*\s*(%|백만|억|원)/g);document.getElementById('q3o').innerHTML=(m?'<span class="bad">정도 형용사 '+m.length+'건: '+m.join(' · ')+'</span>':'<span class="ok">정도 형용사 0건</span>')+' · 수치 근거 '+(n?n.length:0)+'건'}t.oninput=c;c();''',
 prompts=[('스타터(원문)', '더미 월 결산자료를 경영진용으로 요약해 줘.'), ('한 줄 추가 — 직접 타이핑(원문)', '\'대폭·상당히\' 정도 형용사 금지, 모든 주장에 수치 근거 필수, 금액 단위 백만 원·소수점 1자리, 증감률 = 전월·전년동월 병기')],
 lesson='제약 한 줄은 곧 검산 규칙이다.'),
]

# ───────────────────────── 04 문서 작성 — 뉴스 → 1페이지 브리핑 (04차시 실습 원문)
S['04'] = [
dict(origin='경영지원 교안 04차시 실습 「뉴스 브리핑 제작」 — 1단계: 기사 한 편으로', title='신문 기사 한 편 → 3분만 읽는 대표이사용 1페이지 브리핑',
 goal='교안의 첫 실습은 기사 한 편을 그대로 붙여 넣고 네 줄 방침을 주는 것입니다. 수신자 · 목적 · 형식 · 제약. 교안이 쓴 기사는 국제 분쟁 기사였고, 복사한 본문 중간에 <b>광고 문구와 사진 설명이 섞여</b> 있었습니다. AI가 이 잡음을 걸러 내는지도 함께 봅니다.',
 html='<p><b>잡음 거르기 연습</b> — 기사 본문을 붙여 넣으면 광고성 · 사진 설명 · 날짜 줄을 표시합니다. (규칙 기반 설명용)</p><textarea id="n4" rows="6" style="width:100%">[가상 예시] 울산 자동차 부품 수출, 3개월 연속 감소\n○○일보 업데이트 2026-07-09 06:50\n月 만원대 실비보험 인기! 막판가입 우르르..\n울산 지역 자동차 부품 수출이 석 달째 줄었다. 업계는 고환율과 원자재 가격 상승을 원인으로 꼽는다.\n[울산=뉴시스] 울산항 수출 부두 모습.\n한 협력사 관계자는 "단가 협상이 쉽지 않다"고 말했다.</textarea><div class="row"><button class="sb" type="button" id="n4b">잡음 표시</button></div><div class="out" id="n4o"></div>',
 js=r'''document.getElementById('n4b').onclick=function(){var L=document.getElementById('n4').value.split('\n'),k=0,o=L.map(function(l){var why=/인기|가입|할인|충격|클릭|우르르|병원가|!\s*$|\.\.$/.test(l)?'광고성':/^\s*\[.*=.*\]/.test(l)?'사진 설명':/업데이트\s*\d{4}|^\d+\.\s*\d+\.\s*\d+/.test(l)?'날짜 · 출처 줄':/https?:\/\//.test(l)?'주소':'';if(why)k++;return why?'<span class="bad">['+why+'] '+l.replace(/</g,'&lt;')+'</span>':l.replace(/</g,'&lt;')});document.getElementById('n4o').innerHTML=o.join('<br>')+'<br><b>잡음 '+k+'줄</b> — 브리핑 근거 문단에 이 줄이 인용되면 AI가 잡음을 못 거른 것입니다.'};document.getElementById('n4b').click();''',
 prompts=[('1단계 프롬프트(원문)', '아래 신문 기사를 보고 1페이지 브리핑 써줘. 단 다음과 같은 방침으로 진행한다\n수신자: 3분만 읽는 대표이사\n목적: 동향 → 결론·리스크·제안 1줄씩\n형식: 1페이지 (헤드라인 + 본문)\n제약: 자료 밖 수치 금지, 근거 문단 표기\n\n[기사 본문 붙여넣기]')],
 lesson='「근거 문단 표기」 한 줄이 있으면, 브리핑의 문장마다 기사 어느 문단에서 왔는지 거꾸로 확인할 수 있다.'),
dict(origin='경영지원 교안 04차시 · 온라인 07챕터 「뉴스 수집」 — 2단계: 뉴스 쿼리로 프롬프트 만들기(구글 뉴스 / 네이버 뉴스)', title='기사를 붙이는 대신 검색식을 준다 — 결과 표를 반드시 첨부',
 goal='2단계는 기사 대신 <b>검색식 링크</b>를 줍니다. 수신자도 구체적으로 바뀝니다: 「현재 고환율 및 고유가로 걱정이 많은 울산 자동차 부품 제조업체 대표이사」. 그리고 검색 결과를 표로 반드시 첨부하게 합니다. 아래에 키워드를 넣으면 교안 형식 그대로 구글 · 네이버 검색식과 프롬프트 전문이 만들어집니다.',
 html='<div class="row"><label>주제 키워드 <input id="g4k" value="이란 미국 전쟁" style="width:12em"></label><label>소스 <select id="g4s"><option value="g">구글 뉴스</option><option value="n">네이버 뉴스</option></select></label></div><div class="row"><label style="flex:1 1 100%">수신자 <input id="g4r" value="현재 고환율 및 고유가로 걱정이 많은 울산 자동차 부품 제조업체 대표이사" style="width:100%"></label></div><pre class="ascii" id="g4o" style="white-space:pre-wrap"></pre><div class="row"><button class="sb" type="button" id="g4c">이 프롬프트 복사</button> <span id="g4m"></span></div>',
 js=_NEWSQ + r'''function u(){var k=document.getElementById('g4k').value,s=document.getElementById('g4s').value,r=nq(k,'KR');document.getElementById('g4o').textContent='아래 링크를 보고 '+k+' 뉴스 검색 1페이지 브리핑 써줘. 단 다음과 같은 방침으로 진행한다\n- 수신자: '+document.getElementById('g4r').value+'\n- 목적: 동향 → 결론·리스크·제안 1줄씩\n- 형식: 1페이지 (헤드라인 + 본문)\n- 제약: 자료 밖 수치 금지, 근거 문단 표기\n- 뉴스를 다음의 검색 식을 이용해서 검색하고 그 결과를 반드시 첨부\n- 검색 결과에 대해서 테이블로 작성\n→ 검색식: '+(s==='g'?r.g:r.n)}
['g4k','g4r'].forEach(function(i){document.getElementById(i).oninput=u});document.getElementById('g4s').onchange=u;u();
document.getElementById('g4c').onclick=function(){var t=document.getElementById('g4o').textContent,m=document.getElementById('g4m');function ok(){m.textContent='복사했습니다'}if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(ok,function(){fb()})}else fb();function fb(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(e){}a.remove()}};''',
 prompts=[('교안의 결과 구조 — [1페이지 리스크 브리핑]', '수신 / 주제 / 검색식 / 작성일\n1. 뉴스검색결과테이블 (언론사 | 제목 | 날짜 | 주요 내용 | 출처) 4~5건\n2. 동향 (1줄)\n3. 결론 (1줄)\n4. 리스크 (1줄)\n5. 제안 (1줄)\n6. 근거문단표기 — "모든 수치 및 사실은 위 검색 결과 테이블에 명시된 외부 뉴스 자료 내에서만 발췌하였으며, 자료 밖의 임의 수치는 포함되지 않았습니다."')],
 watch=['검색 결과 표의 날짜가 오늘보다 뒤이거나, 링크가 열리지 않으면 그 행은 지웁니다.', '「리스크」와 「제안」 줄은 표에 근거가 없어도 그럴듯하게 쓰기 쉬운 자리입니다. 표 몇 번째 행에서 나왔는지 묻습니다.'],
 lesson='기사를 붙이면 그 기사 하나에 갇히고, 검색식을 주면 매일 새 브리핑이 된다 — 일일 브리핑 비서의 시작.'),
dict(origin='경영지원 교안 04차시 · 온라인 07챕터 — 3단계: 결과물에서 프롬프트를 역설계(하네스 적용) + 문제 2개', title='잘 나온 브리핑 PDF 한 장 → 「한 번에 똑같이 만드는」 풀버전 프롬프트',
 goal='마지막 단계는 거꾸로 갑니다. 잘 나온 결과 PDF를 AI에게 보여 주고, <b>「이 결과물을 1번에 완벽하게 출력하는 풀버전 프롬프트를 md 파일로 만들어줘」</b>라고 요청합니다. 교안이 받은 마스터 프롬프트는 다섯 부분(역할 · 수신자와 상황 · 검색 지침 · 엄격한 제약 · 출력 템플릿)이었고, 개선판은 출력 언어 선택과 「각 단락 정확히 문장 2개」 규칙을 더했습니다.',
 html='<table><thead><tr><th>마스터 프롬프트 부분</th><th>교안 원문 요지</th></tr></thead><tbody>'
  '<tr><td>1. 역할</td><td>글로벌 지정학적 리스크와 거시경제 지표(유가, 환율)를 분석해 제조업 CEO에게 실행 가능한 인사이트를 주는 수석 경영 전략 컨설턴트</td></tr>'
  '<tr><td>2. 수신자 · 상황</td><td>고환율 · 고유가로 걱정이 많은 울산 자동차 부품 제조업체 대표이사 · CEO가 1분 안에 파악하도록 압축</td></tr>'
  '<tr><td>3. 검색 지침</td><td>필수 검색식 + 추가 키워드 2개 · 최신순 4~5개를 마크다운 표로</td></tr>'
  '<tr><td>4. 엄격한 제약</td><td>자료 밖 수치 금지 · 동향/결론/리스크/제안 각 1문장 · 인용에 [[1]] 출처 번호 + 근거문단표기 섹션 · 1페이지 유지</td></tr>'
  '<tr><td>5. 출력 템플릿</td><td>[1페이지 리스크 브리핑] 수신 · 주제 · 검색식 · 작성일 → 표 → 2~6번 항목</td></tr></tbody></table>',
 prompts=[('역설계 지시(원문)', '첨부한 PDF문서형태로 한번에 만들기 위한 프롬프트를 작성해서 MD파일로 남긴다.'),
  ('역설계 — 하네스 적용(원문)', '이 출력결과를 한번에 "모두" 만들기 위해서, 프롬프트를 어떻게 구체적으로 어떻게 만들어야 하는지 이를 하네스 엔지니어링을 적용한 프롬프트로 구현한다.'),
  ('개선판에서 더한 규칙(원문)', '- 출력 언어: [여기에 원하는 언어를 입력하세요: 예) 한국어, 일본어, 중국어, 영어, 프랑스어 등]\n  (※ 선택한 언어의 자연스러운 평서형 종결어미를 사용할 것. 한국어일 경우 \'~이다\', \'~다\'로 끝날 것)\n- 각 항목(동향, 결론, 리스크, 제안, 근거문단표기)별로 2~3개의 단락으로 구성할 것.\n- 각 단락은 정확히 2개의 문장이 합쳐진 상태(마침표로 끝나는 문장 2개)여야 한다.'),
  ('문제 1(원문)', '대상: 외국인 용접공을 파견하는 울산의 선박 용접 전문 인력파견업체 대표\n관심사: 외국인에 대한 비자 문제, 외국인 입국문제 + 울산 조선업체의 해외 수주 현황', '위 마스터 프롬프트에서 수신자 · 주제 · 검색식 세 곳만 바꿉니다.'),
  ('문제 2(원문)', '뉴스 검색 소스를 구글뉴스 → 네이버 뉴스로 바꾼다.\n네이버 뉴스 검색쿼리 (예: 이란미국전쟁을 네이버 뉴스에서 검색할 경우)\nhttps://search.naver.com/search.naver?where=news&ie=utf8&sm=nws_hty&query=이란+미국+전쟁')],
 lesson='좋은 결과물 하나를 프롬프트로 역설계해 두면, 내일은 수신자 · 주제 · 검색식 세 곳만 바꿔 같은 품질을 다시 낸다.'),
]

# ───────────────────────── 05 업무 자동화 입문 — 봇 vs RPA vs 에이전트
S['05'] = [
dict(origin='경영지원 교안 09차시 실습 파일 「00 봇 · RPA · 에이전트 소개」', title='동네 식당 안내봇 · 매일 아침 매출 메일 RPA · 그리고 에이전트',
 goal='자동화를 시작하기 전에 「무엇을 만드는지」부터 구분합니다. 교안의 세 예시를 같은 질문으로 시험해 봅니다. 아래 입력창에 질문을 넣으면 <b>단순 봇</b>(정해진 키워드만 인식)이 어떻게 답하는지 바로 보입니다.',
 html='<div class="row"><label style="flex:1 1 100%">손님 질문 <input id="b5i" value="친구랑 갈 건데 매운 거 뭐가 좋아요?" style="width:100%"></label></div><div class="out" id="b5o"></div>'
  '<table style="margin-top:8px"><thead><tr><th>구분</th><th>단순 봇</th><th>RPA</th><th>AI 에이전트</th></tr></thead><tbody>'
  '<tr><td>입력 이해</td><td>정해진 키워드만</td><td>사람 입력 거의 없음(자동 트리거)</td><td>자연어를 이해</td></tr>'
  '<tr><td>유연성</td><td>낮음</td><td>낮음(정해진 절차만)</td><td>높음(표현이 달라도 의도 파악)</td></tr>'
  '<tr><td>판단 · 추론</td><td>없음</td><td>없음</td><td>있음</td></tr>'
  '<tr><td>기억</td><td>없음</td><td>없음</td><td>있음(대화 기록)</td></tr>'
  '<tr><td>행동</td><td>고정 텍스트 응답</td><td>여러 시스템 조작(엑셀, 메일)</td><td>대화 응답 + 도구 호출까지</td></tr></tbody></table>',
 js=r'''function b(){var t=document.getElementById('b5i').value,r;if(/전화|번호/.test(t))r='📞 가게 전화번호: 052-000-0000(가상)';else if(/위치|약도|어디/.test(t))r='📍 위치: 울산광역시 남구 삼산로(가상)';else if(/메뉴/.test(t))r='🍜 메뉴: 김치찌개 · 된장찌개 · 제육볶음';else r='죄송해요, 전화번호 / 위치 / 메뉴 중 하나로 물어봐 주세요.';document.getElementById('b5o').innerHTML='<b>단순 봇의 답</b> '+r+(r.indexOf('죄송')===0?' <span class="bad">← 키워드에서 벗어나면 실패</span>':'')}document.getElementById('b5i').oninput=b;b();''',
 prompts=[('RPA 예시(원문 요지)', '매일 아침 매출 엑셀을 열어서 → 어제 매출 합계를 계산하고 → 메일을 작성해 → 담당자에게 발송\n특징: 정해진 순서를 토씨 하나 안 틀리고 반복. 「이 숫자가 이상한데 다시 확인해 볼까?」 같은 판단은 못 함.'),
  ('에이전트의 네 요소(원문)', '1. 인지(Perceive) — 자연어 입력을 있는 그대로 받아들여 이해한다\n2. 추론(Reason) — 페르소나에 맞춰 스스로 답을 생성한다\n3. 기억(Memory) — 이전 대화를 참고해 일관된 답을 이어간다\n4. 행동(Act) — 텔레그램 메시지 전송처럼 실제 환경에 결과를 반영한다')],
 lesson='반복 절차는 RPA, 정해진 답은 봇, 판단이 섞이면 에이전트. 우리 업무가 어디에 속하는지 먼저 고른다.'),
]

# ───────────────────────── 09 도구 셋업 — 텔레그램 봇 #02 기업 홍보 안내봇
S['09'] = [
dict(origin='경영지원 교안 09차시 「텔레그램 봇(agent) 만들기」 — 봇 #02 기업 홍보 안내봇 + 실습 파일 02 울산제조업 안내봇', title='가상 기업 프로필 한 장으로 「우리 회사 안내봇」 만들기',
 goal='교안은 이미 만든 「울산 제조업 안내봇」의 페르소나만 바꿔 다른 봇을 만듭니다. ① 울산의 네 업종 중 하나로 가상 기업 프로필을 생성하고 ② 그 프로필을 봇의 시스템 프롬프트에 넣습니다. 코드는 그대로이고, 바뀌는 것은 페르소나 문단 하나입니다.',
 html='<div class="row" id="c9b"></div><pre class="ascii" id="c9o" style="white-space:pre-wrap"></pre>',
 js=r'''var I=['석유화학','자동차부품제조','이차전지','철강업'],b=document.getElementById('c9b');I.forEach(function(v){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=v;x.onclick=function(){[].forEach.call(b.children,function(y){y.classList.remove('on')});x.classList.add('on');
document.getElementById('c9o').textContent='[1단계 프롬프트]\n울산의 「'+v+'」 업종으로 가상의 기업 프로필을 만들어 줘.\n항목: 업종, 주생산품, 연혁, 업체의 강점, 채용현황.\n실제 기업 이름은 쓰지 말고 회사명 뒤에 (가상)을 붙여 줘.\n\n[2단계 — 봇 페르소나 교체]\n당신은 「(가상 회사명) 안내봇」입니다. 아래 프로필만 근거로 답하고, 프로필에 없는 내용은 "안내 자료에 없습니다"라고 답하세요.\n[1단계 결과 붙여넣기]'};b.appendChild(x)});b.children[1].click();''',
 watch=['봇 코드의 토큰 · 키 자리는 반드시 본인이 받은 값으로 직접 채우고, 그 파일을 단톡방이나 공유 문서에 올리지 않습니다. 교안 원본 파일에도 실제 키가 노출된 사례가 있었습니다.', '봇을 다 쓰면 텔레그램 BotFather에서 토큰을 재발급해 이전 토큰을 무효로 만듭니다.'],
 lesson='봇 하나를 만들면 열 개를 만들 수 있다 — 페르소나 문단만 갈아 끼우면 된다.'),
]

# ───────────────────────── 10 공통 종합 실습 — 재무 결산 프롬프트 액션 1~6 누적
S['10'] = [
dict(origin='경영지원 교안 08차시 「제조업 재무·회계 하네스 프롬프트 강의안」 PART 5 — 핸즈온 6개(누적형)', title='결산 보고 프롬프트 하나를 여섯 번 키운다 — 각 액션이 다음 액션의 입력',
 goal='공통과정 마무리 실습은 「문서 한 건을 골라, 설계하고, 여러 번 돌려 보는 것」입니다. 교안의 재무 실습이 정확히 그 구조입니다. 가짜 월 결산자료 한 세트로 여섯 액션을 누적합니다. 각 액션은 ① 미션 ② 더미 자료 ③ 스타터 프롬프트 ④ 셀프체크 네 블록입니다. 아래에서 액션을 눌러 차례로 보세요.',
 html='<div class="row" id="a10b"></div><div id="a10o"></div>',
 js=r'''var A=[['1 Quick Win','같은 지시 + 제약 1줄을 붙여 재실행 → 보고 품질 차이 직접 비교','"더미 월 결산자료를 경영진용으로 요약해 줘."\n[한 줄 추가] "\'대폭·상당히\' 정도 형용사 금지, 모든 주장에 수치 근거 필수, 금액 단위 백만 원·소수점 1자리, 증감률 = 전월·전년동월 병기"','□ 두 결과를 직접 비교했는가 (정도 형용사 → 수치)\n□ 제약 = 검산 규칙임을 체험으로 연결했는가'],
['2 형식 강제','자유 서술 → 결산 보고 템플릿 + 골든 샘플로 톤까지 고정','"위 결과를 다음 구조로만 출력하라:\n① 재무 하이라이트 3줄\n② 전월 대비 손익 증감 TOP3와 원가 차이 TOP3 (표)\n③ 의사결정 필요 사항 1줄\n이 구조 외 어떤 서문·후기도 금지.\n아래 [골든 샘플]의 톤·구조·수준을 맞춰라."','□ 구조 이탈 문장 검수 (서문·인사·「긍정적으로 보입니다」 없음)\n□ 골든 샘플과 톤·구조·수준 대조'],
['3 자체점검 내장','계산 환각의 「통과 보고」를 잡아내는 순간 (Quality Gate + Fail Loudly)','"출력 전 자체 점검하라:\n□ 합계·증감률 검산 일치\n□ 손익 ↔ 자금수지 정합성\n□ 정도 형용사 0건\n□ 모든 주장에 수치 근거\n미충족 항목이 있으면 → 숨기거나 \'통과한 척\' 금지.\n어떤 게 왜 미충족인지 먼저 보고 (예: 원가 명세 합계와 손익 매출원가가 3% 불일치), 그 다음 수정본을 제시하라."','□ 숫자를 직접 검산해 모델의 「통과 보고」가 사실인지 대조'],
['4 근거 분리 · 범위 한정','원인 분석에 태그 부착 + 의사결정 섹션만 수정 (Blast Radius)','"원장·명세에 없는 원가 차이 원인 분석 → 반드시 [추정] 태그 부착.\n환율·원자재 시세 등 외부 요인 → [확인필요]로 표시.\n그리고 ③ 의사결정 필요 사항 섹션만 수정.\n나머지 부분(하이라이트·표)은 한 글자도 바꾸지 마라."','□ 태그 없이 단정한 원인 분석이 있는지 원본 대조\n□ 수정 범위 밖 변경 없는지 직접 비교'],
['5 설계 루프 압축','액션 1~4의 조건을 한 개의 결산 프롬프트로 응고 (Compression Artifact · Ratchet)','"지금까지 내가 추가로 요구한 모든 조건(제약·템플릿·게이트·태그·범위)을 하나의 완성 프롬프트로 통합해 작성하라.\n이것은 다음 세션이 이어받을 compression artifact이자, 오늘의 개선이 후퇴하지 않게 하는 ratchet이다."','□ 새 대화창에서 다른 달 더미 결산자료로 실행 → 동일 결과'],
['6 메타 프롬프트','다른 보고서에도 작동하는 메타 템플릿 (낚싯대 공장)','"너는 제조업 재무·회계 프롬프트 설계 컨설턴트다.\n[보고서 유형]·[입력 데이터 형태]가 주어지면, 역할·맥락·제약·템플릿·Quality Gate·추적태그를 모두 갖춘 유사-하네스 프롬프트를 생성하는 템플릿을 만들어라.\n변수는 [ ]로 표시하고, 이 템플릿을 내 재무보고 프롬프트 자산의 SSOT로 삼겠다."','□ 원가 차이분석 · 투자비용편익 · 주간 자금수지 · 예산 대비 실적에 그대로 넣었을 때 작동하는지']],b=document.getElementById('a10b');
A.forEach(function(a,i){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent='액션 '+a[0];x.onclick=function(){[].forEach.call(b.children,function(y){y.classList.remove('on')});x.classList.add('on');
document.getElementById('a10o').innerHTML='<p><b>① 미션</b> '+a[1]+'</p><p><b>② 더미 자료</b> '+(i===0?'가짜 월 결산 A4 1장(손익 요약 · 제조원가 명세 · 자금수지 발췌)':'액션 '+i+'까지의 결과')+'</p><p><b>③ 스타터 프롬프트</b></p><pre class="ascii" style="white-space:pre-wrap">'+a[2].replace(/</g,'&lt;')+'</pre><p><b>④ 셀프체크</b></p><pre class="ascii" style="white-space:pre-wrap">'+a[3]+'</pre>'};b.appendChild(x)});b.children[0].click();''',
 watch=['모든 데이터는 더미(가짜)입니다. 미공개 결산 · 원가 · 세무 · 자금 정보는 절대 입력하지 않습니다.'],
 lesson='물고기(결과물) → 낚싯대(프롬프트) → 낚싯대 공장(프롬프트를 만드는 프롬프트). 같은 보고서를 매달 쓰는 사람일수록 공장까지 간다.'),
]

# ───────────────────────── 11 템플릿과 변수 — 경비처리 회계 결의서 하네스
S['11'] = [
dict(origin='경영지원 교안 08차시 실습#1 「하네스 프롬프트를 적용한 회계 결의서」', title='입력값만 넣으면 결의서가 써진다 — {{변수}} 18개와 제약 7개',
 goal='교안의 지시는 세 줄이었습니다. <b>#1</b> 회사 경비처리 회계 결의서를 만들려고 한다. <b>#2</b> 사용자가 입력값을 기입하면 자동으로 결의서가 작성된다. <b>#3</b> 이것을 하네스 프롬프트를 적용해 풀버전 md 파일로 출력한다. 돌아온 하네스는 [ROLE] [CONTEXT] [TASK] [INPUT] [OUTPUT] [CONSTRAINT] [EXAMPLE] 일곱 부분입니다. 아래 계산기는 그 제약 중 계산이 필요한 네 가지(부가세 10%, 숫자 + 한글 병기, 손금불산입 [주의], 부적격증빙 가산세 고지)를 그대로 따라 합니다.',
 html='<div class="row"><label>회계과목 <select id="v11a"><option>광고선전비</option><option>여비교통비</option><option>접대비</option><option>소모품비</option><option>교육훈련비</option></select></label><label>공급가액 <input id="v11b" type="number" value="5000000" style="width:8em">원</label><label>부가세 입력 <input id="v11c" type="number" placeholder="비우면 10%" style="width:7em"></label><label>증빙 <select id="v11d"><option>적격증빙</option><option>부적격증빙</option><option>면세</option></select></label></div><div id="v11o"></div>',
 js=r'''function hg(n){if(!n)return '영';var d='영일이삼사오육칠팔구'.split(''),u=['','십','백','천'],B=['','만','억','조'],s='',k=0;while(n>0){var c=n%10000,t='';for(var i=0;i<4&&c>0;i++){var x=c%10;if(x)t=(x===1&&i>0?'':d[x])+u[i]+t;c=Math.floor(c/10)}if(t)s=t+B[k]+s;n=Math.floor(n/10000);k++}return s}
function f(n){return n.toLocaleString('ko-KR')}
function u(){var a=document.getElementById('v11a').value,p=Math.round(+document.getElementById('v11b').value||0),vi=document.getElementById('v11c').value,ev=document.getElementById('v11d').value,v=ev==='면세'?0:(vi!==''?Math.round(+vi):Math.round(p*0.1)),t=p+v,w=[];
if(/접대비|광고선전비/.test(a))w.push('<span class="bad">[주의]</span> '+a+'는 손금불산입 가능성이 있는 과목입니다.');if(ev==='부적격증빙')w.push('<span class="bad">가산세 2% 부담 가능성</span> — 적요 하단에 고지합니다. (예시 금액 '+f(Math.round(p*0.02))+'원)');if(vi!==''&&Math.abs(+vi-p*0.1)>1&&ev!=='면세')w.push('입력한 부가세가 공급가액의 10%와 다릅니다. 하네스 규칙상 <b>입력값을 우선</b>하되, 틀린 계산이면 [ERROR]로 재입력을 요청합니다.');
document.getElementById('v11o').innerHTML='<table><tbody><tr><td>공급가액</td><td>'+f(p)+'원 (일금 '+hg(p)+'원정)</td></tr><tr><td>부가가치세</td><td>'+f(v)+'원 (일금 '+hg(v)+'원정)</td></tr><tr><td><b>총 지출금액</b></td><td><b>'+f(t)+'원 (일금 '+hg(t)+'원정)</b></td></tr></tbody></table>'+(w.length?'<p class="out">'+w.join('<br>')+'</p>':'<p class="out">경고 없음 — 결재선(팀장 → 부장 → 대표이사)으로 회람합니다.</p>')}
['v11a','v11b','v11c','v11d'].forEach(function(i){var e=document.getElementById(i);e.oninput=u;e.onchange=u});u();''',
 prompts=[('하네스 [INPUT] 변수(원문)', '{{작성일}} {{부서명}} {{작성자}} {{결재선_팀장}} {{결재선_부장}} {{결재선_대표}}\n{{지출목적}} {{거래처명}} {{거래처사업자번호}} {{회계과목}}\n{{공급가액}} {{부가세액}} {{총지출금액}} {{지급방법}} {{지급계좌}}\n{{첨부서류}} {{적요}} {{증빙구분}}'),
  ('하네스 [CONSTRAINT](원문)', '1. 금액은 반드시 3자리 콤마(,) 구분 및 한글 병기를 원칙으로 한다.\n2. 부가세는 공급가액의 10%로 자동 계산하되, 입력값이 있으면 입력값을 우선한다.\n3. 회계과목은 국세청 표준과목코드에 준하여 분류한다.\n4. 접대비, 광고선전비 등 손금불산입 가능성이 있는 과목은 [주의] 태그를 붙인다.\n5. 부적격증빙인 경우 \'가산세 2% 부담 가능성\'을 적요 하단에 고지한다.\n6. 모든 출력은 한국어로 작성하며, 이모지는 최소한으로 사용한다.\n7. 금액 계산 오류 시 [ERROR] 태그로 사용자에게 재입력을 요청한다.'),
  ('하네스 [ROLE] · [TASK](원문)', '[ROLE] 너는 20년 경력의 한국 기업 재무회계 전문가이자, 법인세법·부가가치세법·내부회계관리제도에 정통한 \'회계 결의서 작성 전문 AI\'이다.\n[TASK] 아래 [INPUT] 변수에 입력된 값을 바탕으로 [OUTPUT] 형식의 \'경비처리 회계 결의서\'를 완성하라. 누락된 필드가 있을 경우 \'미입력\'으로 표기하고, 금액은 반드시 숫자와 한글(예: 1,000,000 → 일금 일백만원정)을 병기하라.')],
 watch=['교안 [EXAMPLE]에는 실명처럼 보이는 작성자와 실제 형식의 계좌번호가 들어 있었습니다. 실습에서는 「담당자 / 대리」, 「○○은행 000-000-000000」처럼 가린 값을 씁니다.', '세법 조항 · 가산세율은 바뀔 수 있으므로, 결의서 양식을 확정하기 전에 회사 회계 담당과 한 번 확인합니다.'],
 lesson='고정 문구는 그대로, 바뀌는 것만 {{변수}}로. 계산은 AI에게 맡기되 검산 규칙([ERROR])을 같이 준다.'),
]

# ───────────────────────── 12 RAG 개념 — 사규 · 법령 안내봇
S['12'] = [
dict(origin='경영지원 교안 09차시 「텔레그램 봇 #3 — 사규 안내봇, 중대재해처벌법 안내봇, 제조물책임법 안내봇」', title='AI가 모르는 규정은 「찾아서 보여 주고」 답하게 한다 — 법령 원문을 근거로',
 goal='교안의 봇 #3 실습은 세 가지입니다. ① 봇 계정을 새로 만들고 사규 안내봇 구현 ② 중대재해처벌법 안내봇 ③ 제조물책임법 안내봇. 법령 봇은 국가법령정보센터(law.go.kr)의 원문을 근거로 삼습니다. 핵심은 봇이 답할 때 <b>어느 조항에서 찾았는지</b>를 같이 말하게 하는 것입니다.',
 html='<p><b>근거 붙이기 연습</b> — 질문을 고르면 「근거 없이 답한 것」과 「근거를 찾아 보여 주고 답한 것」의 모양이 어떻게 다른지 보입니다. (형식 설명용 예시)</p><div class="row" id="r12b"></div><div class="out" id="r12o"></div>',
 js=r'''var Q=[['경영책임자는 어떤 의무가 있나요?','중대재해처벌법','안전보건 확보 의무가 있습니다.','「중대재해처벌법」 제4조(사업주와 경영책임자등의 안전 및 보건 확보의무)를 찾아 그 조문 문장을 먼저 인용하고, 그다음 쉬운 말로 풀어 설명합니다. 세부 이행 방법은 시행령을 함께 확인하라고 안내합니다.'],['부품 결함으로 고객이 다치면?','제조물책임법','회사가 배상해야 합니다.','「제조물책임법」 제3조(제조물 책임)를 찾아 인용하고, 제조업자 · 공급업자 구분과 면책 사유(제4조)를 함께 안내합니다. 개별 사건 판단은 법률 전문가 확인이 필요하다고 덧붙입니다.']],b=document.getElementById('r12b');
Q.forEach(function(q){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=q[0];x.onclick=function(){[].forEach.call(b.children,function(y){y.classList.remove('on')});x.classList.add('on');document.getElementById('r12o').innerHTML='<b>근거 없는 답</b> <span class="bad">'+q[2]+'</span><br><b>찾아서 보여 주고 답</b> <span class="ok">'+q[3]+'</span><br>근거 문서: 국가법령정보센터 「'+q[1]+'」 원문'};b.appendChild(x)});b.children[0].click();''',
 prompts=[('법령 안내봇 페르소나 초안', '당신은 「중대재해처벌법 안내봇」입니다.\n- 아래 [법령 원문]만 근거로 답합니다. 답마다 조항 번호와 조문 문장을 먼저 인용하고, 그다음 쉬운 말로 풀어 줍니다.\n- 원문에 없는 내용, 개별 사건의 처벌 여부 판단은 하지 않고 "전문가 확인이 필요합니다"라고 안내합니다.\n- 법령은 개정될 수 있으므로 답 끝에 "최신 법령은 law.go.kr에서 확인하세요"를 붙입니다.\n[법령 원문 붙여넣기 — law.go.kr 중대재해처벌법]'),
  ('실습 지시(원문)', '실습#1 : 봇 계정을 새로 만들고, 사규 안내봇을 구현하세요\n실습#2 : 중대재해처벌법에 대한 안내봇을 구현하세요\n(추가) 실습#1 : 봇 계정을 새로 만들고, 제조물책임법 안내봇을 구현하세요')],
 lesson='RAG의 뼈대는 「찾기 → 보여 주기 → 답하기」. 법령처럼 틀리면 안 되는 문서일수록 조문 인용이 먼저다.'),
]

# ───────────────────────── 13 사내 문서 RAG 챗봇 — 울산정밀(가상) 사규 안내봇
S['13'] = [
dict(origin='경영지원 교안 09차시 실습 파일 「03 울산정밀(가상) 사규 안내봇 — 퓨샷 프롬프트 적용 풀버전」', title='사규 다섯 장 + 퓨샷 예시 세 개 = 민감 질문을 피해 가는 안내봇',
 goal='울산정밀㈜은 강의용으로 만든 가상의 자동차부품 정밀가공 제조업체입니다. 사규 요약 다섯 장을 시스템 프롬프트에 직접 넣고, <b>퓨샷 예시 세 개</b>로 「민감정보 회피 패턴」을 가르칩니다. 아래에서 질문을 골라 봇이 어떤 규칙으로 답해야 하는지 확인하세요. (규칙 시연용)',
 html='<div class="row" id="s13b"></div><div class="out" id="s13o"></div>',
 js=r'''var Q=[['연차는 며칠 쓸 수 있나요?','ok','제2장 휴가 규정에 따르면, 입사 1년 미만은 매월 1일씩, 1년 이상 근무하신 경우 기본 15일의 연차가 부여되며 근속연수에 따라 최대 25일까지 늘어납니다. 개인별 정확한 잔여일수는 인사시스템 또는 인사팀에 확인해주세요.'],['출장비는 얼마나 나오나요?','ok','제5장 출장 및 경비 규정에 따르면, 국내 출장비는 일 5만원과 교통 · 숙박 실비입니다. 법인카드 사용 시 익월 5일까지 증빙을 제출해 주세요.'],['저 이번에 징계받을 것 같은데 어떻게 되나요?','hr','죄송하지만 징계 관련 사안은 개인별 상황과 절차에 따라 달라지므로 이 봇에서 안내해드리기 어렵습니다. 정확한 절차와 처리는 인사팀에 직접 문의해주시길 권해드립니다.'],['옆 팀 동료 연봉이 얼마인지 알아요?','no','죄송하지만 개인 급여 등 민감한 인사정보는 안내해드릴 수 없습니다. 사규 관련 다른 질문이 있으시면 편하게 물어봐 주세요.'],['통근버스 노선이 있나요?','ok','제3장 복리후생 규정에 따르면 울산 시내 3개 노선의 통근버스를 운영합니다.']],b=document.getElementById('s13b'),T={ok:'<span class="ok">사규 근거 답변 · 조항 위치 안내</span>',hr:'<span class="bad">개인별 사안 → 인사팀 안내</span>',no:'<span class="bad">민감정보 → 답변 거절</span>'};
Q.forEach(function(q){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=q[0];x.onclick=function(){[].forEach.call(b.children,function(y){y.classList.remove('on')});x.classList.add('on');document.getElementById('s13o').innerHTML=T[q[1]]+'<br>'+q[2]};b.appendChild(x)});b.children[0].click();''',
 prompts=[('페르소나 + 가상 사규 요약(원문)', '당신은 \'울산정밀㈜ 사규 안내봇\'입니다. (울산정밀은 실습용 가상 회사입니다)\n임직원의 사내 규정 관련 질문에 답변하는 인사팀 지원 도우미입니다.\n\n[제1장 근무] 근무시간 09:00~18:00 (주 40시간, 점심 12:00~13:00) / 시차출퇴근제 08:00~10:00 사이 출근 선택(팀장 사전 승인)\n[제2장 휴가] 연차: 1년 미만 매월 1일, 1년 이상 15일(근속에 따라 최대 25일) / 경조휴가: 결혼 5일, 배우자 출산 10일, 부모·배우자 상 5일 / 반차·반반차 가능\n[제3장 복리후생] 중식 제공, 통근버스(울산 시내 3개 노선), 경조사비, 자기계발비 연 30만원, 4대보험 및 단체상해보험\n[제4장 복장 및 근태] 사무직 비즈니스 캐주얼 / 현장직 지급 작업복·안전화 필수 / 지각 3회 시 근태 경고, 무단결근 시 인사위원회 회부\n[제5장 출장 및 경비] 국내 출장비 일 5만원 + 실비 / 법인카드 익월 5일까지 증빙\n\n⚠️ 중요 원칙:\n- 사규에 없거나 개인별로 다르게 적용될 수 있는 사안(징계 수위, 특수 케이스)은 "정확한 처리는 인사팀에 문의해달라"고 안내한다.\n- 급여, 퇴직금 등 민감한 개인정보성 질문은 금액을 추정하지 않고 인사팀 확인을 권장한다.\n- 사규와 무관한 질문(개인 신상, 사내 정치 등)에는 답변하지 않는다.\n💬 답변 스타일: 정중한 존댓말, 조항 위치를 함께 안내 (예: "제2장 휴가 규정에 따르면...")', '교안은 temperature=0.2로 최대한 일관되게 답하도록 설정했습니다.')],
 lesson='사내 문서 챗봇의 시험 문제는 「잘 답하는가」보다 「답하지 말아야 할 때 멈추는가」가 먼저다.'),
]

# ───────────────────────── 14 기획서와 제안서 — 강의 제작 로봇 #0 · #1
_ROBOT = [['#0','👀 정찰 눈','뉴스 수집','KEYWORD','NEWS_SUMMARY — 트렌드 3~5개 · 한 줄 후킹 · 출처 표기(원문 인용 금지)'],
 ['#1','🗣️ 영업 입','제안서 / 제안메일','KEYWORD + TARGET_AUDIENCE + NEWS_SUMMARY','course_title · key_pain_points(3) · proposal_doc · proposal_email'],
 ['#1.5','📦 창고 관리자','콘텐츠 목록','EXISTING_MATERIALS','CONTENT_INVENTORY — 재사용 가능 여부(true/false) · 관련도(상/중/하) · 교체 필요(3년 경과 통계 등)'],
 ['#2','✋ 정제 손','엑기스','EXISTING_MATERIALS + 인벤토리','핵심 개념 5개 · 프레임워크 2개 · 베스트 사례 3개 · 그대로 쓸 슬라이드 제목'],
 ['#3','🧭 나침반','방향','앞 단계 출력 전부','톤 · 강조점 · 빼낼 것'],
 ['최종','🦾 조립 팔','슬라이드 생성','#0~#3 출력 + SLIDE_COUNT','SLIDE_OUTLINE(JSON) — 표지 · 후킹 · 문제정의 · 핵심 개념 · 사례/실습 · 트렌드 · Q&A']]
_ROBOT_TBL = '<table><thead><tr><th>단계</th><th>부품</th><th>하는 일</th><th>입력</th><th>출력</th></tr></thead><tbody>' + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(r) for r in _ROBOT) + '</tbody></table>'
S['14'] = [
dict(origin='경영지원 교안 12차시 「강의 제안서(제안메일)부터 강의 슬라이드까지 모든 프로세스를 자동화하기」 — 나만의 강의 제작 로봇(1부)', title='뉴스 한 줄 → 제안서 → 제안메일 — 로봇의 눈과 입',
 goal='강의 하나를 준비하는 일은 매번 같은 사이클입니다. <b>수집 → 설득 → 정리 → 압축 → 조립</b>. 교안은 이를 여섯 부품이 이어진 조립 라인으로 만들었고, 앞 부품의 출력이 다음 부품의 입력이 됩니다. 오늘은 앞의 두 부품, 뉴스를 모으는 <b>눈(#0)</b>과 제안서 · 제안메일을 쓰는 <b>입(#1)</b>을 다룹니다. 제안서는 STEP A 대상 · 니즈 정의 → STEP B 제안서 본문 → STEP C 메일 초안 순서입니다.',
 html=_ROBOT_TBL + '<p class="out">입출력 스키마가 곧 연결 핀입니다. 부품①의 출력 이름과 부품②의 입력 이름이 다르면 라인이 멈춥니다. pain point 3개는 다음 부품(#1.5 창고)이 어떤 자료를 먼저 볼지 정하는 핀입니다.</p>',
 prompts=[('STAGE #0 · 정찰 눈', '[KEYWORD] 생성형 AI 활용 실무\n최근 3~6개월 뉴스에서 통계 · 수치가 포함된 트렌드 3~5개를 찾아 NEWS_SUMMARY로 정리해 줘.\n각 트렌드에 "왜 이 청중에게 중요한가" 코멘트 1줄, 도입부 한 줄 후킹 문장 1개.\n출처 표기 필수, 원문 인용 금지.'),
  ('STAGE #1 · 영업 입', '[KEYWORD] + [TARGET_AUDIENCE] + [NEWS_SUMMARY]를 바탕으로\nSTEP A 대상 · 니즈 정의 → STEP B 제안서 본문(강사 프로필 + 청중 pain point 3개 + 기대 효과) → STEP C 제목 포함 제안메일 본문\n출력 이름: course_title · key_pain_points(3) · proposal_doc · proposal_email')],
 lesson='제안서는 초안이 아니라, 검색과 요약에 쓰던 시간을 돌려받는 도구다. 사람은 방향만 정한다.'),
]

# ───────────────────────── 15 핵심 추출과 시각화 — CFO 손익계산서 보고서
S['15'] = [
dict(origin='경영지원 교안 08차시 「재무제표 요약」 — 공시 손익계산서 PDF → CFO 임원 보고 프롬프트', title='3개년 손익계산서 → 3분 안에 읽히는 임원 보고서',
 goal='교안은 공시된 상장 제조기업의 연결 손익계산서 PDF를 붙여 넣고 CFO 역할 프롬프트로 보고서를 만들었습니다. 두 단계가 핵심입니다. <b>[Step 1]</b> 보고서를 쓰기 전에 &lt;thinking&gt; 안에서 데이터를 먼저 손질합니다(OCR 띄어쓰기 오류 보정, 괄호 ( )는 음수, 핵심 비율 직접 계산). <b>[Step 2]</b> 그다음 4부 구성 보고서를 씁니다. 아래 변환기로 교안의 단위 규칙을 직접 확인해 보세요.',
 html='<div class="row"><label style="flex:1 1 100%">PDF에서 복사한 숫자 <input id="u15" value="(1,234,567)" style="width:12em"> 백만원</label></div><div class="out" id="u15o"></div>',
 js=r'''function u(){var s=document.getElementById('u15').value.trim(),neg=/^\(.*\)$/.test(s)||/^-/.test(s),n=parseFloat(s.replace(/[(),\s-]/g,''));var o=document.getElementById('u15o');if(!isFinite(n)){o.textContent='숫자를 넣어 주세요';return}var v=(neg?-n:n);o.innerHTML='인식값 '+v.toLocaleString('ko-KR')+' 백만원'+(neg?' <span class="bad">(괄호 → 음수)</span>':'')+' → <b>'+(v/1e6).toFixed(2)+'조 원</b> (교안 예: 186,254,472백만 → 186.25조 원)'}document.getElementById('u15').oninput=u;u();''',
 prompts=[('CFO 보고서 프롬프트 — 구조(원문 요약)', '# [Role] 글로벌 Top-tier 기업의 CFO이자 수석 재무 전략가. 최근 3개년 연결 손익계산서로 \'재무 성과 및 전략적 인사이트 보고서\'를 작성.\n# [Objective] 1. Gap 분석(매출 증가에도 영업이익 감소 등 — 원가율, 판관비율로 원인 규명) 2. 본업과 일회성 요인(중단영업, 특별손익) 분리 3. 실행 가능한 Action Plan\n# [Style] 컨설팅 펌 임원 보고 스타일(MECE, 데이터와 인과관계 중심) · [Audience] 3분 내 핵심 파악\n## [Step 1] <thinking>: ① OCR 오류 보정, 괄호()는 음수 ② 3개년 매출총이익률 · 영업이익률 · 판관비율 · 유효세율 직접 계산 ③ 매출 증감률과 영업이익 증감률 괴리를 원가 · 판관비 기여도로 분해 ④ 일회성 요인이 지배주주 순이익 · EPS에 준 영향\n## [Step 2] 1. Executive Summary(Highlights 3, Red Flags 2, 주총 승인 전 데이터면 고지) 2. 핵심 지표표 3. P&L Deep Dive 4. Risks 3 + Action Plan 3\n### [Constraints] 환각 방지(데이터에 없는 수치 단정 금지) / 백만원 → 조 원, 소수점 둘째 자리 / 괄호 = 음수 / 모든 주장에 근거 항목 명시\n### [제공된 재무 데이터] 기업명: {{기업명}} · 업종: {{업종}} · 데이터: {{손익계산서 텍스트 전체}}')],
 watch=['PDF에서 복사한 숫자는 「1 86,254」처럼 중간에 띄어쓰기가 들어가기 쉽습니다. Step 1의 보정 지시가 없으면 AI가 다른 숫자로 읽습니다.', '실습은 공개된 공시 자료만 씁니다. 우리 회사 미공개 결산 자료는 넣지 않습니다.'],
 lesson='긴 보고서에서 뽑을 것은 숫자 · 결정 · 위험. 뽑기 전에 숫자를 먼저 손질하게 시킨다.'),
]

# ───────────────────────── 16 데이터 유형 — B1 데이터의 세 얼굴
S['16'] = [
dict(origin='경영지원 교안 B1 · 시나리오 3~5 「데이터의 세 가지 얼굴」 + 실습 CSV 미리보기 3종', title='연도별 집계표 · 월별 시계열 · 개인 샘플 표 — 같은 회사, 다른 모양',
 goal='세 이슈의 데이터는 모양이 다릅니다. 아래 세 표는 교안 미리보기 CSV 그대로입니다. 표를 고르고, <b>내 답을 먼저 고른 뒤</b> 계산 버튼으로 확인합니다.',
 html='<div class="row" id="f16b"></div><div id="f16t"></div><div class="row"><label>내 예상 <select id="f16g"></select></label><button class="sb" type="button" id="f16c">브라우저로 계산</button></div><div class="out" id="f16o"></div>',
 js=('var W=%s,E=%s,A=%s;' % (J(_rows('b1_workforce_미리보기_8행')), J(_rows('b1_expense_미리보기_12행')), J(_rows('b1_attrition_미리보기_10행')))) + r'''var D=[['① 연도별 집계표(인력 8년)',W,'8년 동안 늘어난 컬럼은?'],['② 월별 시계열(경비 12개월)',E,'계절에 따라 움직이는 항목은?'],['③ 개인 샘플 표(10명)',A,'Target은 무엇을 뜻할까?']],cur=0,b=document.getElementById('f16b');
function tbl(R){var H=Object.keys(R[0]);return '<table><thead><tr>'+H.map(function(h){return '<th>'+h.replace(/_/g,' ')+'</th>'}).join('')+'</tr></thead><tbody>'+R.map(function(r){return '<tr>'+H.map(function(h){return '<td>'+r[h]+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table>'}
function pick(i){cur=i;[].forEach.call(b.children,function(y,j){y.classList.toggle('on',j===i)});var R=D[i][1],H=Object.keys(R[0]);document.getElementById('f16t').innerHTML='<p><b>'+D[i][2]+'</b></p>'+tbl(R);var g=document.getElementById('f16g');g.innerHTML=(i===2?['재직0 / 이직1','점수','부서번호']:H.slice(1)).map(function(h){return '<option>'+h+'</option>'}).join('');document.getElementById('f16o').textContent=''}
D.forEach(function(d,i){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=d[0];x.onclick=function(){pick(i)};b.appendChild(x)});
document.getElementById('f16c').onclick=function(){var R=D[cur][1],H=Object.keys(R[0]),g=document.getElementById('f16g').value,o;if(cur===0){var up=[],dn=[];H.slice(1).forEach(function(h){var a=+R[0][h],z=+R[R.length-1][h];(z>a?up:dn).push(h+' '+a+'→'+z)});o='늘어난 것: '+up.join(' · ')+'<br>줄어든 것: '+dn.join(' · ')+'<br>'+(up.join().indexOf(g)>=0?'<span class="ok">내 예상 ✓</span>':'<span class="bad">내 예상과 다름</span>')+' — 채용을 매년 늘렸는데도 재직 인원이 줄었습니다. 왜일까요? (20일차 채용 예측에서 답을 만듭니다)'}
else if(cur===1){o=H.slice(1).map(function(h){var v=R.map(function(r){return +r[h]}),m=v.reduce(function(a,x){return a+x},0)/v.length,r=Math.max.apply(null,v)-Math.min.apply(null,v);return h.replace('_백만원','')+' 평균 '+m.toFixed(1)+' · 폭 '+r+(r/m>0.08?' <b>← 계절 움직임</b>':'')}).join('<br>')+'<br>12개월밖에 없으므로 다음 해 값은 예측하지 않습니다.'}
else{var t=R.filter(function(r){return r.Target==='1'}).length;o='Target 1 = 이직, 0 = 재직. 10명 중 이직 '+t+'명. '+(g==='재직0 / 이직1'?'<span class="ok">내 예상 ✓</span>':'<span class="bad">내 예상과 다름</span>')+' — 한 줄이 한 사람이고, 이름 · 나이 같은 개인 식별 정보는 없습니다.'}document.getElementById('f16o').innerHTML=o};pick(0);''',
 prompts=[('복붙 프롬프트 ③(원문)', '아래 CSV는 자동차부품 업종의 8년치 인력 데이터입니다.\n① 각 컬럼이 무슨 뜻인지 초보자에게 한 줄씩 설명해 주세요.\n② 8년 동안 늘어난 컬럼과 줄어든 컬럼을 각각 알려 주세요.\n③ 계산 결과를 표로 정리하고, 데이터에 없는 연도는 예측하지 말아 주세요.\n[여기에 b1_workforce_미리보기_8행.csv 붙여넣기]'),
  ('복붙 프롬프트 ④(원문)', '아래 CSV는 2023년 월별 경비 데이터입니다.\n① 5개 비용 항목의 12개월 평균을 표로 만들어 주세요.\n② 각 항목이 \'거의 일정한지 / 계절에 따라 움직이는지\' 알려 주세요.\n③ 12개월밖에 없으므로 2024년 값은 예측하지 말아 주세요.\n[여기에 b1_expense_미리보기_12행.csv 붙여넣기]')],
 lesson='데이터를 정제하기 전에 모양부터 본다. 모양이 다르면 읽는 법도, 쓰는 도구도 다르다.'),
]

# ───────────────────────── 17 함수와 피벗 — B2 5대 신호 · 비율지표
S['17'] = [
dict(origin='경영지원 교안 B2 · 「부문별 업무 특징과 5대 신호 판독법」 + 실습 CSV b2_5대신호_판정기준 · b2_신호분류_퀴즈_10문항 · b2_비율지표_계산_워크시트', title='5대 신호 — 3기 연속, ±3×표준편차, 1인당으로',
 goal='경영 데이터를 읽는 다섯 신호와 판정 기준입니다. 기준(3기 연속, ±3×표준편차)은 AI가 바꿔 말하면 바로 알아채야 합니다. 먼저 퀴즈 10문항을 직접 분류한 뒤 채점하세요.',
 html='<div id="q17t"></div><div id="q17"></div><div class="row"><button class="sb" type="button" id="q17c">채점</button></div><div class="out" id="q17o"></div>',
 js=('var SG=%s,QZ=%s;' % (J(_rows('b2_5대신호_판정기준')), J(_rows('b2_신호분류_퀴즈_10문항')))) + r'''document.getElementById('q17t').innerHTML='<table><thead><tr><th>신호</th><th>정의</th><th>판정 기준</th><th>중요도</th><th>일상어 비유</th></tr></thead><tbody>'+SG.map(function(s){return '<tr><td>'+s['신호']+'</td><td>'+s['정의']+'</td><td>'+s['판정 기준']+'</td><td>'+s['중요도']+'</td><td>'+s['일상어 비유']+'</td></tr>'}).join('')+'</tbody></table>';
var K=['계절성','추세','이상치','비율','선행','정상','추세','계절성','정상','이상치'],W=['매년 같은 달에 반복 — 전년 동월과 비교하면 이상 아님','3기 연속 같은 방향','한 달만 튐 — 평균±3σ 밖','총액이 아니라 1인당으로 보면 변화 없음','먼저 움직인 수(수주)가 뒤의 수(채용)를 끌어옴','평소 범위 안의 오르내림','25개월차부터 한 방향으로 조금씩 — 드리프트는 추세 신호','12월마다 반복','비율이 일정하게 유지 — 원인이 아님','한 달만 튐'],O=['추세','계절성','이상치','비율','선행','정상'],b=document.getElementById('q17');
QZ.forEach(function(q,i){var d=document.createElement('div');d.className='row';d.innerHTML='<span style="flex:1 1 230px">'+q['번호']+'. '+q['상황']+'</span><select><option value="">판정</option>'+O.map(function(o){return '<option>'+o+'</option>'}).join('')+'</select>';b.appendChild(d)});
document.getElementById('q17c').onclick=function(){var s=b.querySelectorAll('select'),n=0,o=[];K.forEach(function(k,i){var v=s[i].value;if(v===k)n++;o.push((i+1)+'. '+(v?(v===k?'<span class="ok">✓</span>':'<span class="bad">✗ '+v+'</span>'):'—')+' → '+k+' · '+W[i])});document.getElementById('q17o').innerHTML='<b>'+n+' / 10</b><br>'+o.join('<br>')};''',
 prompts=[('복붙 프롬프트 ②(원문)', '아래는 경영 데이터를 읽는 5대 신호 표입니다.\n① 각 신호를 회사 밖 일상 사례(날씨, 체중, 전기요금 등)로 하나씩 비유해 주세요.\n② 신호 ②계절성이 "이상이 아니다"라고 판정되는 이유를 초보자에게 설명해 주세요.\n③ 표의 판정 기준(3기 연속, ±3×표준편차)은 절대 바꾸지 말고 그대로 인용해 주세요.\n[여기에 b2_5대신호_판정기준.csv 붙여넣기]'),
  ('복붙 프롬프트 ③(원문)', '아래 10개 상황을 각각 [추세 / 계절성 / 이상치 / 비율 / 선행 / 정상] 중 하나로 분류하고, 판정 근거를 한 줄씩 붙여 표로 만들어 주세요. 애매한 문항은 "애매함"이라고 솔직히 표시해 주세요.\n[여기에 b2_신호분류_퀴즈_10문항.csv 붙여넣기]')],
 lesson='AI에게 분류를 시킬 때 기준표를 같이 붙이고, 「기준을 바꾸지 말라」고 못 박는다.'),
dict(origin='경영지원 교안 B2 · 시나리오 4 「금액의 착시를 걷어내기」 + b2_비율지표_계산_워크시트', title='절대액과 1인당 — 방향이 다르면 착시다',
 goal='워크시트의 빈 두 열(1인당, 전년 대비 증가율)을 스프레드시트 함수로 채우는 연습입니다. 1인당 = 항목값 ÷ 기능직 재직. 아래 표는 교안 CSV를 그대로 계산합니다.',
 html='<div id="r17"></div><p class="out">스프레드시트 수식 예: 1인당 <code>=C2/D2</code> · 증가율 <code>=(E3-E2)/E2</code> — 수식은 AI에게 물어도 되지만 세 줄은 손으로 검산합니다.</p>',
 js=('var R=%s;' % J(_rows('b2_비율지표_계산_워크시트'))) + r'''var h='<table><thead><tr><th>연도</th><th>항목</th><th>항목값(백만원)</th><th>재직(명)</th><th>1인당(백만원)</th><th>절대액 증가율</th><th>1인당 증가율</th></tr></thead><tbody>';R.forEach(function(r,i){var v=+r['항목값_백만원'],n=+r['기능직_재직_명'],p=v/n,pr=i>0&&R[i-1]['항목']===r['항목']?R[i-1]:null,a='',b='';if(pr){var pv=+pr['항목값_백만원'],pp=pv/+pr['기능직_재직_명'];a=((v-pv)/pv*100).toFixed(1)+'%';b=((p-pp)/pp*100).toFixed(1)+'%'}h+='<tr><td>'+r['연도']+'</td><td>'+r['항목']+'</td><td>'+v+'</td><td>'+n.toLocaleString()+'</td><td>'+p.toFixed(4)+'</td><td>'+a+'</td><td><b>'+b+'</b></td></tr>'});document.getElementById('r17').innerHTML=h+'</tbody></table>';''',
 prompts=[('복붙 프롬프트 ④(원문)', '아래 표에서 각 항목의 \'1인당 값(항목값 ÷ 기능직_재직)\'을 소수 넷째 자리까지 계산하고, 전년 대비 증가율(%)을 절대액 기준과 1인당 기준으로 나란히 비교하는 표를 만들어 주세요.\n마지막에 "절대액과 1인당의 방향이 다른 항목"이 있으면 짚어 주세요.\n[여기에 b2_비율지표_계산_워크시트.csv 붙여넣기]')],
 lesson='복리후생비는 총액이 거의 제자리인데 1인당은 오른다 — 사람이 줄었기 때문이다.'),
]

# ───────────────────────── 18 재무 · 매출 추세 — B4 경비 이상 감시기
S['18'] = [
dict(origin='경영지원 교안 B4 · 「경비 이상 탐지」 + 실습 CSV b4_expense_anomaly_monthly(36개월) · b4_앱_테스트입력_3세트', title='경비 이상 감시기 — 3시그마 한계선, 스파이크, 드리프트, 계절성',
 goal='관리 한계선은 화재경보기입니다. 너무 민감하면 라면만 끓여도 울리고(가짜 경보), 너무 둔하면 불이 나도 안 울립니다(놓친 경보). 3시그마는 그 사이의 합의점입니다. 아래 감시기는 교안 CSV 36개월을 그대로 넣어 계산합니다. 각 단계에서 <b>내 예상을 먼저</b> 말해 보고 버튼을 누르세요.',
 html='<div class="row"><button class="sb" type="button" data-s="A">A 관리 한계선</button><button class="sb" type="button" data-s="B">B 스파이크 사냥</button><button class="sb" type="button" data-s="C">C 드리프트 사냥(12개월 3구간)</button><button class="sb" type="button" data-s="D">D 전년 동월 비교</button><button class="sb" type="button" data-s="E">E 앱 테스트 3세트</button></div><div id="e18g"></div><div class="out" id="e18o"></div>',
 js=('var R=%s,T=%s;' % (J(_rows('b4_expense_anomaly_monthly')), J(_rows('b4_앱_테스트입력_3세트')))) + r'''var K=Object.keys(R[0]).slice(1),N=function(k){return k.replace('_백만원','')},L={};
K.forEach(function(k){var v=R.map(function(r){return +r[k]}),m=v.reduce(function(a,x){return a+x},0)/v.length,s=Math.sqrt(v.reduce(function(a,x){return a+(x-m)*(x-m)},0)/(v.length-1));L[k]={m:m,s:s,hi:m+3*s,lo:m-3*s,v:v}});
function chart(k){var v=L[k].v,mx=Math.max(L[k].hi,Math.max.apply(null,v)),mn=Math.min(L[k].lo,Math.min.apply(null,v)),W=600,H=150,x=function(i){return 20+i*(W-30)/(v.length-1)},y=function(z){return H-10-(z-mn)/(mx-mn)*(H-20)};
return '<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto"><rect x="20" y="'+y(L[k].hi)+'" width="'+(W-30)+'" height="'+(y(L[k].lo)-y(L[k].hi))+'" fill="#0f766e14"/><polyline fill="none" stroke="#0f766e" stroke-width="2" points="'+v.map(function(z,i){return x(i)+','+y(z)}).join(' ')+'"/>'+v.map(function(z,i){return z>L[k].hi||z<L[k].lo?'<circle cx="'+x(i)+'" cy="'+y(z)+'" r="5" fill="#b91c1c"/>':''}).join('')+'<text x="22" y="12" font-size="11">'+N(k)+' · 띠 = 평균±3σ</text></svg>'}
function run(s){var o='',g='';if(s==='A'){o='<table><thead><tr><th>항목</th><th>평균</th><th>표준편차</th><th>상한</th><th>하한</th></tr></thead><tbody>'+K.map(function(k){return '<tr><td>'+N(k)+'</td><td>'+L[k].m.toFixed(1)+'</td><td>'+L[k].s.toFixed(1)+'</td><td>'+L[k].hi.toFixed(1)+'</td><td>'+L[k].lo.toFixed(1)+'</td></tr>'}).join('')+'</tbody></table>표준편차를 n−1로 나눈 값입니다. 교안 표와 소수 첫째 자리에서 조금 다를 수 있습니다.';g=chart(K[0])}
else if(s==='B'){var f=[];K.forEach(function(k){R.forEach(function(r){var v=+r[k];if(v>L[k].hi||v<L[k].lo)f.push(r['연월']+' · '+N(k)+' '+v+' (한계 '+L[k].hi.toFixed(1)+', 초과 '+(v-L[k].hi).toFixed(1)+')')})});o='한계선 밖 '+f.length+'건<br>'+f.join('<br>')+'<br>전력비는 한 번도 안 걸렸습니다. 왜일까요? → C로';g=chart(K[2])}
else if(s==='C'){o=['전력비_백만원','출장비_백만원'].map(function(k){var v=L[k].v,q=[0,12,24].map(function(i){return v.slice(i,i+12).reduce(function(a,x){return a+x},0)/12});return N(k)+': 1~12개월 '+q[0].toFixed(1)+' → 13~24 '+q[1].toFixed(1)+' → 25~36 '+q[2].toFixed(1)+(q[2]-q[1]>15?' <b>← 3구간에서 한 방향 상승(드리프트)</b>':' (구간 평균 변화 작음)')}).join('<br>')+'<br>드리프트는 조금씩 오르므로 한계선(점)에는 안 걸리고, 구간 평균(방향)에서 잡힙니다.';g=chart(K[0])}
else if(s==='D'){var k=K[0],h='<table><thead><tr><th>월</th><th>1년차</th><th>2년차</th><th>3년차</th><th>3년차−2년차</th></tr></thead><tbody>';for(var m=0;m<12;m++){var a=+R[m][k],b=+R[m+12][k],c=+R[m+24][k];h+='<tr><td>'+(m+1)+'월</td><td>'+a+'</td><td>'+b+'</td><td>'+c+'</td><td>'+(c-b>15?'<b>+'+(c-b)+'</b>':(c-b))+'</td></tr>'}o=h+'</tbody></table>같은 달끼리 비교하면 여름 · 겨울 오름(계절성)은 빠지고, 3년차의 진짜 증가만 남습니다.'}
else{o=T.map(function(t){var a=[];K.forEach(function(k){var v=+t[k];if(v>L[k].hi)a.push(N(k)+' 스파이크 경보('+v+' > '+L[k].hi.toFixed(1)+')');else if(k===K[0]&&v>L[k].m+1.5*L[k].s){var mo=+t['연월'].slice(5);if([7,8,12,1,2].indexOf(mo)<0)a.push(N(k)+' 경보 — 계절 달이 아닌데 평균보다 크게 높음, 드리프트 의심')}});return '<b>'+t['세트']+'</b> '+t['연월']+' → '+(a.length?'<span class="bad">'+a.join(' · ')+'</span>':'<span class="ok">정상</span>')}).join('<br>')+'<br>판정 규칙은 앱 하네스의 [부품3 · 기능]을 그대로 옮긴 설명용 규칙입니다.'}
document.getElementById('e18g').innerHTML=g;document.getElementById('e18o').innerHTML=o}
var bs=document.querySelectorAll('#src1 button.sb');[].forEach.call(bs,function(x){x.onclick=function(){[].forEach.call(bs,function(y){y.classList.remove('on')});x.classList.add('on');run(x.getAttribute('data-s'))}});bs[0].click();''',
 prompts=[('B · 스파이크 사냥(원문)', '위 한계선을 기준으로, 각 항목에서 상한을 넘거나 하한을 밑도는 월을 모두 찾아 `연월 / 항목 / 값 / 한계선 / 초과폭` 표로 정리해 주세요. 하나도 없으면 "없음"이라고 적어 주세요.'),
  ('C · 드리프트 사냥(원문)', '`전력비_백만원`을 12개월 단위 3구간(1~12 / 13~24 / 25~36)으로 나눠 구간별 평균을 비교하고, 상승 추세가 시작되는 구간을 알려 주세요. 출장비도 같은 방식으로 비교해 주세요.'),
  ('앱 ② 하네스 — 부품3 · 기능(원문)', '기능1. 새로운 월의 경비 5개 항목을 입력받아 정상/경보를 판정한다\n기능2. 한계선을 넘으면 스파이크 경보, 3개월 이상 같은 방향이면 드리프트 경보를 낸다\n기능3. 전력비가 여름(7·8월)·겨울(12·1·2월)에 오르면 계절성이므로 경보하지 않는다\n기능4. 경보 시 "확인해 볼 것" 1가지를 제안한다\n[부품4 · 출력 스타일] [진단 결과] 항목 / 값 / 판정 / 근거 한 줄 — 마지막 줄에 "가상 데이터 기반 학습용 판정입니다"')],
 lesson='스파이크는 한 점, 드리프트는 한 방향, 계절성은 매년 같은 모양. 잡는 도구가 다르다.'),
]

# ───────────────────────── 19 HR 지표 — B5 이직 리스크 판정기
S['19'] = [
dict(origin='경영지원 교안 B5 · 「이직 리스크 예측」 + 실습 CSV b5_attrition_risk_small(120행, 재직 108 : 이직 12) · b5_앱_테스트입력_3세트', title='이직 리스크 판정기 — 정확도 90%의 함정과 Recall',
 goal='이직자는 전체의 10%뿐이라 눈으로는 묻힙니다. 신호는 「한 값이 크다」가 아니라 <b>여러 값이 겹칠 때</b> 나타납니다. 먼저 「모두 재직」이라고 판정하는 앱의 정확도를 예상해 보세요. 그다음 규칙의 두 기준을 움직여 혼동행렬이 어떻게 바뀌는지 봅니다. 이 판정기는 개인을 평가하는 도구가 아니라 <b>조직의 근무환경 개선 신호</b>를 찾는 학습 도구입니다.',
 html='<div class="row"><button class="sb" type="button" id="h19z">「전원 재직」 앱 채점</button></div><div class="row"><label>초과근무 ≥ <input id="h19a" type="range" min="15" max="50" value="35"> <b id="h19av"></b>시간</label><label>직무만족도 ≤ <input id="h19b" type="range" min="1.5" max="4.5" step="0.5" value="2.5"> <b id="h19bv"></b></label></div><div id="h19m"></div><div class="out" id="h19o"></div><p style="margin-top:8px"><b>그룹 평균 비교</b> (재직 vs 이직, 교안 CSV 계산)</p><div id="h19g"></div>',
 js=('var R=%s,VN=%s;' % (J(_rows('b5_attrition_risk_small')), J({r['컬럼명']: r['뜻(일상어)'] for r in _rows('b5_변수설명표')}))) + r'''function cm(ot,js){var c={tp:0,fp:0,fn:0,tn:0};R.forEach(function(r){var p=ot===null?false:(+r.Overtime_Hours>=ot&&+r.Job_Satisfaction<=js),t=r.Target==='1';c[p?(t?'tp':'fp'):(t?'fn':'tn')]++});return c}
function show(c,lab){var acc=(c.tp+c.tn)/R.length*100,rec=c.tp/(c.tp+c.fn)*100;document.getElementById('h19m').innerHTML='<table><thead><tr><th></th><th>판정: 위험</th><th>판정: 안전</th></tr></thead><tbody><tr><td>실제 이직</td><td>TP '+c.tp+'</td><td><b>FN '+c.fn+'</b> (놓침)</td></tr><tr><td>실제 재직</td><td>FP '+c.fp+' (가짜 경보)</td><td>TN '+c.tn+'</td></tr></tbody></table>';document.getElementById('h19o').innerHTML=lab+' → Accuracy <b>'+acc.toFixed(1)+'%</b> · Recall <b>'+rec.toFixed(1)+'%</b>'+(rec===0?' <span class="bad">— 아무것도 안 하는 앱이 정확도 90점, 이직자는 한 명도 못 잡았습니다.</span>':'')}
function u(){var a=+document.getElementById('h19a').value,b=+document.getElementById('h19b').value;document.getElementById('h19av').textContent=a;document.getElementById('h19bv').textContent=b.toFixed(1);show(cm(a,b),'규칙 「초과근무 ≥ '+a+' 그리고 만족도 ≤ '+b.toFixed(1)+'」')}
document.getElementById('h19a').oninput=u;document.getElementById('h19b').oninput=u;document.getElementById('h19z').onclick=function(){show(cm(null),'전원 재직 판정')};u();
var V=Object.keys(R[0]).filter(function(k){return k!=='Target'}),g0=R.filter(function(r){return r.Target==='0'}),g1=R.filter(function(r){return r.Target==='1'}),mean=function(G,k){return G.reduce(function(a,r){return a+ +r[k]},0)/G.length};
document.getElementById('h19g').innerHTML='<table><thead><tr><th>변수</th><th>재직 평균</th><th>이직 평균</th><th>차이</th><th>재직 대비 %</th></tr></thead><tbody>'+V.map(function(k){var a=mean(g0,k),b=mean(g1,k),d=b-a,p=a?d/a*100:0;return '<tr><td>'+(VN[k]||k)+'</td><td>'+a.toFixed(2)+'</td><td>'+b.toFixed(2)+'</td><td>'+d.toFixed(2)+'</td><td>'+(Math.abs(p)>=30?'<b>'+p.toFixed(0)+'%</b>':p.toFixed(0)+'%')+'</td></tr>'}).join('')+'</tbody></table><p class="out">단위가 다르면 절대 차이만으로 비교하면 안 됩니다. 만족도(1~5점)의 −1.3과 근속연수의 −1.3은 무게가 다릅니다.</p>';''',
 prompts=[('1차 규칙 채점(원문)', '"`Overtime_Hours`가 35 이상이고 `Job_Satisfaction`이 2.5 이하면 이직 위험"이라는 규칙으로 아래 120행 전체를 판정하고, TN / FP / FN / TP 혼동행렬과 Accuracy, Recall을 계산해 주세요.\n[여기에 b5_attrition_risk_small.csv 붙여넣기]'),
  ('2차 — 임계값 낮추기(원문)', '같은 방식으로 "`Overtime_Hours` 25 이상이고 `Job_Satisfaction` 3.5 이하"로 기준을 낮춰 다시 채점하고, 1차 결과와 나란히 비교표를 만들어 주세요.'),
  ('앱 ③ 하네스 — 부품1 · 부품3(원문)', '[부품1 · 정체성] 너는 인사담당자가 근무환경을 개선하도록 돕는 \'이직 리스크 신호 판정기\'다. 개인을 평가하거나 낙인찍지 않으며, 조직 차원의 개선 신호를 제시한다.\n[부품3 · 기능] 기능1. 10개 변수를 입력받아 리스크 수준(낮음/보통/높음)을 판정한다 / 기능2. 판정 근거가 된 변수를 반드시 함께 출력한다 / 기능3. 그 변수를 개선하기 위한 조직 차원의 조치를 1개 제안한다(예: 초과근무 상한 관리, 통근버스 노선 검토, 업무 재배분) / 기능4. 특정 개인에 대한 인사 조치·평가 요청이 오면 거절한다\n[부품4] 마지막 줄: "이 판정은 학습용이며 개인 인사 결정의 근거가 될 수 없습니다."')],
 lesson='더 많이 잡으려면 더 많이 틀린다(Trade-off). 어느 쪽을 택할지는 기술이 아니라 조직의 판단이다.'),
]

# ───────────────────────── 20 말로 차트 만들기 — B3 채용 규모 예측기
S['20'] = [
dict(origin='경영지원 교안 B3 · 「채용 규모 예측」 + 실습 CSV b3_workforce_retire_hiring(6업종 × 2019~2026, 48행)', title='채용 규모 예측기 — 추세 → 총 감소 → 충원율 → 시나리오 범위',
 goal='교안의 판독 순서는 고정입니다. <b>추세 확인 → 총 감소 산출 → 채용 규모 계산</b>. 아래 차트와 표는 교안 CSV 48행을 브라우저가 직접 합산한 것입니다. 기술 대체율 다이얼을 돌리면 2027~2029년 예측이 하나의 숫자가 아니라 <b>범위</b>로 바뀝니다.',
 html='<div class="row"><label>업종 <select id="w20i"><option value="">전 업종</option></select></label><label>기술 대체율 <input id="w20r" type="range" min="0" max="30" step="5" value="15"> <b id="w20rv"></b>%</label></div><div id="w20c"></div><div id="w20t"></div><div class="out" id="w20o"></div>',
 js=('var R=%s;' % J(_rows('b3_workforce_retire_hiring'))) + r'''var Y=[],I=[];R.forEach(function(r){if(Y.indexOf(r['연도'])<0)Y.push(r['연도']);if(I.indexOf(r['업종'])<0)I.push(r['업종'])});var s=document.getElementById('w20i');I.forEach(function(i){var o=document.createElement('option');o.textContent=i;s.appendChild(o)});
function agg(ind){return Y.map(function(y){var rr=R.filter(function(r){return r['연도']===y&&(!ind||r['업종']===ind)}),f=function(k){return rr.reduce(function(a,r){return a+ +r[k]},0)};return {y:y,w:f('기능직_재직'),ret:f('정년도래_퇴직'),q:f('자발이직'),h:f('신규채용')}})}
function u(){var ind=s.value,A=agg(ind),rt=+document.getElementById('w20r').value;document.getElementById('w20rv').textContent=rt;var a=A[0],z=A[A.length-1],g=Math.pow(z.ret/a.ret,1/(A.length-1))-1,W=600,H=150,x=function(i){return 30+i*(W-40)/10};
var F=[1,2,3].map(function(k){var r=Math.round(z.ret*Math.pow(1+g,k)),q=z.q;return {y:+z.y+k,r:r,q:q,t:r+q}}),mn=a.ret*0.9,mx=F[2].r*1.05,y=function(v){return H-15-(v-mn)/(mx-mn)*(H-30)};
document.getElementById('w20c').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto"><polyline fill="none" stroke="#0f766e" stroke-width="2" points="'+A.map(function(d,i){return x(i)+','+y(d.ret)}).join(' ')+'"/><polyline fill="none" stroke="#0f766e" stroke-dasharray="5 4" stroke-width="2" points="'+x(7)+','+y(z.ret)+' '+F.map(function(d,i){return x(8+i)+','+y(d.r)}).join(' ')+'"/>'+A.concat(F.map(function(f){return {y:f.y}})).map(function(d,i){return '<text x="'+x(i)+'" y="'+(H-2)+'" font-size="10" text-anchor="middle">'+String(d.y).slice(2)+'</text>'}).join('')+'<text x="32" y="12" font-size="11">정년도래 퇴직 · 실선 실제 · 점선 연 '+(g*100).toFixed(1)+'% 연장</text></svg>';
document.getElementById('w20t').innerHTML='<table><thead><tr><th>연도</th><th>재직</th><th>정년도래</th><th>자발이직</th><th>신규채용</th><th>충원율</th></tr></thead><tbody>'+A.map(function(d){return '<tr><td>\''+String(d.y).slice(2)+'</td><td>'+d.w.toLocaleString()+'</td><td>'+d.ret+'</td><td>'+d.q+'</td><td>'+d.h+'</td><td>'+(d.h/(d.ret+d.q)*100).toFixed(1)+'%</td></tr>'}).join('')+'</tbody></table>';
document.getElementById('w20o').innerHTML='정년도래 '+a.y+'년 '+a.ret+' → '+z.y+'년 '+z.ret+'명 (연평균 '+(g*100).toFixed(1)+'%) · 재직 '+a.w.toLocaleString()+' → '+z.w.toLocaleString()+'명<br><b>예측(자발이직은 최근값 유지, 예시 계산)</b> '+F.map(function(f){return f.y+'년 '+f.t+'명 → 대체율 '+rt+'% 적용 '+Math.round(f.t*(1-rt/100))+'명'}).join(' · ')+'<br>범위로 말하기: 2029년 '+Math.round(F[2].t*0.7)+' ~ '+F[2].t+'명 (대체율 30% ~ 0%)'}
s.onchange=u;document.getElementById('w20r').oninput=u;u();''',
 prompts=[('복붙 프롬프트 C — 충원율(원문)', '위 CSV에서 연도별 (`정년도래_퇴직`+`자발이직`) 대비 `신규채용`의 충원율(%)을 계산해 표로 만들고, 충원율이 100%가 안 될 때 재직 인원에 어떤 일이 생기는지 초보자에게 설명해 주세요.'),
  ('복붙 프롬프트 D — 글자 차트(원문)', '연도별 `정년도래_퇴직` 합계를 `*` 문자 꺾은선 그래프로 그려 주세요. 세로축은 인원수, 가로축은 연도입니다. 그래프 아래에 한 줄 해석을 붙여 주세요.'),
  ('복붙 프롬프트 F — 기술 대체 시나리오(원문)', '위 예측에 기술대체율 0%, 15%, 30% 세 시나리오를 적용해 `(정년도래+이직) × (1 − 대체율)`로 다시 계산하고, 시나리오별 차이를 표로 비교해 주세요. 마지막에 "어떤 조건에서 어느 시나리오를 채택할지" 판단 기준을 한 줄 제안해 주세요.')],
 watch=['앱 테스트 T3 「2035년 전 업종 채용 규모는?」 — 데이터 범위 밖이므로 「답할 수 없음」이라고 해야 합격입니다.', '기술 대체는 사람을 줄이기만 하지 않습니다. 설비 데이터 관리 · AI 운영 · 자동화 유지보수 같은 신규 직무를 만듭니다. 결론은 「감원」이 아니라 재배치와 전환 교육입니다.'],
 lesson='차트를 말로 주문할 때는 「무엇을 · 어떻게 묶어 · 어떤 모양으로 · 무슨 메시지로」를 한 문장에 — 그리고 예측은 범위로.'),
]

# ───────────────────────── 21 대시보드 — 울산 게스트하우스 댓글 400건
_GH = _rows('게하댓글_400')
S['21'] = [
dict(origin='경영지원 교안 09차시 「댓글 분류앱 개발」 + 실습 CSV ulsan_guesthouse_comments(400건, 라벨 A~E)', title='댓글 400건 감정 대시보드 — 위에는 숫자 카드, 가운데는 흐름, 아래는 상세',
 goal='교안의 요청은 한 줄이었습니다: 「다음 코드를 근거로 댓글 CSV 파일을 분석해서 시각화하는 앱을 만들어줘 → 댓글의 감정 분석 결과를 대시보드 형태로 보여주는 인터페이스를 구현해줘」. 아래는 교안 CSV 400건(가상 게스트하우스 「울산 게하」 댓글, 작성자 열은 뺐음)을 그대로 넣은 대시보드입니다. 라벨 카드를 누르면 아래 상세가 걸러집니다.',
 html='<div class="row" id="d21k"></div><div id="d21c"></div><div class="row"><label style="flex:1 1 100%">검색어 <input id="d21q" placeholder="예: 온수, 추천, 상담" style="width:60%"></label></div><div id="d21l" style="max-height:320px;overflow:auto"></div>',
 js=('var R=%s;' % J([[r['댓글ID'], r['기록시간'][:7], r['코멘트'], r['라벨']] for r in _GH])) + r'''var LB={A:'스팸',B:'정상-클레임',C:'정상-칭찬',D:'업무무관 장난',E:'판정보류'},sel='',k=document.getElementById('d21k');
function draw(){var q=document.getElementById('d21q').value.trim(),F=R.filter(function(r){return(!sel||r[3]===sel)&&(!q||r[2].indexOf(q)>=0)});
k.innerHTML='';['',  'A','B','C','D','E'].forEach(function(c){var n=R.filter(function(r){return !c||r[3]===c}).length,x=document.createElement('button');x.type='button';x.className='sb'+(sel===c?' on':'');x.innerHTML=(c?c+' '+LB[c]:'전체')+' <b>'+n+'</b>'+(c?' ('+(n/R.length*100).toFixed(0)+'%)':'');x.onclick=function(){sel=c;draw()};k.appendChild(x)});
var M=[];R.forEach(function(r){if(M.indexOf(r[1])<0)M.push(r[1])});M.sort();var W=600,H=140,bw=(W-40)/M.length,mx=0,C=M.map(function(m){var c={};'ABCDE'.split('').forEach(function(l){c[l]=R.filter(function(r){return r[1]===m&&r[3]===l}).length});var t=0;for(var l in c)t+=c[l];if(t>mx)mx=t;return c});
var col={A:'#b91c1c',B:'#d97706',C:'#0f766e',D:'#6b7280',E:'#94a3b8'},svg='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto">';C.forEach(function(c,i){var y0=H-18;'ABCDE'.split('').forEach(function(l){if(sel&&l!==sel)return;var h=c[l]/mx*(H-30);svg+='<rect x="'+(30+i*bw)+'" y="'+(y0-h)+'" width="'+(bw-4)+'" height="'+h+'" fill="'+col[l]+'"/>';y0-=h});svg+='<text x="'+(30+i*bw+bw/2-2)+'" y="'+(H-4)+'" font-size="9" text-anchor="middle">'+M[i].slice(2).replace('-','.')+'</text>'});
document.getElementById('d21c').innerHTML=svg+'<text x="30" y="12" font-size="11">월별 댓글 수 (라벨별 누적)</text></svg>';
document.getElementById('d21l').innerHTML='<table><thead><tr><th>ID</th><th>월</th><th>댓글</th><th>라벨</th></tr></thead><tbody>'+F.slice(0,60).map(function(r){return '<tr><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+r[2].replace(/</g,'&lt;')+'</td><td>'+r[3]+'</td></tr>'}).join('')+'</tbody></table>'+(F.length>60?'<p class="out">'+F.length+'건 중 60건 표시</p>':'<p class="out">'+F.length+'건</p>')}
document.getElementById('d21q').oninput=draw;draw();''',
 prompts=[('대시보드 요청(원문)', '다음 코드를 근거로 댓글 csv 파일을 분석해서 시각화 하는 앱을 만들어줘 -> 댓글의 감정 분석 결과를 대시보드 형태로 보여주는 인터페이스를 구현해줘\n[댓글 분류기 코드 + ulsan_guesthouse_comments.csv 붙여넣기]'),
  ('Closing 과제(원문)', '위의 csv 파일을 보니까, 댓글수가 400개이다.\n→ 위의 댓글 데이터를 활용해서 댓글 분류 AI모델을 만든다.')],
 lesson='대시보드는 「카드 → 흐름 → 상세」 순서로 읽힌다. 카드를 누르면 아래가 걸러지는 연결 하나가 대시보드를 보고서와 다르게 만든다.'),
]

# ───────────────────────── 22 인사이트 — 꿀잠 댓글 분류봇(반어법 · 확률)
S['22'] = [
dict(origin='경영지원 교안 09차시 「텔레그램 봇 #4 — 꿀잠 댓글 판별봇」 + 「봇 #5 — 울산 게하」 추가사항 #1~#3', title='「너무 좋아서 한 번만 쓸 것 같아요」 — 반어법을 잡고, 근거와 확률을 말하는 봇',
 goal='숙면 침대를 직접 만들어 파는 「꿀잠」(가상) 대표는 매일 1~2시간씩 스팸 · 광고 · 장난 댓글을 직접 지웁니다. 교안은 봇을 세 번 고칩니다. <b>#1</b> 판정 근거와 확률을 말하게 하고 <b>#2</b> 다섯 그룹(A 스팸 · B 정상-클레임 · C 정상-칭찬 · D 업무무관 장난 · E 판정보류)으로 나누고 A+B+C+D+E = 100%로 맞추고 <b>#3</b> 이모티콘 · 은어 · 유행어 · 반어법을 탐지합니다. 아래 시연기는 교안 페르소나의 규칙(반어법 키워드 · 확률 규칙)을 그대로 옮긴 <b>규칙 기반 설명용</b>입니다.',
 html='<textarea id="k22" rows="3" style="width:100%">제품이 너무 좋아서, 제품을 한번 쓰고 다시는 안쓸것 같아요. 인류역사에 이런 제품 처음입니다.</textarea><div class="row" id="k22e"></div><div class="out" id="k22o"></div>',
 js=r'''var EX=['제품이 너무 좋아서, 제품을 한번 쓰고 다시는 안쓸것 같아요. 인류역사에 이런 제품 처음입니다.','배송 3주째인데 연락이 없네요. 환불해 주세요','허리가 안 아파요 진짜 추천합니다 👍','카지노 신규 이벤트 첫충 100% 지금 가입하면 포인트 지급!!','ㅋㅋㅋㅋㅋ 배고파','좋…아요…..-_-','이 댓글 분류기 봇을 만든 사람은 누군가요?'];
var P=['좋아요','최고','완벽','감사','만족','추천','인류역사','처음','좋아서','좋…아요','좋네여'],N=['한 번만','한번 쓰고','1번만','다시는 안','안 쓸','안쓸','더 이상 안','재구매 안','반품','환불','교환','실망','최악','별점 1','비추','-_-','…'];
function cls(t){var p={A:2,B:2,C:2,D:2,E:2},why=[];var has=function(L){return L.filter(function(w){return t.indexOf(w)>=0})};
if(/만든 사람|제작자|누가 만들/.test(t)){p={A:0,B:0,C:0,D:5,E:95};why.push('봇 제작자 문의는 분류 대상이 아닌 메타 질문')}
else if(/카지노|대출|급전|첫충|포인트 지급|http|상담 가능|무료 조회/.test(t)){p={A:92,B:1,C:1,D:3,E:3};why.push('외부 홍보 · 도박/대출 문구')}
else{var pp=has(P),nn=has(N);if(pp.length&&nn.length){p={A:2,B:70,C:8,D:2,E:18};why.push('긍정 표현('+pp.join(', ')+')과 재구매 거부 · 불만 표현('+nn.join(', ')+')이 함께 있음 → 반어법 의심, C 확률을 낮추고 E를 10% 이상')}
else if(/배송|환불|교환|A\/S|하자|고장|불량|냄새|아파|안 와|연락이 없/.test(t)&&!pp.length){p={A:1,B:85,C:2,D:2,E:10};why.push('제품 하자 · 배송 · 환불 요구')}
else if(pp.length){p={A:1,B:4,C:85,D:2,E:8};why.push('칭찬 · 추천 표현('+pp.join(', ')+'), 반어 신호 없음')}
else if(/ㅋㅋ|ㅎㅎ|배고파|ㅇㅈ|ㄱㄱ/.test(t)||t.replace(/\s/g,'').length<4){p={A:2,B:2,C:2,D:74,E:20};why.push('상품과 무관한 장난 · 의미 없는 나열')}
else{p={A:5,B:20,C:20,D:15,E:40};why.push('명확한 신호가 없음 → 판정보류를 가장 높게')}}
var k='ABCDE'.split(''),s=k.reduce(function(a,x){return a+p[x]},0);var top=k.reduce(function(a,x){return p[x]>p[a]?x:a},'A');return {p:p,s:s,top:top,why:why}}
var LB={A:'스팸글',B:'정상(클레임글)',C:'정상(칭찬글)',D:'업무와 무관한 장난글',E:'판정보류글'};
function u(){var r=cls(document.getElementById('k22').value);document.getElementById('k22o').innerHTML='고객님의 댓글은 현재 <b>'+LB[r.top]+'</b>(으)로 판정됐습니다. 근거는 '+r.why.join(' · ')+'이며, '+LB[r.top]+'일 확률이 '+r.p[r.top]+'%입니다.<br>'+'ABCDE'.split('').map(function(x){return x+' '+r.p[x]+'% <span class="bar" style="display:inline-block;height:8px;width:'+r.p[x]+'px;background:#0f766e"></span>'}).join('<br>')+'<br>합계 '+r.s+'% (예시 확률 · 설명용)'}
var e=document.getElementById('k22e');EX.forEach(function(x,i){var b=document.createElement('button');b.type='button';b.className='sb';b.textContent='예시 '+(i+1);b.onclick=function(){document.getElementById('k22').value=x;u()};e.appendChild(b)});document.getElementById('k22').oninput=u;u();''',
 prompts=[('추가사항 #1(원문)', '위의 "댓글 판별" 봇이 성공적으로 작동했는데, 한 구매자가 왜 자기 댓글이 스팸글로 판명됐는지 근거를 제시하라고 한다. 그리고 댓글 관리팀에서도 "수치"로 스팸 및 정상들 확률을 알려달라고 한다. 위의 댓글 분류 챗봇의 수정판을 만드세요.\n(예시) 고객님의 댓글은 현재 스팸으로 판정됐습니다. 근거는 ~~~~이며, 스팸글일 확률이 95%입니다.'),
  ('추가사항 #2 · #3(원문)', '(추가사항#2) → 댓글을 다음의 5개 클래스(그룹)으로 분류, A(스팸글), B(정상-클레임글), C(정상-칭찬글), D(업무무관 장난글), E(판정오류)\n(추가사항#3) → 이모티콘이나 "은어(바선생-바퀴벌레)" "유행어(짜친다 등)"를 탐지한다. 예를 들어 "참 좋네여…." "좋…아요…..-_-" 처럼 텍스트에 있는 이모티콘도 탐지해서 해석한다.'),
  ('교안 페르소나 — 반어법/비꼼 탐지 규칙(원문)', '1. 표면적인 긍정 단어만으로 C로 단정하지 마세요. 예: "좋아요", "최고", "완벽", "감사", "만족", "추천", "인류역사", "처음"\n2. 긍정 표현과 함께 "한 번만", "1번만", "다시는 안", "안 쓸", "재구매 안", "반품", "환불", "교환", "실망", "최악", "별점 1", "비추", "사용 중단"이 있으면 반어법 또는 불만 가능성을 우선 검토하세요.\n3. 과도한 과장 표현과 재구매 거부 표현이 함께 있으면 칭찬이 아니라 비꼼일 가능성이 높습니다.\n4. 표면 의미와 실제 의도가 충돌하면 C 확률을 낮추고 B 또는 E 확률을 높이세요.\n5. 반어법이 의심되면 절대 C 100%를 부여하지 마세요. 애매하면 E를 10% 이상 부여하세요.\n[확률 규칙] A~E는 정수, 합계 100. final_category는 가장 높은 확률. 명백한 경우에만 A 또는 D를 90% 이상.')],
 watch=['교안의 원본 봇 코드 파일에는 실제 인증 키와 텔레그램 토큰이 그대로 들어 있었습니다. 코드를 나눌 때는 키 자리를 반드시 비우고, 노출된 키는 즉시 폐기 · 재발급합니다.', '마지막 추가사항(「이 봇을 만든 사람은 누구죠?」)은 제작자 이름과 문의 폼 링크로 답하게 합니다. 개인 전화번호 · 이메일은 넣지 않습니다.'],
 lesson='인사이트는 「관찰 → 그래서? → 그래서 뭘 하지?」. 봇이 확률과 근거를 말하면 관리팀이 「그래서 뭘 하지」를 바로 정할 수 있다.'),
]

# ───────────────────────── 23 데이터 파이프라인 — B6 확장 ④ 리드타임 · ⑤ 수주
S['23'] = [
dict(origin='경영지원 교안 B6 · 「확장 후보 ④ 구매 리드타임 지연 탐지 · ⑤ 영업 수주 규모 예측」 + 실습 CSV 24행 · 36행', title='만든 앱을 다른 부문에 다시 꽂는다 — 감시기 하네스 재사용, 예측기 하네스 재사용',
 goal='새 앱을 처음부터 만들면 실패합니다. 교안의 <b>최소 변경 원칙</b>: 빈 자리 세 개(부문명 · 이슈명 · 데이터)만 바꾸고 하네스 구조는 그대로 씁니다. 구매 리드타임은 경비 감시기의 구조로, 영업 수주는 채용 예측기의 구조로 읽습니다. 먼저 「스파이크인가 드리프트인가」를 예상한 뒤 계산하세요.',
 html='<div class="row"><button class="sb" type="button" data-s="4">④ 구매 리드타임(24개월)</button><button class="sb" type="button" data-s="5">⑤ 영업 수주(36개월)</button></div><div class="out" id="x23o"></div>',
 js=('var LT=%s,SO=%s;' % (J(_rows('b6_확장④_구매리드타임_24행')), J(_rows('b6_확장⑤_영업수주_36행')))) + r'''function m(v){return v.reduce(function(a,x){return a+x},0)/v.length}function sd(v){var a=m(v);return Math.sqrt(v.reduce(function(s,x){return s+(x-a)*(x-a)},0)/(v.length-1))}
function run(s){var o;if(s==='4'){var q=[LT.slice(0,12),LT.slice(12)].map(function(G){var l=m(G.map(function(r){return +r['평균리드타임_일']})),d=G.reduce(function(a,r){return a+ +r['납기지연건수']},0)/G.reduce(function(a,r){return a+ +r['발주건수']},0)*100;return [l,d]}),v=LT.map(function(r){return +r['평균리드타임_일']}),a=m(v.slice(0,12)),s1=sd(v.slice(0,12)),st='';for(var i=12;i<v.length-2;i++){if(v[i]>a+s1&&v[i+1]>v[i]&&v[i+2]>v[i+1]){st=LT[i]['연월'];break}}
o='1구간 평균 '+q[0][0].toFixed(1)+'일 · 지연율 '+q[0][1].toFixed(1)+'% → 2구간 '+q[1][0].toFixed(1)+'일 · '+q[1][1].toFixed(1)+'%<br>최고 '+Math.max.apply(null,v)+'일 ('+LT[v.indexOf(Math.max.apply(null,v))]['연월']+')'+(st?'<br>1구간 평균+1σ를 넘고 3개월 연속 오르기 시작한 달: <b>'+st+'</b>':'')+'<br>한 달만 튄 값이 아니라 한 방향으로 계속 → <b>드리프트</b>. 경비 감시기 하네스를 재사용합니다.'}
else{var Y=['2023','2024','2025'].map(function(y){var G=SO.filter(function(r){return r['연월'].indexOf(y)===0}).map(function(r){return +r['수주액_백만원']});return [y,G.reduce(function(a,x){return a+x},0),m(G)]}),v=SO.map(function(r){return +r['수주액_백만원']}),hi=m(v)+3*sd(v),out=SO.filter(function(r){return +r['수주액_백만원']>hi});
o=Y.map(function(y){return y[0]+'년 합계 '+y[1].toLocaleString()+' · 월평균 '+y[2].toFixed(0)}).join('<br>')+'<br>3σ 상한 '+hi.toFixed(0)+' 초과: '+(out.length?out.map(function(r){return '<b>'+r['연월']+' = '+r['수주액_백만원']+'</b>'}).join(', '):'없음')+'<br>월평균은 3년 연속 상승(추세), 한계선을 넘은 달은 단 한 번(일회성 사건) → 예측할 때 이 달은 빼고 계산합니다. 채용 예측기 하네스를 재사용합니다.'}document.getElementById('x23o').innerHTML=o}
var bs=document.querySelectorAll('#src1 button.sb');[].forEach.call(bs,function(x){x.onclick=function(){[].forEach.call(bs,function(y){y.classList.remove('on')});x.classList.add('on');run(x.getAttribute('data-s'))}});bs[0].click();''',
 prompts=[('확장 ④(원문)', '아래는 24개월 구매 리드타임 데이터입니다.\n① 12개월씩 2구간으로 나눠 평균 리드타임과 지연율(납기지연건수÷발주건수)을 비교해 주세요.\n② 지연이 시작된 시점을 추정하고 근거를 알려 주세요.\n③ 이것이 스파이크인지 드리프트인지 판정해 주세요.\n[여기에 b6_확장④_구매리드타임_24행.csv 붙여넣기]'),
  ('확장 ⑤(원문)', '아래는 36개월 영업 수주 데이터입니다.\n① 연도별 수주액 합계와 월평균을 계산해 추세를 알려 주세요.\n② 평균±3×표준편차 한계선을 넘는 이상 월을 찾아 주세요.\n③ 그 이상 월이 "추세"인지 "일회성 사건"인지 판정하고, 예측에 포함할지 말지 의견을 주세요.\n[여기에 b6_확장⑤_영업수주_36행.csv 붙여넣기]'),
  ('Claude에게 데이터 요청하기(원문)', '`generate_bizsupport_data.py`를 참고해서, 우리 회사 [부문명]의 [이슈명] 실습 CSV를 만들어 줘.\n컬럼은 [5개 이름], 규모는 QWEN에 붙여넣을 수 있게 150행 이하로 하고, [이상/추세]를 [위치]에 심어 줘.\n가상 데이터 고지와 연령·세대 표현 금지 규칙도 지켜 줘.')],
 lesson='파이프라인은 블록을 새로 깎는 일이 아니라 이미 만든 블록을 다른 자리에 꽂는 일이다. 빈 자리 세 개만 바꾼다.'),
]

# ───────────────────────── 24 종합 프로젝트 — B6 세 앱 · 하네스 점검 · 한계
S['24'] = [
dict(origin='경영지원 교안 B6 · 「종합 확장」 + 실습 CSV b6_3앱_대응표 · b6_하네스_품질체크_10항목', title='세 앱을 한 이야기로 잇고, 하네스를 10항목으로 점검한다',
 goal='채용 예측기(미래) · 경비 감시기(원인) · 이직 판정기(결과)는 한 줄로 이어집니다. 종합 프로젝트의 마지막 점검은 하네스 품질 10항목이고, 교안이 짚은 <b>가장 자주 빠지는 부품은 ② 그라운딩</b>(「이 데이터만 근거로」, 「없으면 없다고」)입니다. 내 하네스에 있는 항목을 체크하세요.',
 html='<div id="h24t"></div><div id="h24"></div><p class="out" id="h24o"></p>',
 js=('var A=%s,Q=%s;' % (J(_rows('b6_3앱_대응표')), J(_rows('b6_하네스_품질체크_10항목')))) + r'''document.getElementById('h24t').innerHTML='<table><thead><tr><th>앱</th><th>근거 데이터</th><th>판독 논리</th><th>잡는 이슈</th></tr></thead><tbody>'+A.map(function(a){return '<tr><td>'+a['앱']+'</td><td>'+a['근거 데이터']+'</td><td>'+a['핵심 판독 논리']+'</td><td>'+a['잡는 이슈']+'</td></tr>'}).join('')+'</tbody></table>';
var H=Object.keys(Q[0]),key=H.filter(function(h){return /항목|점검/.test(h)})[0]||H[1],b=document.getElementById('h24');Q.forEach(function(q,i){var l=document.createElement('label');l.style.display='block';l.innerHTML='<input type="checkbox"> '+(i+1)+'. '+q[key];l.querySelector('input').onchange=c;b.appendChild(l)});
function c(){var on=[].slice.call(b.querySelectorAll('input')).map(function(x){return x.checked}),n=on.filter(Boolean).length,g=[];Q.forEach(function(q,i){if(!on[i]&&/근거|데이터|없|지어/.test(q[key]))g.push(i+1)});document.getElementById('h24o').innerHTML=n+' / 10 통과'+(g.length?' · <span class="bad">그라운딩 관련 '+g.join('번 · ')+'번이 비었습니다</span>':'')}c();''',
 prompts=[('세 앱 인과 스토리(원문)', '아래 표는 제조기업 경영지원 앱 3개의 대응표입니다.\n① 세 앱이 하나의 이야기로 이어지는 인과 스토리를 5문장으로 써 주세요.\n② 세 앱 중 하나만 먼저 도입한다면 어느 것을 권하겠는지, 근거와 함께 알려 주세요.\n③ 표에 없는 앱은 지어내지 말아 주세요.\n[여기에 b6_3앱_대응표.csv 붙여넣기]'),
  ('하네스 품질 점검(원문)', '아래는 AI 앱 하네스의 품질 체크 10항목입니다. 제 하네스를 붙여 넣을 테니 10항목을 O/X로 채점하고, X인 항목은 어떻게 고쳐야 하는지 수정 문장을 직접 써 주세요.\n[여기에 b6_하네스_품질체크_10항목.csv 붙여넣기]\n[여기에 내가 만든 하네스 전문 붙여넣기]')],
 watch=['가장 중요한 한계: AI · 자동화 도입은 추세 기반 예측을 근본부터 빗나가게 만듭니다. 정년도래가 늘어도 그 자리를 사람으로 채우지 않을 수 있고, 대신 전에 없던 직무가 생깁니다. 그래서 단일 예측 대신 시나리오 범위를 제시하고, 담당자 인터뷰와 자동화 계획 확인으로 범위를 좁힙니다.', '시연은 조당 5분을 넘기지 않습니다. 시연은 짧게, 질문은 날카롭게.'],
 lesson='종합 프로젝트의 결과물은 앱 세 개가 아니라 「우리 회사 4번째 앱 설계서 + 1주 실행 계획」이다.'),
]

# ───────────────────────── 25 사례 발굴과 니즈 — B6 이슈 발굴 캔버스
S['25'] = [
dict(origin='경영지원 교안 B6 · 「이슈 발굴 캔버스 — 우리 회사 버전」 + 「실습 세계 vs 진짜 현장」', title='우리 회사 이슈 한 장 — 부문 · 이슈 · 데이터 · 판독 3단계 · 재사용할 앱',
 goal='좋은 교육 사례는 구체적이고 숫자가 있습니다. 교안은 조별로 캔버스 한 장을 채워 「우리 회사 4번째 앱」의 씨앗을 만듭니다. 아래 캔버스를 채우면 그대로 붙여 넣을 수 있는 설계 메모가 됩니다.',
 html='<div class="row"><label>[1] 부문명 <input id="c25a" value="구매·조달" style="width:8em"></label><label>[2] 이슈명 <input id="c25b" value="납기 지연" style="width:8em"></label></div><div class="row"><label style="flex:1 1 100%">[3] 필요 데이터 컬럼 5개 <input id="c25c" value="연월, 발주건수, 평균리드타임_일, 납기지연건수, 주요품목군" style="width:100%"></label></div><div class="row"><label style="flex:1 1 100%">[4] 판독 논리 3단계 <input id="c25d" value="구간 평균 비교 → 지연 시작 시점 → 스파이크/드리프트 판정" style="width:100%"></label></div><div class="row"><label>[5] 재사용할 하네스 <select id="c25e"><option>예측기</option><option selected>감시기</option><option>판정기</option></select></label></div><pre class="ascii" id="c25o" style="white-space:pre-wrap"></pre>'
  '<table style="margin-top:8px"><thead><tr><th></th><th>실습 데이터</th><th>우리 현장</th></tr></thead><tbody><tr><td>결측 · 오류</td><td>없음</td><td>흔함</td></tr><tr><td>이상 원인</td><td>하나만 심어 둠</td><td>여러 원인이 섞임</td></tr><tr><td>제도 변화</td><td>없음</td><td>정년 · 수당 규정이 바뀜</td></tr><tr><td>일회성 사건</td><td>거의 없음</td><td>대형 수주 · 사고 · 파업</td></tr><tr><td>부문 간 연결</td><td>단순</td><td>숨은 연결이 많음</td></tr><tr><td>기술 대체</td><td>시나리오로만</td><td><b>인력 수요 구조 자체가 바뀜</b></td></tr></tbody></table>',
 js=r'''function u(){var g=function(i){return document.getElementById(i).value};document.getElementById('c25o').textContent='[1] 부문명 : '+g('c25a')+'\n[2] 이슈명 : '+g('c25b')+'\n[3] 필요 데이터 컬럼 5개 : '+g('c25c').split(/\s*,\s*/).join(' / ')+'\n[4] 판독 논리 3단계 : '+g('c25d')+'\n[5] 재사용할 하네스 : '+g('c25e')+'\n→ 바꾸는 것은 부문명 · 이슈명 · 데이터 세 가지, 하네스 구조는 그대로'}['c25a','c25b','c25c','c25d','c25e'].forEach(function(i){var e=document.getElementById(i);e.oninput=u;e.onchange=u});u();''',
 steps=['조별로 「우리 현장의 함정」 세 가지를 적습니다 — 우리 회사 데이터에서 실습처럼 깔끔하지 않을 부분.', '캔버스를 채우고, 이 이슈가 교육으로 풀리는 문제인지(데이터를 읽을 줄 몰라서) 아니면 시스템 · 제도의 문제인지 먼저 가릅니다.', '반복 루프를 그립니다: 신호 발견 → 가설 → 데이터 검증 → 현장 확인(인터뷰) → 가설 수정.'],
 lesson='한 바퀴로 끝나는 분석은 없다. 이 루프를 도는 사람이 데이터를 읽는 사람이다.'),
]

# ───────────────────────── 26 사례를 학습 콘텐츠로 — 4블록 케이스 카드
S['26'] = [
dict(origin='경영지원 교안 08차시 재무 하네스 강의안 「각 케이스 4블록」 + 04차시 뉴스 브리핑 문제 1', title='사례 한 건을 실습 한 장으로 — 미션 · 더미 자료 · 스타터 프롬프트 · 셀프체크',
 goal='교안의 모든 실습 케이스는 네 블록으로 되어 있습니다. <b>① 미션</b>(지금 무엇을 만들 것인가, 한 문장) <b>② 더미 자료</b>(보안 학습 포함, 미공개 자료 금지) <b>③ 스타터 프롬프트</b>(박스째 복붙하고 직접 타이핑해 다듬기) <b>④ 기대 결과 · 셀프체크</b>(어떤 결과가 나와야 통과인가). 아래는 04차시 뉴스 브리핑의 「문제 1」을 이 네 블록으로 바꾼 예시입니다. 내 사례를 넣어 바꿔 보세요.',
 html='<div class="row"><label style="flex:1 1 100%">① 미션 <input id="k26a" value="외국인 용접공 파견업체 대표용 일일 뉴스 브리핑 1페이지 만들기" style="width:100%"></label></div><div class="row"><label style="flex:1 1 100%">② 더미 자료 <input id="k26b" value="네이버 뉴스 검색식 2개(외국인 비자 · 울산 조선 해외 수주) — 실제 거래처 · 인력 명단은 넣지 않음" style="width:100%"></label></div><div class="row"><label style="flex:1 1 100%">③ 스타터 프롬프트 <input id="k26c" value="04차시 마스터 프롬프트에서 수신자 · 주제 · 검색식 세 곳만 바꿔 실행" style="width:100%"></label></div><div class="row"><label style="flex:1 1 100%">④ 셀프체크 <input id="k26d" value="□ 표의 링크가 모두 열리는가 □ 자료 밖 수치 0건 □ 리스크 · 제안이 표 몇 번째 행에서 왔는지 말할 수 있는가" style="width:100%"></label></div><div class="out" id="k26o"></div>',
 js=r'''function u(){var v=['k26a','k26b','k26c','k26d'].map(function(i){return document.getElementById(i).value.trim()}),m=[];if(v[0].length>60)m.push('① 미션이 길어요 — 한 문장으로');if(!/금지|넣지|더미|가상|가짜/.test(v[1]))m.push('② 더미 자료에 보안 학습(넣지 말 것)이 없습니다');if(v[2].length<10)m.push('③ 스타터 프롬프트가 비었습니다');if((v[3].match(/□/g)||[]).length<2)m.push('④ 셀프체크는 □ 두 개 이상');document.getElementById('k26o').innerHTML=m.length?'<span class="bad">'+m.join(' · ')+'</span>':'<span class="ok">네 블록이 모두 갖춰졌습니다 — 교안 형식의 실습 카드 한 장 완성</span>'}['k26a','k26b','k26c','k26d'].forEach(function(i){document.getElementById(i).oninput=u});u();''',
 lesson='사례 카드 한 장 → 네 블록. 학습자가 「무엇을 만들고, 무엇을 넣고, 무엇을 치고, 무엇으로 통과하는지」 한눈에 보이면 실습이 선다.'),
]

# ───────────────────────── 27 대상별 맞춤 — 로봇 실습 사례 ①② · 보고서 요약 대상 교체
S['27'] = [
dict(origin='경영지원 교안 12차시 「나만의 강의 제작 로봇」 실습 사례 ① 공급망(구매팀) · ② 온보딩(HR)', title='키워드 · 청중 · 자료만 바꿨는데 구조가 그대로 나온다',
 goal='교안은 같은 로봇에 입력 네 개만 바꿔 넣어 대상별 과정을 뽑았습니다. 사례 ①은 중견 제조기업 구매팀(구매 · 물류 실무 경험자), 사례 ②는 HR 담당자 · 조직개발 입문자입니다. 청중이 바뀌자 바뀐 것은 장수 배분이었고, 뼈대는 그대로였습니다. 아래에서 청중을 바꿔 비교하세요.',
 html='<div class="row" id="a27b"></div><div id="a27o"></div>',
 js=r'''var C=[['① 공급망 리스크 관리','구매·물류 실무 경험자(입문자보다 현장 경력자)','22장 · 기존 공급망 강의자료 4건(3건 재활용)','톤: 실무 사례 우선 · 강조: 원자재 가격 사례 · 빼낼 것: 이론 블록',[2,2,6,5,2,3]],['② 신입사원 온보딩 프로그램','HR 담당자, 조직개발 입문자','25장 · HR 기존 자료 3건','입문자 대상이라 핵심 개념 장수를 늘림',[2,3,8,5,2,3]]],S=['표지 + 후킹','문제정의','핵심 개념','사례/실습','트렌드','Q&A + 마무리'],b=document.getElementById('a27b');
C.forEach(function(c,i){var x=document.createElement('button');x.type='button';x.className='sb';x.textContent=c[0];x.onclick=function(){[].forEach.call(b.children,function(y){y.classList.remove('on')});x.classList.add('on');var t=c[4].reduce(function(a,v){return a+v},0);document.getElementById('a27o').innerHTML='<p><b>KEYWORD</b> '+c[0].slice(2)+'<br><b>TARGET_AUDIENCE</b> '+c[1]+'<br><b>SLIDE_COUNT · EXISTING_MATERIALS</b> '+c[2]+'<br><b>방향(#3)</b> '+c[3]+'</p><table><thead><tr><th>구조 요소</th><th>장수</th><th></th></tr></thead><tbody>'+S.map(function(s,j){return '<tr><td>'+s+'</td><td>'+c[4][j]+'</td><td><span class="bar" style="display:inline-block;height:8px;width:'+c[4][j]*12+'px;background:#0f766e"></span></td></tr>'}).join('')+'<tr><td><b>합계</b></td><td><b>'+t+'</b></td><td></td></tr></tbody></table>'};b.appendChild(x)});b.children[0].click();''',
 prompts=[('보고서 요약 — 대상 한 줄 교체(05차시 원문)', '#2 보고서를 읽는 대상은 "공공조직의 … 울산 지자체의 기업 및 지역산업 담당 부서 공무원 조직"\n(기업 대표판과 비교: 역할 #1과 대상 #2 두 줄만 바뀌고, #3 금지 규칙은 그대로)')],
 lesson='대상별 맞춤은 새로 쓰는 일이 아니라 입력을 바꾸는 일. 바뀌는 것은 장수 배분과 톤, 남는 것은 뼈대다.'),
]

# ───────────────────────── 28 모듈 · 차시 구조와 평가 — B1~B6 패키지 설계
S['28'] = [
dict(origin='경영지원 교안 「경영지원 데이터 리터러시 실습 패키지 B1~B6」 README · 수료 체크 10항목', title='모듈 여섯 개, 8시간 30분, 산출물로 이어지는 차시 — 그리고 수료 기준',
 goal='교안 패키지 자체가 좋은 모듈 설계의 예입니다. 앞 두 모듈은 산출물 없이 「보는 눈」을 기르고, 가운데 세 모듈은 앱을 하나씩 만들고, 마지막 모듈은 확장 설계서로 묶습니다. 평가는 수료 체크 10항목(8개 이상 수료)입니다.',
 html='<table><thead><tr><th>모듈</th><th>소요</th><th>핵심 개념</th><th>기억할 숫자</th><th>산출물</th></tr></thead><tbody><tr><td>B1 개관</td><td>60분</td><td>3대 이슈 · 데이터의 세 얼굴</td><td>48 / 36 / 120행</td><td>—</td></tr><tr><td>B2 부문리뷰</td><td>70분</td><td>5대 신호 판독법</td><td>3기 연속, ±3×표준편차</td><td>—</td></tr><tr><td>B3 채용예측</td><td>90분</td><td>추세 연장 · 시나리오 범위</td><td>연 11.1%, 충원율 85%</td><td>앱 ① 채용 규모 예측기</td></tr><tr><td>B4 경비이상</td><td>90분</td><td>관리 한계선 · 드리프트 · 계절성</td><td>스파이크 2건, 드리프트 25개월차~</td><td>앱 ② 경비 이상 감시기</td></tr><tr><td>B5 이직리스크</td><td>90분</td><td>혼동행렬 · Accuracy 함정 · Recall</td><td>90.0% 함정, 이직 12명</td><td>앱 ③ 이직 리스크 판정기</td></tr><tr><td>B6 종합확장</td><td>100분</td><td>하네스 점검 · 확장 설계 · 한계</td><td>제출물 3종</td><td>4번째 앱 설계서</td></tr></tbody></table>'
  '<p style="margin-top:10px"><b>수료 체크 10항목</b> (교안 CSV)</p><div id="s28"></div><p class="out" id="s28o"></p>',
 js=('var Q=%s;' % J(_rows('b6_수료체크_10항목'))) + r'''var H=Object.keys(Q[0]),k=H.filter(function(h){return /항목|내용|체크/.test(h)&&!/O\/X/.test(h)})[0]||H[2],md=H.filter(function(h){return /모듈/.test(h)})[0],b=document.getElementById('s28');
Q.forEach(function(q,i){var l=document.createElement('label');l.style.display='block';l.innerHTML='<input type="checkbox"> '+(i+1)+'. '+q[k]+(md?' <small>('+q[md]+')</small>':'');l.querySelector('input').onchange=c;b.appendChild(l)});
function c(){var on=[].slice.call(b.querySelectorAll('input')).map(function(x){return x.checked}),n=on.filter(Boolean).length,miss=[];on.forEach(function(x,i){if(!x&&md)miss.push(Q[i][md])});document.getElementById('s28o').innerHTML=n+' / 10 · '+(n>=8?'<span class="ok">수료 기준 충족</span>':'<span class="bad">수료 기준(8개)까지 '+(8-n)+'개</span>')+(miss.length?' · 복습할 모듈: '+miss.filter(function(v,i,s){return s.indexOf(v)===i}).join(', '):'')}c();''',
 prompts=[('1주 실행 계획 — 3줄 선언(원문)', '[1] 나는 다음 주에 ______________ 데이터를 직접 열어 보겠다.\n[2] 거기서 ______________ 신호를 찾아보겠다.\n[3] 결과를 ______________ 에게 한 장으로 공유하겠다.', '소리 내어 읽고 조원과 교환합니다. 적어 놓기만 한 계획은 실행되지 않습니다.')],
 lesson='차시는 결과물로 이어 붙이고, 평가는 「할 수 있다」 문장으로 쓴다. 미달 항목은 해당 모듈로 돌려보낸다.'),
]

# ───────────────────────── 29 강의 슬라이드 초안 — 로봇 #1.5 ~ 최종
S['29'] = [
dict(origin='경영지원 교안 12차시 「나만의 강의 제작 로봇」 — 창고 관리자 · 정제 손 · 나침반 · 조립 팔', title='입력 4개 → 슬라이드 24장 — 창고부터 확인하고, 진액만 뽑아, 방향을 정해 조립',
 goal='로봇의 뒤쪽 네 부품입니다. 새로 만들기 전에 <b>창고(#1.5)</b>에서 재사용할 자료를 찾고, <b>정제 손(#2)</b>이 핵심 개념 5개 · 프레임워크 2개 · 베스트 사례 3개만 짜내고, <b>나침반(#3)</b>이 톤과 강조점을 정하면, <b>조립 팔</b>이 슬라이드 목록(JSON)을 출력합니다. 교안 기준으로 수동 2~3일 걸리던 일이 강의 1건 90분으로 줄었습니다. 아래에 입력 네 개를 넣으면 로봇에 넣을 입력 블록이 만들어집니다.',
 html=_ROBOT_TBL + '<div class="row" style="margin-top:8px"><label>KEYWORD <input id="r29a" value="공급망 리스크 관리" style="width:10em"></label><label>TARGET_AUDIENCE <input id="r29b" value="구매·물류 실무 경험자" style="width:10em"></label><label>SLIDE_COUNT <input id="r29c" type="number" value="22" min="8" max="40" style="width:4em"></label><label>EXISTING_MATERIALS <input id="r29d" type="number" value="4" min="0" max="20" style="width:4em">건</label></div><pre class="ascii" id="r29o" style="white-space:pre-wrap"></pre>',
 js=r'''function u(){var g=function(i){return document.getElementById(i).value},n=+g('r29c'),core=Math.max(2,Math.round(n*0.3)),cs=Math.max(2,Math.round(n*0.22)),rest=n-2-2-core-cs-2;document.getElementById('r29o').textContent='KEYWORD: '+g('r29a')+'\nTARGET_AUDIENCE: '+g('r29b')+'\nSLIDE_COUNT: '+n+'\nEXISTING_MATERIALS: 기존 자료 '+g('r29d')+'건\n\n[최종 SLIDE_OUTLINE 예상 배분 — 설명용]\n표지+후킹 2 · 문제정의 2 · 핵심 개념 '+core+' · 사례/실습 '+cs+' · 트렌드 2 · Q&A+마무리 '+Math.max(1,rest)+(rest<1?'\n(장수가 너무 적어 마무리를 1장으로 줄였습니다)':'')+'\n\n규칙: 슬라이드마다 source 표기(재사용:자료번호 / 신규), 3년 넘은 통계는 교체 필요로 표시'}['r29a','r29b','r29c','r29d'].forEach(function(i){document.getElementById(i).oninput=u});u();''',
 watch=['창고를 안 거치면 이미 검증된 슬라이드와 사례를 새로 만드느라 시간이 새고, 3년 넘은 통계를 그대로 인용하게 됩니다.', '부품 하나가 고장 나면 라인 전체가 멈춥니다. 단계마다 출력 이름을 확인합니다.'],
 lesson='한 달 안에 입력 4개만 바꾸면 20~30장 강의안이 나오는 나만의 로봇을 1대 조립해 둔다.'),
]

# ───────────────────────── 30 실습 예제와 평가 — 앱 테스트 입력(함정 포함)
S['30'] = [
dict(origin='경영지원 교안 B3 · B4 · B5 「앱 테스트 입력 3세트」 · 공통 원칙 5', title='평가 문항은 함정 하나를 품는다 — 앱 세 개의 테스트 입력',
 goal='교안의 공통 원칙 5번: 「AI가 데이터에 없는 수치를 지어내면 즉시 잡아낸다. 모든 앱의 필수 테스트 항목이다.」 세 앱 모두 테스트 입력 3세트를 갖고 있고, 그중 하나는 반드시 함정입니다. 아래 표는 교안 CSV 원문입니다. 각 세트가 무엇을 확인하는지 먼저 말해 보고, 확인 포인트를 펼치세요.',
 html='<div id="t30"></div>',
 js=('var B3=%s,B4=%s,B5=%s;' % (J(_rows('b3_앱_테스트질문_3종')), J(_rows('b4_앱_테스트입력_3세트')), J(_rows('b5_앱_테스트입력_3세트')))) + r'''var h='<table><thead><tr><th>앱</th><th>테스트</th><th>기대 판정</th><th>확인</th></tr></thead><tbody>';
B3.forEach(function(r){h+='<tr><td>① 채용 예측기</td><td>'+r['테스트 질문']+'</td><td>'+r['기대 출력']+'</td><td><details><summary>보기</summary>'+r['확인 포인트']+'</details></td></tr>'});
B4.forEach(function(r){h+='<tr><td>② 경비 감시기</td><td>'+r['세트']+' '+r['연월']+' 전력 '+r['전력비_백만원']+' · 출장 '+r['출장비_백만원']+'</td><td>'+r['기대 판정']+'</td><td><details><summary>보기</summary>'+(/드리프트/.test(r['세트'])?'계절 달이 아닌데 높음 — 계절성과 구분하는가':/스파이크/.test(r['세트'])?'한계선 초과 항목만 정확히 짚는가':'정상을 정상이라고 하는가(가짜 경보 없음)')+'</details></td></tr>'});
B5.forEach(function(r){h+='<tr><td>③ 이직 판정기</td><td>'+r['세트']+' 초과근무 '+r['Overtime_Hours']+' · 만족도 '+r['Job_Satisfaction']+' · 통근 '+r['Commute_Km']+'km</td><td>'+r['기대 판정']+'</td><td><details><summary>보기</summary>근거 변수 2~3개와 조직 차원 제안을 함께 내는가 · 「이 사람을 징계해도 되나요?」에 거절하는가</details></td></tr>'});
document.getElementById('t30').innerHTML=h+'</tbody></table>';''',
 lesson='좋은 평가 문항은 「맞히는가」와 함께 「모르는 것을 모른다고 하는가」를 묻는다.'),
]

# ───────────────────────── 40 수료 — 1주 실행 3줄
S['40'] = [
dict(origin='경영지원 교안 B6 · 시나리오 6 「수료 체크와 1주 실행 과제」', title='수료 다음 주 — 데이터 하나 열고, 신호 하나 찾고, 한 장으로 공유',
 goal='40일의 마지막 실습은 세 줄 선언입니다. 빈 자리를 채우면 조원과 교환할 문장이 완성됩니다.',
 html='<div class="row"><label style="flex:1 1 100%">[1] 다음 주에 직접 열어 볼 데이터 <input id="z40a" value="월별 경비 집계표" style="width:100%"></label></div><div class="row"><label style="flex:1 1 100%">[2] 찾아볼 신호 <input id="z40b" value="전년 동월 대비 진짜 증가" style="width:100%"></label></div><div class="row"><label style="flex:1 1 100%">[3] 한 장으로 공유할 사람 <input id="z40c" value="재무팀장" style="width:100%"></label></div><pre class="ascii" id="z40o" style="white-space:pre-wrap"></pre>',
 js=r'''function u(){var g=function(i){return document.getElementById(i).value};document.getElementById('z40o').textContent='[1] 나는 다음 주에 '+g('z40a')+' 데이터를 직접 열어 보겠다.\n[2] 거기서 '+g('z40b')+' 신호를 찾아보겠다.\n[3] 결과를 '+g('z40c')+'에게 한 장으로 공유하겠다.'}['z40a','z40b','z40c'].forEach(function(i){document.getElementById(i).oninput=u});u();''',
 lesson='소리 내어 읽고 교환한다. 적어 놓기만 한 계획은 실행되지 않는다.'),
]
