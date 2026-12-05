# 첫 화면 — 제조업 연구실 지도
IDX['desc'] = COURSE + '을 처음 접하는 분을 위한 해설 연구실. 건물 안내도, 3D 건물 대시보드, 챕터별 실험 · 퀴즈 · 팀 대항전.'
IDX['cover_alt'] = '단면으로 자른 3D 건물. 공통 · 특화 · 실습 세 층에 41개 방이 놓여 있고, 건물 앞에 연구실 식구 아홉 명이 서 있다.'
IDX['stage_desc'] = {'공통': '제조 DX · 생성형 AI · 프롬프트 · 문서 자동화 · RAG · ADDIE · 도구 셋업', '특화': '스마트공장 · 데이터 파이프라인 · OEE · 불량 원인 분석 · 시각화 · 보고서 · SOP · 공정 개선', '실습': '교육사례 · 출강 커리큘럼 · 교안 · 데이터셋 · 시연 준비 · 포트폴리오 · Demo Day'}
IDX['refs'] = [
    dict(id='notion', title='(울산) AI 활용 제조현장 DX 실무 전문강사 양성과정 (과정 안내)', by='안상선', URL='https://app.notion.com/p/mrobo2016/AI-DX-38917a4520ed8049b456ec04a9a98600'),
]
IDX['models'] = ['3D 건물의 크기와 배치는 설명용입니다.', '챕터 계획은 과정 일자별 계획표 기준이며 강의 진행 중 달라질 수 있습니다.']
IDX['body'] = '''
<header class="hero"><div class="wrap">
<div class="kicker">현장형 AX 전문강사 양성 과정(울산권) · 오후 과정 · 해설 연구실</div>
<h1>제조업 AX 연구실<br><span style="font-size:.55em;color:#5b6874">제조 데이터 분석부터 생성형 AI 활용까지, 160시간</span></h1>
<p class="question">“생산일보 · 품질보고서 · 불량 분석을 AI로 바꾸고 — 그 방법을 현장 동료에게 가르칠 수 있을까?”</p>
<p>이 연구실은 과정 안내와 강의 자료를 바탕으로, 제조 현장 재직자가 끝까지 읽을 수 있게 풀어 쓴 해설입니다. 아래 <a href="#chapters">건물 안내도</a>에서 층(단계)과 방(챕터)을 고르면 그 챕터 해설로 갑니다. 맨 위 <b>🏭 3D 대시보드</b> 버튼을 누르면 같은 건물을 3D로 둘러볼 수 있습니다.</p>
<div class="statgrid">
 <div><b>{{N}}</b><span>수업일 = 챕터</span></div>
 <div><b>160H</b><span>공통 40H + 특화 60H + 실습 60H</span></div>
 <div><b>30 : 70</b><span>이론 대 실습 비중</span></div>
 <div><b>14~18시</b><span>오후 과정 · 하루 4시간</span></div>
</div>
<div class="talk">''' + say('doc', 'front', '어서 오세요. 목표는 <b>“현장 중심의 DX 전문강사”</b>입니다. 생산량 · 불량률 · OEE 같은 현장 데이터로 분석과 보고서 자동화를 해 보고, 그걸 가르치는 법까지 갑니다.') + say('robo', 'coin', '센서도 달고 대시보드도 만들고 AI도 붙이자! 공장 전체를 오늘 다 바꾸자!') + say('fly', 'point', '먼저 “우리 라인에서 매일 손으로 적는 기록이 뭔지”부터 적어 보자.') + '''</div>
{{CREW}}
</div></header>

<section class="level" id="course"><div class="wrap">
<h2>강좌 안내</h2>
<div class="first3"><h3>처음 오신 분께 — 이 과정을 3줄로</h3><ol>
<li><b>무엇을</b> 스마트공장과 제조 데이터 흐름(MES · ERP · IoT)을 이해하고, 생산 · 불량 데이터를 분석해 생산일보 · 품질보고서 · SOP를 AI로 자동 작성합니다.</li>
<li><b>왜 중요한가</b> 제조 DX의 목표는 생산성 향상 · 품질 개선 · 비용 절감입니다. 현장을 아는 사람이 데이터와 AI를 이어 줄 때 바로 쓰이는 교육이 됩니다.</li>
<li><b>업무에서는</b> ADDIE로 7 · 14 · 21시간 교육을 설계하고, 현장 사례 · 실습 데이터셋 · 교안과 모의강의(Demo Day)로 강의 포트폴리오를 완성합니다.</li></ol>
<span class="nocode">코드 · 수식을 몰라도 됩니다. Excel을 쓸 수 있고 새 도구에 거부감이 없으면 충분합니다.</span>
<details><summary>자주 나오는 영어 약어 풀이</summary><ul>
<li><b>DX</b> — Digital Transformation. 디지털로 일하는 방식을 바꾸는 일</li>
<li><b>OEE</b> — 설비종합효율. 가동률 × 성능 × 양품률</li>
<li><b>MES · ERP</b> — 생산 실행 시스템 · 전사 자원 관리 시스템</li>
<li><b>SOP</b> — 표준작업절차서</li>
<li><b>RAG</b> — 검색 증강 생성. 사내 문서를 찾아 근거로 붙여 답하게 하는 방식</li>
<li><b>ADDIE</b> — 분석 · 설계 · 개발 · 실행 · 평가의 교육과정 설계 모형</li>
<li><b>Demo Day</b> — 모의강의 시연일</li></ul></details></div>
<div class="steps">
<div><span class="n">1</span><b>교육 목표</b>제조 DX 이해 · 생성형 AI 문서화 · 데이터 분석과 시각화 · 단기 교육 설계와 전달</div>
<div><span class="n">2</span><b>교육 대상</b>제조현장 재직자(관리자 · 작업자) · 강사 활동 희망자 · DX/AI 혁신 리더</div>
<div><span class="n">3</span><b>운영 방식</b>온라인 선수학습 + 오프라인 집체교육, 결과물 중심 프로젝트, Demo Day · 동료 평가 · 1:1 멘토링</div>
<div><span class="n">4</span><b>준비물</b>인터넷 연결 PC, Google 계정, 생성형 AI 도구 계정(무료 가능). 실습은 Colab · Notion · 생성형 AI 웹 도구</div>
</div>
</div></section>

<section class="level" id="chapters"><div class="wrap">
<h2>건물 안내도 — {{N}}일 = {{N}}개 방</h2>
<p>공통 → 특화 → 실습의 세 단계로, <b>이론 학습 → 실무 적용 → 실행 및 출강</b> 흐름을 따라갑니다. 아래층이 먼저 배우는 단계입니다. 방을 누르면 그 챕터로 갑니다.</p>
{{CHAPTERS}}
</div></section>

<section class="level" id="check"><div class="wrap">
<h2>원자료 점검 — 이 사이트가 정리한 것</h2>
<div class="checkbox"><h4>① 공통과정 시간</h4><p>과정 안내의 단계 구성은 <b>공통 40H(10일)</b>인데, 같은 페이지의 운영 전략에는 “공통과정(20H) 온라인 선수학습 병행 + 특화 · 실습(140H)”이라고 적혀 있습니다. 40 + 60 + 60 = 160H로 맞는 쪽은 40H라서, 이 사이트는 <b>공통 40H</b>로 적습니다.</p></div>
<div class="checkbox"><h4>② 40일과 41줄</h4><p>과정 안내는 “총 40일 / 160H”인데 일자별 표는 06/15 ~ 08/12까지 41줄입니다(마지막 08/12은 수료식 · 예비일). 이 사이트는 표의 41줄을 모두 챕터로 두고, 수료일은 실습 단계 끝에 붙입니다. 시간 합계는 안내대로 160H로 적습니다.</p></div>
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

IDX['src_intro'] = ('<p><b>이 과정만의 강점은 제조 현장 데이터를 직접 만지는 실습입니다.</b> 교안의 실습 데이터(CSV 29종)와 프롬프트를 그대로 옮겼습니다.</p>'
 '<div class="srcpts">'
 '<div><b>울산 6대 업종 공정 지도</b>자동차부품 · 조선기자재 · 석유화학 · 비철금속 · 이차전지소재 · 플랜트기계를 원료투입 → 가공 → 조립 → 검사 → 포장 다섯 공정으로 비교 (1 · 15일차)</div>'
 '<div><b>병목 진단기</b>6업종 × 5공정 평균 CSV로 사이클타임 → 실질 시간(÷ 가동률) → WIP 위치 판독, TOC 5단계 (11~15 · 22 · 32일차)</div>'
 '<div><b>공정이상 감시기</b>건조오븐 240분 센서 시계열로 3σ 한계선 · 진동 스파이크 · 온도 드리프트 · 선행-후행 시간차 (18일차)</div>'
 '<div><b>불량 판정기</b>H빔 120행으로 Accuracy 95% 함정과 Recall, 조도 · UT 임계값 혼동행렬 (16일차)</div>'
 '<div><b>현장 문서 하네스</b>엔진부품 A사(가상) 경영환경 7단계, 조선소 용접 TBM FAQ, 생산 · 품질 · 설비보전 · 생산관리 · 안전환경 5개 직무 Before/After (03 · 19 · 21일차)</div>'
 '<div><b>뉴스 그라운딩</b>구글 뉴스 RSS 검색식(q · hl · gl · ceid)과 Fail-Fast, 할루시네이션 함정 질문 (05일차)</div>'
 '</div>')
