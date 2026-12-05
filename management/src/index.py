# 첫 화면 — 경영지원 연구실 지도
IDX['desc'] = COURSE + '을 처음 접하는 분을 위한 해설 연구실. 건물 안내도, 3D 건물 대시보드, 챕터별 실험 · 퀴즈 · 팀 대항전.'
IDX['cover_alt'] = '단면으로 자른 3D 건물. 공통 · 심화 · 실습 세 층에 40개 방이 놓여 있고, 건물 앞에 연구실 식구 아홉 명이 서 있다.'
IDX['stage_desc'] = {'공통': 'DX · 생성형 AI · 프롬프트 · 성인학습 · ADDIE · 도구 셋업', '심화': '문서 자동화 · RAG · 기획 보고 · 데이터 분석(재무 · HR) · 시각화 · No-code', '실습': '교육사례 · 커리큘럼 · 교안 · 시연 준비 · 포트폴리오 · Demo Day'}
IDX['refs'] = [
    dict(id='notion', title='AI활용 제조현장 AX 실무 전문강사 교육 : 경영지원 (과정 안내)', by='안상선', URL='https://app.notion.com/p/mrobo2016/AI-AX-38817a4520ed806f9144f912c76c8d65'),
]
IDX['models'] = ['3D 건물의 크기와 배치는 설명용입니다.', '챕터 계획은 과정 일자별 계획표 기준이며 강의 진행 중 달라질 수 있습니다.']
IDX['body'] = '''
<header class="hero"><div class="wrap">
<div class="kicker">현장형 AX 전문강사 양성 과정(울산권) · 오전 과정 · 해설 연구실</div>
<h1>경영지원 AX 연구실<br><span style="font-size:.55em;color:#5b6874">백오피스 업무 자동화부터 데이터 분석까지, {{N}}일 160시간</span></h1>
<p class="question">“인사 · 총무 · 재무 · 기획의 반복 업무를 AI로 바꾸고 — 그 방법을 동료에게 가르칠 수 있을까?”</p>
<p>이 연구실은 과정 안내와 강의 자료를 바탕으로, 경영지원 실무자가 끝까지 읽을 수 있게 풀어 쓴 해설입니다. 아래 <a href="#chapters">건물 안내도</a>에서 층(단계)과 방(챕터)을 고르면 그 챕터 해설로 갑니다. 맨 위 <b>🏭 3D 대시보드</b> 버튼을 누르면 같은 건물을 3D로 둘러볼 수 있습니다.</p>
<div class="statgrid">
 <div><b>{{N}}</b><span>수업일 = 챕터</span></div>
 <div><b>160H</b><span>공통 40H + 심화 60H + 실습 60H</span></div>
 <div><b>30 : 70</b><span>이론 대 실습 비중</span></div>
 <div><b>09~13시</b><span>오전 과정 · 하루 4시간</span></div>
</div>
<div class="talk">''' + say('doc', 'front', '어서 오세요. 목표는 <b>“대체 불가능한 스마트 경영지원 전문 강사”</b>입니다. 재무 · HR · 총무의 실제 업무 데이터로 문서 자동화와 데이터 분석을 해 보고, 그걸 가르치는 법까지 갑니다.') + say('robo', 'coin', 'ChatGPT, Claude, Gemini, N8N, Notion, Slack… 도구가 여섯 개나! 전부 오늘 다 켜자!') + say('fly', 'point', '도구보다 먼저 “우리 팀에서 매주 반복되는 문서가 뭔지”부터 적어 보자.') + '''</div>
{{CREW}}
</div></header>

<section class="level" id="course"><div class="wrap">
<h2>강좌 안내</h2>
<div class="first3"><h3>처음 오신 분께 — 이 과정을 3줄로</h3><ol>
<li><b>무엇을</b> 생성형 AI로 보고서 · 기획서 · 메일을 만들고, 사내 문서 RAG 챗봇과 No-code 자동화, 재무 · HR 데이터 분석을 합니다.</li>
<li><b>왜 중요한가</b> 백오피스 실무를 아는 사람이 AI 도구를 이어 줄 때, 현장에서 바로 쓰이는 교육이 됩니다.</li>
<li><b>업무에서는</b> ADDIE로 7 · 14 · 21시간 교육을 설계하고, 교안과 모의강의(Demo Day)로 강의 포트폴리오를 완성합니다.</li></ol>
<span class="nocode">코드 · 수식을 몰라도 됩니다. Excel · PowerPoint를 쓸 수 있고 새 도구에 거부감이 없으면 충분합니다.</span>
<details><summary>자주 나오는 영어 약어 풀이</summary><ul>
<li><b>AX</b> — AI Transformation. AI로 일하는 방식 자체를 바꾸는 일</li>
<li><b>RAG</b> — 검색 증강 생성. 사내 문서를 찾아 근거로 붙여 답하게 하는 방식</li>
<li><b>ADDIE</b> — 분석 · 설계 · 개발 · 실행 · 평가의 교육과정 설계 모형</li>
<li><b>No-code</b> — 코드 없이 블록을 이어 자동화를 만드는 도구(N8N 등)</li>
<li><b>Demo Day</b> — 모의강의 시연일</li></ul></details></div>
<div class="steps">
<div><span class="n">1</span><b>교육 목표</b>생성형 AI 마스터 · 업무 자동화 구현 · 최신 솔루션(RAG · No-code) 응용 · 전문 강사 교수법 체득</div>
<div><span class="n">2</span><b>교육 대상</b>인사 · 총무 · 재무 · 회계 · 기획 3년 이상 경력자 · 강사 활동 희망자 · DX/AI 혁신 리더</div>
<div><span class="n">3</span><b>운영 방식</b>온라인 선수학습 + 오프라인 집체교육, 결과물 중심 프로젝트, Demo Day · 동료 평가 · 1:1 멘토링</div>
<div><span class="n">4</span><b>준비물</b>인터넷 연결 PC, Google 계정, 생성형 AI 도구 계정(무료 가능). 실습은 Colab · Notion · 생성형 AI 웹 도구</div>
</div>
</div></section>

<section class="level" id="chapters"><div class="wrap">
<h2>건물 안내도 — {{N}}일 = {{N}}개 방</h2>
<p>공통 → 심화 → 실습의 세 단계로, <b>기초 이론 → 심화 실무 → 실습 · 데모</b> 흐름을 따라갑니다. 아래층이 먼저 배우는 단계입니다. 방을 누르면 그 챕터로 갑니다.</p>
{{CHAPTERS}}
</div></section>

<section class="level" id="check"><div class="wrap">
<h2>원자료 점검 — 이 사이트가 정리한 것</h2>
<div class="checkbox"><h4>① 공통과정 시간</h4><p>과정 안내의 단계 구성은 <b>공통 40H(10일)</b>인데, 같은 페이지의 운영 전략에는 “공통과정(20H) 온라인 선수학습 + 심화 · 실습(140H)”이라고 적혀 있습니다. 40 + 60 + 60 = 160H로 맞는 쪽은 40H라서, 이 사이트는 <b>공통 40H</b>로 적습니다.</p></div>
<div class="checkbox"><h4>② 빠진 번호</h4><p>계획표에는 “No-code 자동화 ②”(07/20)만 있고 ①이 없습니다. 07/17(금)이 제헌절로 빠지면서 ①이 생략된 것으로 보고, 이 사이트는 계획표 그대로 40일을 챕터로 둡니다.</p></div>
</div></section>

<section class="level" id="teams"><div class="wrap">
<h2>연구실의 두 팀과 심판</h2>
<p>각 챕터마다 두 팀이 같은 문제에 다른 답을 내고, 박사가 숫자로 판정합니다. 어느 팀이 늘 이기지는 않습니다.</p>
{{TEAMS}}
</div></section>

<section class="level" id="how"><div class="wrap">
<h2>이 연구실에서 공부하는 법</h2>
<div class="steps">
<div><span class="n">1</span><b>3D 무대 둘러보기</b>표지의 캠퍼스는 끌어서 돌리고, 물건에 손을 대면 설명이 나옵니다.</div>
<div><span class="n">2</span><b>3줄 상자부터</b>각 챕터 처음의 “3줄” 상자만 읽어도 무엇을, 왜 배우는지 잡힙니다.</div>
<div><span class="n">3</span><b>버튼 눌러 보기</b>손잡이와 버튼은 눌러도 아무것도 망가지지 않습니다.</div>
<div><span class="n">4</span><b>AI 판단 코너</b>AI가 낸 답에서 이상한 점을 찾는 연습입니다. 강사가 되면 가장 많이 쓰는 힘입니다.</div>
</div>
''' + say('moa', 'cheer', '막히면 그 자리에서 멈춰도 괜찮아요! 처음엔 다들 오래 봐요.') + '''
</div></section>
'''

IDX['src_intro'] = ('<p><b>교안의 실제 프롬프트와 실습 데이터로 바로 따라 합니다.</b></p><div class="srcpts">'
 '<div><b>뉴스 → 일일 브리핑</b>구글 · 네이버 뉴스 검색식으로 대표이사용 1페이지 리스크 브리핑, 결과물 역설계 마스터 프롬프트 (04일차)</div>'
 '<div><b>재무 · 회계 하네스</b>경비 결의서 {{변수}} 자동 작성, 결산 보고 액션 1~6, 손익계산서 CFO 보고 (10 · 11 · 15일차)</div>'
 '<div><b>경영지원 데이터 앱 3종</b>채용 규모 예측기(48행) · 경비 이상 감시기(36개월) · 이직 리스크 판정기(120행) (16~24일차)</div>'
 '<div><b>봇 · 에이전트</b>울산정밀(가상) 사규 안내봇, 법령 안내봇, 댓글 400건 대시보드와 반어법 분류봇 (05 · 09 · 12 · 13 · 21 · 22일차)</div>'
 '</div>')
