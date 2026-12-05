# 첫 화면 — 공통과정 연구실 지도
IDX['desc'] = COURSE + '(공통과정)을 처음 접하는 분을 위한 해설 연구실. 건물 안내도, 3D 건물 대시보드, 챕터별 실험 · 퀴즈 · 팀 대항전.'
IDX['cover_alt'] = '단면으로 자른 3D 건물. 기초 이론 · 도구 실습 · 활용과 정리 세 층에 15개 방이 놓여 있고, 건물 앞에 연구실 식구 아홉 명이 서 있다.'
IDX['stage_desc'] = {'기초 이론': '생성형 AI · LLM · 프롬프트 기초부터 고급 기법까지', '도구 실습': 'ChatGPT · Claude · Gemini · 이미지 · 음악 · 발표 자료', '활용과 정리': '산업별 활용 전략 · 윤리와 보안 · 종합 실습'}
IDX['refs'] = [
    dict(id='notion', title='디지털전환(DX)과 생성형 AI의 이해 (과정 안내)', by='안상선', URL='https://app.notion.com/p/mrobo2016/DX-AI-34017a4520ed80ddb8f4ee73dc6566c2'),
    dict(id='pdf', title='사전교육 1~6차 자체 교안 (PDF)', by='안상선'),
    dict(id='book', title='참고 교재: 개념 이해로 시작하기 좋은 최고의 프롬프트 엔지니어링 강의', by='김진중'),
]
IDX['models'] = ['3D 건물의 크기와 배치는 설명용입니다.', '챕터 계획은 과정 회차표 기준이며 강의 진행 중 달라질 수 있습니다.']
IDX['body'] = '''
<header class="hero"><div class="wrap">
<div class="kicker">현장형 AX 전문강사 양성 과정 · 공통 교육 · 해설 연구실</div>
<h1>공통과정 AX 연구실<br><span style="font-size:.55em;color:#5b6874">디지털 전환과 생성형 AI를 처음부터 이해하는 {{N}}챕터</span></h1>
<p class="question">“생성형 AI는 어떻게 글을 만들고, 나는 어떻게 지시해야 원하는 결과를 얻을까?”</p>
<p>이 연구실은 과정 안내와 사전교육 교안을 바탕으로, AI를 처음 쓰는 재직자도 끝까지 읽을 수 있게 풀어 쓴 해설입니다. 아래 <a href="#chapters">건물 안내도</a>에서 층(단계)과 방(챕터)을 고르면 그 챕터 해설로 갑니다. 맨 위 <b>🏭 3D 대시보드</b> 버튼을 누르면 같은 건물을 3D로 둘러볼 수 있습니다.</p>
<div class="statgrid">
 <div><b>{{N}}</b><span>회차 = 챕터</span></div>
 <div><b>1~2H</b><span>회차별 강의 시간</span></div>
 <div><b>온라인</b><span>녹화 강의 수강</span></div>
 <div><b>4</b><span>흐름 — DX 이해 · LLM 원리 · 도구 비교 · 프롬프트</span></div>
</div>
<div class="talk">''' + say('doc', 'front', '어서 오세요. 공통과정의 목표는 <b>“생성형 AI가 무엇이고, 어떻게 시키면 일을 잘하는지”</b>를 몸으로 아는 것입니다. 선수 과목은 없습니다.') + say('robo', 'coin', 'AI 도구는 많을수록 좋지! 오늘 다 가입하자!') + say('fly', 'point', '잠깐. 도구보다 먼저 “AI가 다음 단어를 확률로 고른다”는 원리부터 잡아야 결과를 의심할 수 있어.') + '''</div>
{{CREW}}
</div></header>

<section class="level" id="course"><div class="wrap">
<h2>강좌 안내</h2>
<div class="first3"><h3>처음 오신 분께 — 이 과정을 3줄로</h3><ol>
<li><b>무엇을</b> 디지털 전환(DX)의 뜻과 흐름, 생성형 AI와 LLM의 기본 원리, 확률로 글을 만드는 구조를 배웁니다.</li>
<li><b>어떻게</b> ChatGPT · Claude · Gemini 등 주요 AI 도구를 비교하며 직접 써 봅니다.</li>
<li><b>업무에서는</b> 원하는 결과를 끌어내는 프롬프트 엔지니어링 기초를 익혀 바로 실무에 씁니다.</li></ol>
<span class="nocode">코드 · 수식을 몰라도 됩니다. 인터넷 연결 PC와 AI 도구 계정(무료 가능)이면 충분합니다.</span>
<details><summary>자주 나오는 영어 약어 풀이</summary><ul>
<li><b>DX</b> — Digital Transformation. 디지털로 일하는 방식을 바꾸는 일</li>
<li><b>AX</b> — AI Transformation. 그중 AI로 일하는 방식을 바꾸는 일</li>
<li><b>LLM</b> — 대규모 언어 모델. ChatGPT · Claude · Gemini처럼 글을 만들어 내는 AI</li>
<li><b>프롬프트</b> — AI에게 주는 지시문</li></ul></details></div>
<div class="steps">
<div><span class="n">1</span><b>교육 목표</b>DX 이해 · 생성형 AI 원리 · 주요 AI 도구 활용 · 프롬프트 엔지니어링 기초</div>
<div><span class="n">2</span><b>선수 과목</b>없음</div>
<div><span class="n">3</span><b>강의 방식</b>온라인 녹화 강의 수강, 회차별 1~2시간</div>
<div><span class="n">4</span><b>교재</b>자체 교안(PDF) · 참고 교재 「개념 이해로 시작하기 좋은 최고의 프롬프트 엔지니어링 강의」(김진중)</div>
</div>
</div></section>

<section class="level" id="chapters"><div class="wrap">
<h2>건물 안내도 — {{N}}챕터 = {{N}}개 방</h2>
<p>기초 이론 → 도구 실습 → 활용과 정리의 세 단계로 나눴습니다. 아래층이 먼저 배우는 단계입니다. 방을 누르면 그 챕터로 갑니다.</p>
{{CHAPTERS}}
</div></section>

<section class="level" id="teams"><div class="wrap">
<h2>연구실의 두 팀과 심판</h2>
<p>각 챕터마다 두 팀이 같은 문제에 다른 답을 내고, 박사가 숫자로 판정합니다. 초파리팀은 그럴듯한 AI 답부터 의심하고, 주판봇팀은 도구를 크게 많이 써 봅니다. 어느 팀이 늘 이기지는 않습니다.</p>
{{TEAMS}}
</div></section>

<section class="level" id="how"><div class="wrap">
<h2>이 연구실에서 공부하는 법</h2>
<div class="steps">
<div><span class="n">1</span><b>3D 무대 둘러보기</b>표지의 캠퍼스는 끌어서 돌리고, 물건에 손을 대면 설명이 나옵니다.</div>
<div><span class="n">2</span><b>3줄 상자부터</b>각 챕터 처음의 “3줄” 상자만 읽어도 무엇을, 왜 배우는지 잡힙니다.</div>
<div><span class="n">3</span><b>버튼 눌러 보기</b>손잡이와 버튼은 눌러도 아무것도 망가지지 않습니다.</div>
<div><span class="n">4</span><b>AI 판단 코너</b>AI가 낸 답에서 이상한 점을 찾는 연습입니다.</div>
</div>
''' + say('moa', 'cheer', '막히면 그 자리에서 멈춰도 괜찮아요! 처음엔 다들 오래 봐요.') + '''
</div></section>
'''

IDX['src_intro'] = '<p><b>사전교육 교안의 실제 예시를 그대로 움직여 봅니다.</b> 「사과는 맛있는」 다음 낱말 확률, ❌/⭕ 프롬프트 여섯 쌍, 포스터 프롬프트 조립기, 퓨샷 감정 분류와 CoT, 카페 창업 사례의 기법 8종 계산기.</p>'
