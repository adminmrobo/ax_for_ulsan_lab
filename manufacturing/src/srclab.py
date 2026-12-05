# 제조업 — 원본 실습 블록 (노션 「AI 활용 제조현장 DX 실무 전문강사 양성과정」 교안 · 챕터 07~17 · M1~M6 모듈 · 실습 CSV 원문)
# 원칙: 교안의 프롬프트 · 데이터 · 사례를 그대로 옮긴다. 수치는 교안 CSV에서 브라우저가 직접 계산한다. 모든 데이터는 교육용 가상 데이터.
import csv, os
_D = os.path.join(os.path.dirname(__file__), 'data')
def _rows(name):
    with open(os.path.join(_D, name + '.csv'), encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def J(x): return json.dumps(x, ensure_ascii=False)
S = SRCLAB

# ───────────────────────── 01 오리엔테이션
S['01'] = [
dict(origin='제조 교안 M1 · 개관 — 울산 6대 업종', title='우리 지역 제품은 6대 업종 중 어디인가',
 goal='울산 제조업은 여섯 업종이 한 도시에 모여 있습니다. 업종이 달라도 공정의 뼈대는 원료투입 → 가공 → 조립 → 검사 → 포장 다섯 단계로 같습니다. 첫 시간에는 내 회사(또는 이웃 회사) 제품을 여섯 업종에 짝지어 봅니다.',
 steps=['아래 프롬프트를 QWEN(또는 ChatGPT·Gemini) 채팅창에 붙여 넣습니다.', '『OO』 자리에 우리 지역 대표 제품 이름 하나만 바꿔 넣습니다.', '매칭 결과와 근거를 함께 읽고, 조별로 한 줄씩 발표합니다. (10분 · 조별 4~5명)'],
 prompts=[('복붙 프롬프트 — 제품 매칭', '우리 지역 대표 제품 『OO』은(는) 다음 6대 업종 중 어디에 해당하나요? ① 자동차부품 ② 조선기자재 ③ 석유화학(정유) ④ 비철금속제련 ⑤ 이차전지소재 ⑥ 플랜트기계(철구조물). 매칭 근거를 한 줄로 설명해 주세요.',
   '교안의 응답 예시 — 『선박 엔진 블록』 → ② 조선기자재 · 근거: 선박 핵심 부품의 강구조물 성격 · 다음 단계: 5단계 공정 흐름 적용')],
 html='<table><thead><tr><th>업종</th><th>대표 제품</th><th>① 원료투입</th><th>② 가공</th><th>③ 조립</th><th>④ 검사</th><th>⑤ 포장</th></tr></thead><tbody>'
  '<tr><td>자동차부품</td><td>엔진·변속기·모듈</td><td>강재·알루미늄</td><td>절삭·용접</td><td>모듈화</td><td>치수·성능</td><td>출고상자</td></tr>'
  '<tr><td>조선기자재</td><td>블록·의장자재·배관</td><td>강재</td><td>절단·곡판</td><td>블록화</td><td>NDT</td><td>적재</td></tr>'
  '<tr><td>석유화학</td><td>합성수지·윤활유</td><td>원유</td><td>증류·분해</td><td>블렌딩</td><td>품질</td><td>탱크</td></tr>'
  '<tr><td>비철금속</td><td>동·알루미늄·아연</td><td>광석</td><td>용해·전해</td><td>합금</td><td>조성</td><td>인고트</td></tr>'
  '<tr><td>이차전지소재</td><td>양극·음극 활물질</td><td>금속염</td><td>합성·소성</td><td>슬러리</td><td>입도</td><td>드럼</td></tr>'
  '<tr><td>플랜트기계</td><td>철구조물(H빔)</td><td>강판</td><td>절단·용접</td><td>H빔화</td><td>UT</td><td>선적</td></tr></tbody></table>'
  '<p class="out">같은 5단계라도 업종마다 모습이 다릅니다. 이 표가 41일 동안 계속 쓰는 「공통 공정 뼈대」입니다.</p>',
 lesson='업종이 다르더라도 흐름의 뼈대는 비슷하다 — 그래서 한 업종에서 배운 진단법을 다른 업종에 그대로 옮길 수 있다.'),
dict(origin='제조 교안 01차시 · 실습 예제', title='메타 프롬프트 — 프롬프트 후보 5개를 만들고 가장 좋은 것을 고르게 하기',
 goal='첫날 실습은 네이버 데이터랩 검색량 데이터로 보고서를 쓰는 것입니다. 바로 질문하지 않고, AI에게 <b>질문 자체를 설계</b>하게 하는 것이 요령입니다.',
 situation='김밥천국에서 「여름 계절메뉴」인 냉면, 콩국수, 비빔면을 <b>언제 출시하고 식재료를 언제 발주할지</b> 보고서를 써야 합니다. 손에 있는 것은 네이버 데이터랩 검색량 엑셀 파일 하나입니다.',
 prompts=[('참고 프롬프트 — 꽃배달 vs 꽃다발 (메타 프롬프트)', '너는 15년차 데이터 분석가이다. 어떤 프롬프트를 입력해야 하는데, 다음의 #1, #2, #3의 내용을 모두 포함한다.\n#1 지금 데이터는 네이버의 "꽃배달"과 "꽃다발"의 검색량 데이터이다.\n#2 각 기간별로 "꽃배달" "꽃다발" 검색어 단어가 서로 우위를 다르게 보이는 기간을 분석하고\n#3 이에 대한 원인을 분석한다.\n이상의 프롬프트 후보를 총 5개를 만들고, 전문가 입장에서 가장 높은 평가를 받는 프롬프트를 출력한다.',
   '이 틀에서 #1~#3만 「냉면·콩국수·비빔면 검색량」「출시 시점·발주 시점」으로 바꾸면 김밥천국 문제의 프롬프트가 됩니다.')],
 lesson='좋은 질문을 직접 짜기 어려우면, 질문 후보 5개를 만들게 하고 그중 최고를 고르게 한다.'),
dict(origin='제조 교안 11챕터 · 「AI는 결정을 이동시킨다」 임원 브리핑', title='AI는 지식을 만드는 기술이 아니라 결정을 옮기는 기술',
 goal='도입 2~3년 차에 AI 효과가 안 보이는 이유를 세 번의 기술 혁명으로 설명하는 교안입니다. 제조 DX를 왜 「조직」의 문제로 봐야 하는지 첫날에 짚습니다.',
 html='<table><thead><tr><th>혁명</th><th>흩어진 것</th><th>따라 옮겨 간 결정</th></tr></thead><tbody>'
  '<tr><td>전기 (1880~1920년대)</td><td>동력</td><td>작업 순서 결정권 → 현장(단층 공장, 조립 라인) · 전환에 약 40년</td></tr>'
  '<tr><td>컴퓨터 (1980~2000년대)</td><td>정보</td><td>매대 발주 판단 → 매장 책임자 (본사에 결정을 모은 소매기업은 2002년 파산보호)</td></tr>'
  '<tr><td>AI (2020년대~)</td><td>판단(지식)</td><td>결정 권한 → 그 결정을 가장 잘 아는 사람</td></tr></tbody></table>'
  '<p class="out"><b>우리 공장의 이 결정은 어디에 있나?</b> 교안의 자기 진단 — 「이 결정을 내리는 사람은 그 결정을 내릴 지식을 갖고 있는가?」 CASE 1 자신의 지식 · CASE 2 팀의 지식 · CASE 3 전문가의 지식 · CASE 4 보고(요약·결재)의 지식. 예를 들어 「라인 정지 후 재가동 판단」이 CASE 4라면, AI는 그 결재 줄을 따라 흐를 뿐 효과가 나지 않습니다.</p>',
 steps=['Q1. 우리 조직의 오늘의 중앙축(결재 라인 · 회의 · 한 사람의 책상)은 무엇인가?', 'Q2. 최근 AI로 바꾼 결정이 있는가?', 'Q3. 권한을 옮길 곳의 책임자는 누구인가?', 'Q4. 그 사람에게 무엇을 가르쳐야 하는가?', 'Q5. 권한을 되돌릴 때 잃는 자리는 어디인가?'],
 lesson='기술 비용보다 결정 비용이 더 비싸다 — 적히는 지식은 현장으로 내려보내고, 결정 권한을 보낸 곳에는 결과 책임도 함께 옮긴다.'),
]

# ───────────────────────── 02 생성형 AI 원리
S['02'] = [
dict(origin='제조 교안 10챕터 · 「할루시네이션과 뉴스 그라운딩」 PART 1', title='LLM은 지식 창고가 아니라 다음 단어 확률 계산기',
 goal='「대한민국의 수도는 ___」에 서울이 나오는 것은 검색 결과가 아니라 확률이 압도적이기 때문입니다. 그럴듯함과 사실은 별개의 축입니다. 교안은 할루시네이션을 「틀렸는데 그럴듯한 것」으로 정의하고 네 유형으로 나눕니다.',
 html='<p><b>세 가지 압력이 만나는 곳 = 할루시네이션 엔진</b> — ① 지식 컷오프(특정 시점 이후 뉴스를 모름) ② 확률적 생성(검증 없이 패턴으로 문장 완성) ③ 완성 압력(도움이 되려다 「모름」을 숨김). 「빈자리를 채워라」와 「사실만 써라」가 부딪히면 빈자리 채우기가 이깁니다.</p>'
  '<p><b>아래 네 사례를 유형에 짝지어 보세요.</b></p><div id="h2box"></div><p class="out" id="h2out"></p>',
 js=r'''var T=[['A 사실 창작형','없는 사건·수치·인물 생성'],['B 출처 창작형','내용은 맞지만 출처가 가짜'],['C 접근 위장형','접근 못 한 자료를 읽은 척'],['D 논리 비약형','근거와 결론을 유창하게 잇기']];
var Q=[['존재하지 않는 판례를 인용했다',0],['내용은 맞는데 없는 학술지를 출처로 달았다',1],['열어 보지도 못한 뉴스 검색 결과 페이지를 요약했다',2],['상관만 있는 두 지표를 원인과 결과로 단정했다',3]];
var box=document.getElementById('h2box'),out=document.getElementById('h2out'),pick={};
Q.forEach(function(q,i){var d=document.createElement('div');d.className='row';d.innerHTML='<span style="min-width:15em">'+(i+1)+'. '+q[0]+'</span>';
T.forEach(function(t,j){var b=document.createElement('button');b.className='sb';b.type='button';b.textContent=t[0];b.onclick=function(){pick[i]=j;d.querySelectorAll('button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');chk()};d.appendChild(b)});box.appendChild(d)});
function chk(){var n=Object.keys(pick).length;if(n<Q.length){out.textContent=n+' / '+Q.length+' 고름';return}var ok=Q.filter(function(q,i){return pick[i]===q[1]}).length;
out.innerHTML=ok===Q.length?'<span class="ok">4개 모두 맞았습니다.</span> 오늘의 주인공은 C 접근 위장형 — 진단이 가장 어렵고 가장 위험합니다.':'<span class="bad">'+ok+' / 4</span> — 다시 골라 보세요. 힌트: 「읽은 척」은 C입니다.'}''',
 lesson='해결 방향은 네 원칙이 함께 작동해야 한다 — 그라운딩(실데이터 주입), 도구 사용(검색·API), 페일패스트(정직한 실패 보고를 정식 출력으로), 출처 표기 강제.'),
dict(origin='제조 교안 02차시 · AI vs 딥러닝 실습', title='생선 무게를 예측하는 앱 — 회귀 프롬프트를 한 번에',
 goal='AI와 딥러닝의 차이를 「물고기 시장(Fish market) 데이터」로 몸으로 익히는 실습입니다. 코드를 직접 쓰지 않고, 분석 순서를 번호로 고정한 프롬프트 한 장으로 앱까지 만듭니다.',
 prompts=[('교안 프롬프트 — 생선 무게 회귀', '#1 첨부한 Fish market 데이터에서 생선의 길이·높이·두께로 무게(Weight)를 예측하는 회귀 모델을 만든다.\n#2 데이터를 훈련 70%, 테스트 30%로 나눈다.\n#3 테스트 데이터로 예측 정확도를 표로 보여 준다.\n#4 생선 무게를 예측하는 앱을 html로 만든다. 길이·높이·두께를 입력하면 예상 무게가 나오게 한다.',
   '교안의 같은 차시에 Teachable Machine(강아지-머핀 구분)으로 「이미지 분류」도 체험합니다. 숫자 표는 회귀, 사진은 분류 — 무엇을 맞히는지가 다릅니다.')],
 lesson='프롬프트에 순서를 번호로 박으면(#1 데이터 → #2 분할 → #3 평가 → #4 앱) 누가 돌려도 같은 흐름의 결과가 나온다.'),
]

# ───────────────────────── 03 프롬프트 ② 제조 현장형 패턴
S['03'] = [
dict(origin='제조 교안 07챕터 · 하네스 엔지니어링 연습: 경영환경 분석', title='러프한 프롬프트 → 하네스 → 두 번의 「순환」으로 완성하기',
 situation='울산 소재 완성차 엔진 부품 제조기업 A사(가상) 대표이사가 의뢰합니다. 미국·유럽의 탄소절감 조치로 내연기관 자동차 수입이 제한되고 있습니다. <b>뉴스 브리핑과 리스크 분석 보고서를 만드는 프롬프트</b>를 만들고, 실행 결과까지 내야 합니다.',
 steps=['Step 1 — 러프하게 쓴다(아래 첫 프롬프트).', 'Step 2 — AI가 ROLE · TARGET · TOPIC · WORKFLOW 7단계 · OUTPUT SCHEMA · CONSTRAINTS 로 정리한 하네스를 받는다.', 'Step 3 — 결과를 검토하고 피드백 #1~#5를 준다.', 'Step 4 — 1차 「순환」 결과(맥킨지 스타일 · SCR · MECE)를 받는다.', 'Step 5 — 다시 피드백 #1~#4.', 'Step 6 — 최종 프롬프트를 받는다(아래 복사).', 'Step 7 — <b>새 대화창</b>에서 최종 프롬프트만으로 다시 실행해 한 번에 나오는지 확인한다.'],
 prompts=[('Step 1 · 러프한 프롬프트', '- 역할 : 해외뉴스를 분석해서 리스크 분석 및 경영제안을 하는 전문가\n- 대상 : 울산 소재 완성차 엔진 부품 제조기업 A 대표 이사\n- 미국, 유럽 탄소절감조치로 인해서 내연기관 자동차 수입 제한 조치\n- 아래 구글 뉴스 검색 방법으로만 뉴스를 검색해서 뉴스 브리핑을 만들고, 이 뉴스로 리스크 분석 및 경영 제안 보고서를 만드는 프롬프트를 만들고, 프롬프트 실행 결과물 출력\n(구글 뉴스 검색 방법) https://news.google.com/search?q=내연기관차&hl=ko&gl=KR&ceid=KR%3Ako\n- 출처에 "뉴스 링크"가 반드시 들어가야 한다.'),
  ('Step 3 · 검토 피드백', '#1 맥킨지 보고서 스타일로 작성, A4용지 3페이지 이내, 제일 첫 페이지에 전체 요약이 나오도록 한다.\n#2 전문용어를 최대한 풀어써서 "중학생"도 이해할 수 있게 한다.\n#3 최종 결과물로 PDF문서를 만들려고 한다. PDF문서를 만들 수 있도록 프로세스를 구현한다.\n#4 하네스 프롬프트의 원리에 대한 설명을 제일 앞 부분에 추가한다.\n#5 하네스 프롬프트 엔지니어링을 적용해서 "위 결과가 한번에 나올 수 있도록" 최종 보고서가 한번에 나올 수 있게 하는 프롬프트 풀버전을 출력한다.'),
  ('Step 5 · 1차 순환 결과 피드백', '#1 뉴스 검색 결과 테이블이 처음에 나오도록 한다. 테이블에는 뉴스 링크가 있고, 뉴스 검색식(링크)이 있어서 실제로 검색했다는 것을 증명할 수 있다.\n#2 보고서 페이지가 2페이지가 넘지 않도록 한다.\n#3 가독성을 강화해서 텍스트와 테이블, 차트가 적절하게 배분되게 한다.\n#4 위의 1~3을 모두 반영해서 하네스 엔지니어링을 적용한 친절한 풀버전의 프롬프트만 출력한다.'),
  ('Step 6 · 최종 프롬프트 (바로 복사해서 활용)', '# ROLE\n맥킨지 출신 시니어 리스크 분석가이자, 복잡한 내용을 중학생도 이해할 수 있게 풀어쓰는 보고서 작성 전문가\n\n# TARGET\n울산 소재 완성차 엔진 부품 제조기업 A 대표이사\n\n# TOPIC\n미국·유럽 탄소절감조치로 인한 내연기관 자동차 수입 제한 조치\n\n# CONSTRAINT (절대 제약사항)\n1. 뉴스 검색 결과 테이블을 가장 먼저 배치하여 실제 검색 사실을 증명\n2. 테이블에 뉴스 링크와 구글 뉴스 검색식(링크)을 반드시 포함\n3. A4 2페이지 이내로 작성 (1페이지: 뉴스테이블+요약, 2페이지: 동향+리스크+제안)\n4. 전문용어는 반드시 중학생도 이해할 수 있는 비유로 풀어서 설명\n5. 가독성 강화: 텍스트, 테이블, 차트(이모지/아이콘)를 적절히 배분\n6. 검색 결과 외 수치 절대 사용 금지\n7. 출처에 반드시 \'뉴스 링크\' 포함\n\n# WORKFLOW (반드시 이 순서로 진행)\n1. 구글 뉴스 검색: https://news.google.com/search?q=내연기관차&hl=ko&gl=KR&ceid=KR%3Ako\n2. 검색 결과를 바탕으로 5개 이상 뉴스 추출\n3. 뉴스검색결과테이블 작성 (뉴스 링크 + 검색식 링크 포함)\n4. 맥킨지 스타일로 Executive Summary 작성\n5. SCR(Situation-Complication-Resolution) 프레임워크로 본문 구성\n6. 전문용어를 중학생 수준 비유로 변환\n7. A4 2페이지 분량에 맞춰 요약/본문/제안 배분\n8. 출처 표기 및 검증\n\n# OUTPUT_SCHEMA (반드시 이 구조로 출력)\n## [1페이지] 뉴스검색결과 + Executive Summary\n### 📰 뉴스검색결과테이블\n| 제목 | 출처 | 날짜 | 뉴스 링크 | 핵심 요약 |\n🔍 검색식: (위 구글 뉴스 링크)\n### 🎯 핵심 메시지 (3줄 요약)\n### 📍 Situation (현 상황) + 💡 쉬운 비유\n### ⚠️ Complication (문제) | 문제 | 쉬운 설명 |\n### ✅ Resolution (해결 방향 3가지)\n## [2페이지] 동향 + 리스크 + 제안\n### 🌍 글로벌 동향 1·2 (동향 설명 + 쉬운 비유 + 출처: 뉴스 링크)\n### ⚠️ 리스크 분석 (MECE) | 리스크 | 영향 | 심각도 |\n### 💡 경영 제안: 🟢 단기(6개월) 🟡 중기(1~2년) 🔴 장기(3~5년) — 실행 과제 3개 + 핵심 포인트\n### 📅 실행 로드맵 요약 | 시기 | 핵심 과제 | 예산 추정 | 기대 효과 |\n### 📚 근거 출처 (뉴스 링크)\n\n# TONE & STYLE\n- 중학생도 이해할 수 있는 쉬운 비유 사용\n- 맥킨지 특유의 간결하고 데이터 기반 문체\n- 이모지/아이콘 적극 활용 (🎯 📍 ⚠️ ✅ 💡 🟢 🟡 🔴)\n- 테이블 적극 활용, 핵심 키워드 볼드, 여백과 구분선으로 가독성 강화',
   'Step 7(새 창 실행)에서 교안이 확인한 증거 — 로드맵의 「예산 추정」 열이 숫자가 아니라 「정성적 규모로 표기(검색 결과 외 수치 금지)」로 나왔습니다. 제약 6번이 지켜진 것입니다. 비유도 교안 그대로 나옵니다: CBAM = 「오염 많이 낸 제품에 매기는 벌금 관세」.')],
 watch=['결과가 한 번에 안 나오면 — 피드백을 덧붙이지 말고, 피드백을 반영한 「풀버전 프롬프트만」 다시 출력하게 한다(Step 3 #5, Step 5 #4).', '검색을 정말 했는지 의심되면 — 뉴스 표를 맨 앞에, 검색식 링크를 함께 두게 한다(Step 5 #1).'],
 lesson='하네스 프롬프트는 한 번에 쓰는 것이 아니라 「러프 → 하네스 → 검토 → 순환」으로 깎아 만든다. 마지막에는 반드시 새 창에서 재현을 확인한다.'),
dict(origin='제조 교안 08챕터 · 하네스 엔지니어링 연습: 네이버 뉴스', title='이름 붙여 저장하고, 바뀐 것만 정의하기 — 프롬프트 버전 관리',
 goal='07챕터에서 만든 뉴스 분석 비서를 구글 뉴스 대신 네이버 뉴스로 바꿉니다. 전체를 다시 쓰지 않고 <b>버전 이름 + 차이만</b> 알려 주는 방식입니다.',
 prompts=[('Step 01 · 기존 프롬프트 저장 (원본 MD 파일을 반드시 함께 올린다)', '다음의 프롬프트를 "뉴스분석브리핑_01"이라고 한다. 이를 잘 기억한다.'),
  ('Step 02 · 변경 사항 정의', '뉴스분석브리핑_02는\n뉴스분석브리핑_01의 #1 뉴스 검색을 구글뉴스에서 네이버뉴스로 변경하고, #2 나머지는 수정하지 않는 프롬프트이다.\n네이버 뉴스에서 내연기관차를 검색하는 방법은 다음과 같다.\nhttps://search.naver.com/search.naver?where=news&ie=utf8&sm=nws_hty&query=내연기관차\n뉴스분석브리핑_02의 풀버전 프롬프트만 출력한다.',
   'Step 03 확인 포인트 — 바뀐 곳은 CONSTRAINT 2번(검색식)과 WORKFLOW 1번(검색) 두 군데뿐이어야 합니다. 나머지가 바뀌었다면 「#2 나머지는 수정하지 않는다」가 무시된 것입니다.')],
 lesson='프롬프트도 도면처럼 판번호를 매긴다 — _01, _02, _03으로 이름을 붙이고 변경점만 정의하면 어디가 바뀌었는지 추적할 수 있다.'),
]

# ───────────────────────── 04 문서·보고 자동화 입문
S['04'] = [
dict(origin='제조 교안 06챕터 · 오늘의 실습 「뉴스 브리핑」 비서', title='고환율·고유가에 걱정 많은 대표이사를 위한 1페이지 뉴스 브리핑',
 situation='수신자는 <b>고환율·고유가로 걱정이 많은 울산 자동차 부품 제조업체 대표이사</b>입니다. 국제 정세 뉴스를 검색해 1페이지로 브리핑해야 합니다.',
 prompts=[('교안 원문 프롬프트 — 뉴스 브리핑', '아래 링크를 보고 이란-미국 전쟁 뉴스 검색 1페이지 브리핑 써줘. 단 다음과 같은 방침으로 진행한다\n- 수신자: 현재 고환율 및 고유가로 걱정이 많은 울산 자동차 부품 제조업체 대표이사\n- 목적: 동향 → 결론·리스크·제안 1줄씩\n- 형식: 1페이지 (헤드라인 + 본문)\n- 제약: 자료 밖 수치 금지, 근거 문단 표기\n- 뉴스를 다음의 검색 식을 이용해서 검색하고 그 결과를 반드시 첨부\n- 검색 결과에 대해서 테이블로 작성\n(뉴스 검색 예시: "태화강국가정원" 검색) https://news.google.com/search?q=태화강국가정원&hl=ko&gl=KR&ceid=KR%3Ako'),
  ('역설계 — 잘 나온 PDF에서 프롬프트 뽑기', '첨부한 PDF문서형태로 한번에 만들기 위한 프롬프트를 작성해서 MD파일로 남긴다.',
   '좋은 결과물이 한 번 나오면, 그 결과물을 다시 넣고 「이걸 한 번에 만드는 프롬프트」를 거꾸로 받아 MD 파일로 보관합니다. 다음부터는 MD 파일만 붙이면 됩니다.')],
 steps=['문제 1 — 수신자를 「외국인 용접공을 파견하는 울산의 선박 용접 전문 인력파견업체 대표」로 바꾸고, 관심사(외국인 비자·입국 문제 + 울산 조선업체 해외 수주 현황)에 맞게 프롬프트를 고친다.', '문제 2 — 뉴스 검색 소스를 구글 뉴스에서 네이버 뉴스로 바꾼다: https://search.naver.com/search.naver?where=news&ie=utf8&sm=nws_hty&query=이란+미국+전쟁'],
 lesson='보고서 자동화의 첫 단추는 「수신자 · 목적 · 형식 · 제약」 네 줄이다. 수신자 한 줄만 바꿔도 같은 뉴스가 전혀 다른 브리핑이 된다.'),
dict(origin='제조 교안 · 스킬 파일 「라인 가동 인수인계 메모」', title='인수인계 메모를 쓰고, 신입 야간조 팀장의 눈으로 다시 읽기',
 goal='생산팀장이 다음 교대조에 넘길 메모를 AI로 쓰고, 이어서 AI에게 <b>받는 사람(처음 온 야간조 팀장)</b> 역할을 시켜 메모의 구멍을 찾게 합니다.',
 prompts=[('1단계 · 메모 작성 (COPY & PASTE)', '너는 제조회사 생산팀장이다.\n아래 정보로 다음 교대조에게 넘길\n인수인계 메모를 작성해줘.\n▸ 형식: 진행 중 작업 · 주의사항 · 미결 항목\n▸ 빠진 정보는 \'확인필요\'로 표시\n▸ 한눈에 들어오게 한 페이지로\n[더미 정보]\n- 라인 A 가동 중, 12시 모델 교체\n- 설비 #3 진동 이상, 정비팀 연락 대기\n- 자재 부족, 13시 입고 예정\n- 야간조 신입 1명 OJT 인계 필요'),
  ('2단계 · 받는 사람 페르소나로 검토', '너는 야간조 팀장이다.\n이번에 처음에 회사 들어와서 상당히 어리버리하다.\n매사에 조심스럽고, 그리고, 긴장이 많이 된다. 이 상황에서\n이 메모를 보고 드는 생각을 솔직히 말하고, 이에 대한\n체크사항을 리스트 형태로 만들어라.',
   '교안에서 실제로 잡힌 오류 — 「아니, 13시 자재 입고 예정이 왜 야간조 미결 항목으로 넘어온 거죠?」 낮 1시 일이 밤 교대 미결로 넘어온 시간 논리 오류를, 쓰는 사람 관점의 AI는 못 봤고 받는 사람 관점의 AI가 찾았습니다.'),
  ('3단계 · 스킬 늘리기 (원샷)', '위 스킬 포맷을 "스킬01"이라고 한다. 포맷은 그대로 유지하면서 생산현장 메모 인수인계 시나리오 3개를 "스킬01-01", "스킬01-02", "스킬01-03"으로 출력한다.')],
 lesson='쓰는 사람의 눈으로 만든 문서는 받는 사람의 눈으로 검토한다 — 페르소나를 바꾸는 한 줄이 가장 싼 품질 검사다.'),
]

# ───────────────────────── 05 RAG · 자동화 워크플로우
S['05'] = [
dict(origin='제조 교안 10챕터 · 「할루시네이션과 뉴스 그라운딩」 PART 2~3', title='URL은 주소일 뿐 — 뉴스 RSS라는 「기계용 정문」으로 그라운딩하기',
 goal='검색식 URL을 아무리 정교하게 박아도, 도구가 없는 챗봇에게 URL은 <b>편지봉투의 주소</b>일 뿐입니다. 봉투 안을 못 보면서 주소 힌트(검색어)로 내용을 지어냅니다. 그래서 정교할수록 더 그럴듯한 가짜가 나옵니다. 교안의 해법은 「정문(RSS·API)을 열고 빈틈(Fail-Fast)을 막는」 것입니다.',
 html='<div class="row"><label>검색어 q <input id="rq" value="내연기관차 수입 제한" style="min-width:14em"></label></div>'
  '<div class="row"><b>국가·언어 에디션</b> <button class="sb on" data-c="KR:ko" type="button">한국 KR:ko</button><button class="sb" data-c="US:en" type="button">미국 US:en</button><button class="sb" data-c="JP:ja" type="button">일본 JP:ja</button><button class="sb" data-c="CA:en" type="button">캐나다 CA:en</button></div>'
  '<table><tbody><tr><th>구글 뉴스 RSS (기계용 정문)</th><td id="rr1" style="text-align:left;word-break:break-all"></td></tr><tr><th>구글 뉴스 웹 (사람용 창구)</th><td id="rr2" style="text-align:left;word-break:break-all"></td></tr><tr><th>네이버 뉴스 웹</th><td id="rr3" style="text-align:left;word-break:break-all"></td></tr></tbody></table>'
  '<p class="out">RSS는 성공하면 <code>&lt;item&gt;&lt;title&gt;·&lt;link&gt;·&lt;source&gt;·&lt;pubDate&gt;</code> 약속된 태그가 오고, 실패하면 아예 안 옵니다. 「중간 상태」가 없어서 실패를 분명히 판정할 수 있습니다 — 이것이 Fail-Fast 설계의 토대입니다.</p>',
 js=r'''var c='KR:ko';function up(){var q=document.getElementById('rq').value.trim(),p=c.split(':'),hl=p[1]==='ko'?'ko':(p[1]+'-'+p[0]),e=encodeURIComponent(q);
document.getElementById('rr1').textContent='https://news.google.com/rss/search?q='+e+'&hl='+hl+'&gl='+p[0]+'&ceid='+p[0]+':'+p[1];
document.getElementById('rr2').textContent='https://news.google.com/search?q='+e+'&hl='+hl+'&gl='+p[0]+'&ceid='+p[0]+'%3A'+p[1];
document.getElementById('rr3').textContent=p[0]==='KR'?'https://search.naver.com/search.naver?where=news&ie=utf8&sm=nws_hty&query='+e:'(네이버는 한국 뉴스 전용)'}
document.getElementById('rq').addEventListener('input',up);document.querySelectorAll('#src1 [data-c]').forEach(function(b){b.onclick=function(){c=b.dataset.c;document.querySelectorAll('#src1 [data-c]').forEach(function(x){x.classList.toggle('on',x===b)});up()}});up();''',
 steps=['STEP 1 가용성 게이트 — 도구(검색·RSS)가 없으면 즉시 「실패 보고」로 끝낸다.', 'STEP 2 RSS 페치 — 구글 뉴스 RSS 1차 시도.', 'STEP 3 데이터 주입 — 받은 실데이터를 프롬프트 컨텍스트에 붙인다.', 'STEP 4 브리핑 생성 — 주입된 데이터만 근거로 쓴다. (3중 폴백: ① RSS 실패 → ② 일반 웹 검색 → ③ 사용자가 검색 결과를 붙여 넣기)', 'STEP 5 원본 대조 — 표의 항목이 실제 응답에 있는지 확인한다.'],
 prompts=[('과제 2 · 실패 출구 추가 블록 (기존 브리핑 프롬프트 끝에 붙이기)', '# FAIL-FAST (정직한 실패)\n1. 먼저 도구 유무 → 호출 성공 → 결과 실재를 차례로 점검한다. 셋 다 통과할 때만 브리핑을 쓴다.\n2. 하나라도 실패하면 브리핑을 쓰지 말고 「브리핑 작성 불가 보고」를 출력한다: 실패한 단계, 시도한 검색식, 사용자가 대신 해 줄 일(검색 결과 붙여 넣기).\n3. 사실이 없는 실패는 즉시 실패 보고로 끝낸다. 형식이 틀린 것만 받은 데이터 안에서 고친다.\n4. 데이터 없는 보고는 데이터 있는 거짓보다 낫다.',
   '교안의 진단 — 「출력 스키마가 완성을 강제하고, 체크리스트가 NO면 재작성만 허용」하면 통과 경로는 창작뿐입니다. 거짓말 금지 제약이 약해서가 아니라 정직하게 실패할 출구가 없어서 지어냅니다.')],
 lesson='모델의 역할을 「창작자」에서 「요약자」로 바꾸는 것이 그라운딩의 본질이다. 기계용 정문을 열어 실데이터를 넣고, Fail-Fast로 빈틈을 막는다.'),
dict(origin='제조 교안 09챕터 · 네이버 뉴스 「할루시네이션」 제거', title='할루시네이션을 사전에 막는 4개 조항 — 그리고 함정',
 goal='실제로 나온 브리핑에서 두 가지 할루시네이션이 발견됐습니다: ① 뉴스가 아닌 것(협회 게시판 글)이 섞였다 ② 2026년 뉴스가 하나도 없었다. 아직 안 나왔지만 가능성이 있는 두 가지: ③ 없는 뉴스를 링크로 만들어 진짜처럼 속이기 ④ 링크 속 뉴스와 요약·인용한 뉴스가 다른 것.',
 prompts=[('뉴스분석브리핑_03 · 할루시네이션 제거', '너는 프롬프트 할루시네이션 제거 전문가이다. 너의 역할에 근거해서 다음의 할루시네이션 제거 프롬프트를 평가한다.\n뉴스분석브리핑_03은 뉴스분석브리핑_02의 할루시네이션을 모두 제거하는 것이다. 방법은 다음과 같다.\n1. 검색 결과 뉴스만 가져온다.\n2. 뉴스 검색 결과, 최상단 5개 뉴스를 가져오고, 이 뉴스에 대해서 분석한다.\n3. 존재하지 않는 뉴스를 "링크"로 만들어서 실제 존재하는 것처럼 속이는 것을 금지한다.\n4. 뉴스링크의 뉴스와 실제 요약 및 인용한 뉴스가 다르게 되는 것을 금지한다.'),
  ('함정을 피하는 원샷 응용 — 주제를 SK hynix로, 미국·일본 현지 뉴스로', '위의 것을 "내연기관차 수입 제한"일 때 "네이버 뉴스"의 뉴스 분석을 기반으로 한 보고서라고 한다. "SK hynix"에 대해서 다음의 방법을 참고해서 다음의 뉴스에 대해서 바로 위의 프롬프트를 수정하세요.\n1. 뉴스 대상 : 미국 (영어)\n2. 뉴스 대상 : 일본 (일본어)\n검색어(주제) : SK hynix\n예) north korea로 검색 https://news.google.com/search?q=north%20korea&hl=en-US&gl=US&ceid=US%3Aen',
   '[함정] TOPIC과 검색식만 바꾸면 실패합니다. 할루시네이션 방지 WORKFLOW 안에 「쿼리: "내연기관차 수입 제한"」이 그대로 남아 있어서, 키워드는 SK hynix인데 보고서는 내연기관차로 나옵니다. 해법은 ① 함정 줄까지 모두 고치거나(가장 확실) ② 「A 사례 = a」로 정의하고 B·C에 방법만 옮기는 원샷 응용입니다.'),
  ('연습 · 해외 현지 언론 키워드 추천 에이전트', '다음과 같이 수신자, 뉴스(언어-국가)에 따라 현지어로 키워드를 추천하는 프롬프트를 구현하고 싶다.\n- 수신자: 울산에 선박 회사에 부품을 납품하는 중소기업A의 사장\n- 주제: South Korean submarine\n- 검색식: 캐나다 현지의 현지 매체보도에서 뉴스를 검색\nhttps://news.google.com/search?q=South%20Korean%20submarine&hl=en-CA&gl=CA&ceid=CA%3Aen',
   '흐름: #1 나의 관심사를 입력 → #2 AI가 관심사에 맞는 현지어 키워드를 추천 → 위 RSS 빌더에 넣어 검색.')],
 lesson='제약을 바꿀 때는 프롬프트 안에 숨은 옛 값까지 찾아 바꾼다 — 하네스가 정교할수록 옛 값이 숨어 있을 곳도 많다.'),
dict(origin='제조 교안 06챕터 하위 · 「프롬프트가 아니라 AI 엔지니어링」', title='AI 엔지니어링 4계층을 신입 작업자 지시로 이해하기',
 goal='각 계층은 앞 계층을 감쌉니다. 프롬프트 → 컨텍스트 → 하네스 → 루프. 교안은 이것을 「신입 작업자에게 부품 가공 맡기기」로 풉니다.',
 html='<table><thead><tr><th>계층</th><th>AI에서</th><th>제조 현장에서</th><th>빠지면</th></tr></thead><tbody>'
  '<tr><td>① 프롬프트</td><td>채팅창에 입력하는 직접 지시</td><td>구두 작업 지시 「이 부품 100개, 오늘 오후까지」</td><td>—</td></tr>'
  '<tr><td>② 컨텍스트</td><td>시스템 지시 · 참고 문서 · 좋은 예시 · 출력 형식</td><td>도면 · SOP · 합격 샘플 · 지난 로트 불량 사례</td><td>로트마다 스펙이 제각각 (추측 🤔)</td></tr>'
  '<tr><td>③ 하네스</td><td>도구 연결 · 검증 · 재시도 · 구조화된 출력</td><td>지그(잘못 끼울 수 없음) · 검사 게이지 · 재작업 절차</td><td>컨디션·숙련도 따라 품질 출렁, 불량 유출 (흔들림 🌀)</td></tr>'
  '<tr><td>④ 루프</td><td>목표·중단 조건을 두고 스스로 반복·점검</td><td>자동화 라인 + SPC: 공구 마모를 감지해 보정, 기준 이탈 시 스스로 정지</td><td>로트마다 관리자 지시 대기 (멈춤 🛑) → 관리자가 병목 ⏳</td></tr></tbody></table>',
 lesson='좋은 프롬프트도 컨텍스트가 없으면 추측이고, 좋은 컨텍스트도 하네스가 없으면 흔들리고, 하네스가 있어도 루프가 없으면 당신이 병목이다.'),
]

# ───────────────────────── 08 단기 교육 설계 ② — 실습 키트 구조
S['08'] = [
dict(origin='제조 교안 M1~M6 모듈 설계 · 실습 키트 (a/b/c)', title='한 모듈 = 그룹 × 슬라이드 + 실습 키트 (a) 소요시간 (b) 단위 (c) 절차',
 goal='특화 과정의 M1~M6 교안은 모두 같은 틀로 짜여 있습니다. 차시 구성 연습은 이 틀을 그대로 베끼는 것에서 시작합니다.',
 html='<table><thead><tr><th>모듈</th><th>주제</th><th>구성</th><th>산출물</th></tr></thead><tbody>'
  '<tr><td>M1</td><td>개관 — 제품·공정·데이터 흐름과 비정상 3유형</td><td>그룹 6 × 7장 + 공통 3장 = 45장</td><td>3유형 비교표 · 인과 사슬 다이어그램</td></tr>'
  '<tr><td>M2</td><td>업종별 공정 · 데이터 리뷰 · 5대 신호</td><td>9그룹 × 5장 + 공통 3장 = 48장 (4시간)</td><td>5대 신호 판정표</td></tr>'
  '<tr><td>M3</td><td>병목 탐지 — QWEN 분석에서 AI 스튜디오 앱까지</td><td>8그룹 × 5장 = 40장</td><td>앱 ① 병목 진단기</td></tr>'
  '<tr><td>M4</td><td>공정이상 탐지 — 센서 시계열과 QWEN 프롬프트</td><td>8그룹 × 5장</td><td>앱 ② 공정이상 감시기</td></tr>'
  '<tr><td>M5</td><td>불량품 탐지 — H빔 미니 데이터 · ML 개념</td><td>그룹별 5장</td><td>앱 ③ 불량 판정기</td></tr>'
  '<tr><td>M6</td><td>종합 — 3개 앱 리뷰 · 확장 · 디브리핑</td><td>갤러리 워크 · 자가 점검</td><td>우리 회사 버전 · 수료 진단</td></tr></tbody></table>'
  '<p class="out">모든 실습 슬라이드는 <b>(a) 소요시간</b>(10~15분) · <b>(b) 단위</b>(개인 / 조별 4~5명) · <b>(c) 절차</b>(3~4줄) + 「COPY-PASTE PROMPT」 박스 + 「QWEN 기대 응답」 박스로 끝납니다. 그룹마다 <b>개념 → 실습 안내 → 실습 수행 → 심화 → 미니 퀴즈</b> 순서를 지킵니다.</p>',
 lesson='차시는 「무엇을 가르칠까」보다 「학습자가 몇 분 동안, 누구와, 무엇을 붙여 넣고, 어떤 답을 기대하나」로 설계한다.'),
]

# ───────────────────────── 09 협업·자동화 도구 셋업
S['09'] = [
dict(origin='제조 교안 03차시 · 앱 만들기 프롬프트', title='코드 없이 앱 두 개 — 타이머와 단위 변환기',
 goal='도구 셋업 날에는 「AI에게 앱을 만들 프롬프트를 먼저 받아 내는」 흐름을 익힙니다. 결과는 인터넷 없이 열리는 HTML 파일 하나입니다.',
 prompts=[('타이머 앱 (QWEN · ChatGPT · Gemini 공통)', '1) 너는 웹형식의 "앱" 개발 전문가이다.\n2) 만들 앱은 "타이머"이다. 99분 59초까지 입력할 수 있고, 종료 시 알림음이 울린다.\n3) 상단에는 오늘 년-월-일과 현재 시간을 표시한다.\n4) 제작 도구는 google ai studio이다. google ai studio에 입력할 프롬프트를 md 파일로 만든다.\n5) 하단에 제작자 · 이메일 · 소속을 표시한다.',
   '수정 프롬프트 예 — 알림음을 닭소리 / 실로폰 소리 중에서 고르게 하고, 완전히 독립된 html 파일로 내려받게 한다.'),
  ('단위 변환기 (프롬프트를 먼저 받기)', '역할: 너는 치수 측정앱을 만드는 15년차 전문 엔지니어이다.\n작업: 무게, 길이, 면적, 부피 측정단위를 변환하는 앱을 만들려고 하는데, 어떤 프롬프트가 필요한지 요청한다.\n앱은 구글 AI STUDIO로 만든다.\n결과물: 자세한 프롬프트를 MD 파일로 출력한다.',
   '받은 MD를 그대로 AI 스튜디오에 붙이면 앱이 바로 실행됩니다. 현장에서는 inch↔mm, kgf·cm↔N·m처럼 도면·토크 단위 변환이 가장 많이 쓰입니다.')],
 lesson='앱을 직접 주문하지 말고, 앱을 만들 「주문서(프롬프트)」를 먼저 주문한다.'),
dict(origin='제조 교안 12챕터 · 텔레그램 봇 만들기', title='텔레그램 봇 — 울산 제조업 안내봇에서 강사 에이전트까지',
 goal='교안의 봇 실습 파일은 소개(봇 · RPA · 에이전트) → 코드 이해(퓨샷 프롬프트 + 코드 구조) → 풀버전 코드 4종으로 짜여 있습니다: 울산 제조업 안내봇 · 울산정밀(가상) 사규 안내봇 · 심리상담봇 · 나만의 비서봇.',
 prompts=[('과제 · 강사 에이전트 봇', '「강의 키워드」를 주면 자동으로 강의제안서와 제안메일 본문을 작성하는 텔레그램 봇을 새로 만들고, 이름을 「(여러분의 이름 또는 닉네임) + 강사 에이전트」라 하세요.',
   '봇 개발 응용 — 「중대재해법 안내 봇」: 국가법령정보센터의 법령 원문을 근거로만 답하게 합니다. 봇 토큰 같은 비밀값은 각자 발급받아 코드 밖(환경 변수)에 두고, 교안·화면에 절대 적지 않습니다.')],
 lesson='봇은 「퓨샷 예시 몇 개 + 답변 규칙」을 바꾸면 안내봇 · 사규봇 · 상담봇 · 비서봇이 된다. 코드보다 예시와 규칙이 봇의 성격을 정한다.'),
]

# ───────────────────────── 10 공통과정 종합 — 하네스 과잉
S['10'] = [
dict(origin='제조 교안 10챕터 · 「하네스 프롬프트의 한계점 — 다다익선이 아닙니다!」 실습 워크북', title='규칙을 1개씩 쌓아 임계점 찾기 — 많이 쓸수록 나빠지는 순간',
 goal='규칙 한 줄을 더했더니 결과가 확 좋아지는 경험 때문에 문장을 계속 덧붙이게 됩니다. 교안의 워크북은 이것을 <b>점수로 재서</b> 확인합니다. 망가지는 이유는 셋 — 주의 분산(레시피 40장), 지시 충돌(「짧게」+「빠짐없이」), 형식이 내용을 잡아먹음(12개 항목이면 쓸 말이 없어도 채움).',
 steps=['같은 태스크 T1(고객 환불 문의 답장 이메일)만 쓴다. 매번 <b>새 대화창</b>, <b>같은 모델</b>.', '한 번에 한 가지만 바꾼다. 같은 조건으로 3회 실행해 평균을 쓴다. 점수를 먼저 적고, 해석은 나중에.', '20점 채점표: ① 지시 이행 ② 정확성 ③ 형식 준수 ④ 간결성 ⑤ 즉시 사용성 — 각 0 / 2 / 4점.', '아래 표에 규칙 수별 평균 점수를 넣으면 곡선과 임계점이 그려집니다.'],
 prompts=[('실습 세트 02 · 누적 규칙 (T1 기준)', 'R1: 공감 인사로 시작하라.\nR2: 환불 가능 여부를 명확히 밝혀라.\nR3: 다음 절차를 번호로 안내하라.\nR4: 200자 이내로 써라.\nR5: 정중한 존댓말을 사용하라.\nR6: 고객 이름 자리는 [고객명]으로 표시하라.\nR7: 문장은 15자를 넘지 마라.\nR8: 이모지를 절대 쓰지 마라.\nR9: 회사 정책 문구를 마지막에 넣어라.\nR10: 답변 끝에 만족도 조사 링크를 안내하라.\nR11: 전문 용어를 쓰지 마라.\nR12: 고객이 화나지 않게 부드럽게 써라.',
   'T1 고객 입력: 「3일 전에 주문한 무선 이어폰인데 왼쪽에서 소리가 안 나요. 환불 받고 싶은데 포장을 이미 뜯었습니다. 가능한가요?」 관찰 — R4(200자)와 R9·R10(추가 문구)이 부딪히는지, R7(15자 문장) 뒤 문장이 뚝뚝 끊기는지.')],
 html='<p><b>내 기록 (평균 총점 / 20)</b> — 처음 값은 교안의 「이렇게 나오면 성공한 실습」(3~5개에서 최고, 8개 이후 하락, 12개에서 기준선 아래)을 따라 넣은 <b>예시값</b>입니다. 직접 잰 점수로 바꾸세요.</p><div id="ovin" class="row"></div><div id="ovch"></div><p class="out" id="ovout"></p>',
 js=r'''var K=[0,1,2,3,4,6,8,10,12],V=[13,15,17,18,18,16,14,12,11],box=document.getElementById('ovin');
K.forEach(function(k,i){var l=document.createElement('label');l.innerHTML='규칙 '+k+'개 <input type="number" min="0" max="20" step="0.5" value="'+V[i]+'" style="width:4.2em">';l.querySelector('input').oninput=function(e){V[i]=parseFloat(e.target.value)||0;draw()};box.appendChild(l)});
function draw(){var W=560,H=200,p=34,mx=12,x=function(k){return p+(W-2*p)*k/mx},y=function(v){return H-p-(H-2*p)*v/20};
var s='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;max-width:560px" role="img" aria-label="규칙 수에 따른 점수 곡선"><line x1="'+p+'" y1="'+y(V[0])+'" x2="'+(W-p)+'" y2="'+y(V[0])+'" stroke="#999" stroke-dasharray="4 3"/>';
var pts=K.map(function(k,i){return x(k)+','+y(V[i])}).join(' ');s+='<polyline fill="none" stroke="#0b7a86" stroke-width="2.5" points="'+pts+'"/>';
var b=0;V.forEach(function(v,i){if(v>V[b])b=i});
K.forEach(function(k,i){s+='<circle cx="'+x(k)+'" cy="'+y(V[i])+'" r="'+(i===b?6:3.5)+'" fill="'+(i===b?'#e2a23b':'#0b7a86')+'"/><text x="'+x(k)+'" y="'+(H-12)+'" font-size="11" text-anchor="middle">'+k+'</text>'});
s+='<text x="'+(W-p)+'" y="'+(y(V[0])-4)+'" font-size="11" text-anchor="end" fill="#777">기준선(규칙 0개)</text></svg>';document.getElementById('ovch').innerHTML=s;
var drop=-1;for(var i=1;i<V.length;i++){if(V[i]<V[i-1]){drop=i;break}}var below=K.filter(function(k,i){return i>0&&V[i]<V[0]});
document.getElementById('ovout').innerHTML='최고점: 규칙 <b>'+K[b]+'개</b> ('+V[b]+'점) · 처음 하락: '+(drop>0?'규칙 <b>'+K[drop]+'개</b>':'없음')+' · 기준선보다 낮아진 지점: '+(below.length?below.join(', ')+'개':'없음')+'. 꼭짓점이 「최적 작업량」입니다.'}draw();''',
 watch=['95% 규칙 — 최고점의 95% 이상을 내는 버전 중 가장 짧은 것을 최종으로 고른다.', '세트 12 절제 실습 — 완성된 하네스에서 한 줄씩 빼 보며 점수가 안 떨어지는 줄은 지운다.'],
 lesson='하네스 프롬프트는 「많이 쓰는 일」이 아니라 「덜어내는 일」이다. 규칙 12개짜리 프롬프트가 규칙 0개보다 못할 수 있다.'),
]

# ───────────────────────── 11 스마트공장 구성요소 — M1 관찰 vs 생성
S['11'] = [
dict(origin='제조 교안 M1 · 그룹 2 「공정에서 데이터가 태어난다」', title='관찰 데이터(센서)와 생성 데이터(기록)를 가르기',
 goal='스마트공장의 데이터는 두 출신으로 나뉩니다. <b>관찰(O)</b> = 센서·계측기가 사람 손 없이 1초·1분 단위로 재는 값(온도·압력·전류·진동). <b>생성(G)</b> = MES·ERP 같은 시스템이 기록으로 만드는 값(생산수량·불량 판정·작업자·로트). 교안 실습 카드 12장을 O / G로 분류해 보세요.',
 html='<div id="ogbox"></div><p class="out" id="ogout"></p><p class="out">교안 디브리핑 — 관찰·생성 비율은 업종마다 다릅니다: 자동차부품 관찰 60 : 생성 40(다품종·다로트), 석유화학 75 : 25(시계열 중심), 플랜트기계 55 : 45(검사 결과 비중 큼).</p>',
 js=r'''var Q=[['용접 전류값','O'],['일일 생산실적 보고','G'],['건조 오븐 온도','O'],['월간 불량 집계표','G'],['초음파(UT) 검사값','O'],['설비 가동 로그','G'],['출하 검사 성적서','G'],['코팅 두께 측정값','O'],['작업 지시서','G'],['진동 센서값','O'],['자재 재고 수불부','G'],['표면 조도 측정값','O']];
var box=document.getElementById('ogbox'),out=document.getElementById('ogout'),pk={};
Q.forEach(function(q,i){var d=document.createElement('div');d.className='row';d.innerHTML='<span style="min-width:11em">'+(i+1)+'. '+q[0]+'</span>';['O','G'].forEach(function(v){var b=document.createElement('button');b.type='button';b.className='sb';b.textContent=v==='O'?'O 관찰(센서)':'G 생성(기록)';b.onclick=function(){pk[i]=v;d.querySelectorAll('button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');ck()};d.appendChild(b)});box.appendChild(d)});
function ck(){var n=Object.keys(pk).length;if(n<Q.length){out.textContent=n+' / 12 분류함';return}var w=Q.map(function(q,i){return pk[i]===q[1]?'':q[0]}).filter(Boolean);
out.innerHTML=w.length?'<span class="bad">'+(12-w.length)+' / 12</span> — 다시 볼 카드: '+w.join(', ')+'. 기준: 계측기가 잰 값이면 O, 사람이나 시스템이 적은 기록이면 G.':'<span class="ok">12 / 12</span> — 측정값은 모두 O, 보고·집계·지시·로그는 모두 G입니다.'}''',
 lesson='데이터는 수집 → 저장 → 정제 → 분석 4단계를 탄다. 관찰 데이터는 「얼마나 자주」, 생성 데이터는 「누가 언제 적었나」가 품질을 정한다.'),
dict(origin='제조 교안 M1 · 「같은 숫자 · 다른 의미」', title='온도 200℃, 사이클타임 60초 — 업종마다 뜻이 다르다',
 html='<table><thead><tr><th>값</th><th>자동차부품</th><th>조선기자재</th><th>이차전지소재</th><th>석유화학(정유)</th></tr></thead><tbody>'
  '<tr><td>온도 200℃</td><td>용접 품질 지표</td><td>예열 공정 단계</td><td>소성 품질 지표</td><td>증류탑 운전 조건</td></tr>'
  '<tr><td>사이클타임 60s</td><td>표준 라인 속도</td><td>절단 동작 단위</td><td>열처리 유지 시간</td><td>응답 시차 단위</td></tr></tbody></table>',
 lesson='AI에게 숫자를 줄 때는 업종과 공정을 함께 준다. 같은 200℃도 맥락 없이는 해석할 수 없다.'),
]

# ───────────────────────── 12 제조 데이터 파이프라인 — 3가지 CSV 셰입
S['12'] = [
dict(origin='제조 교안 M1 · 그룹 3 「정상일 때 데이터의 얼굴」', title='정상 데이터의 세 얼굴 = 세 가지 CSV 모양',
 goal='업종·공정을 떠나 정상 데이터는 세 가지 셰입으로 압축됩니다. 비정상을 배우기 전에 정상의 모양과 기준선을 먼저 정합니다. 이 세 파일이 특화 과정 내내 쓰이는 실습 데이터입니다.',
 html='<table><thead><tr><th>셰입</th><th>파일</th><th>규모</th><th>한 행은</th><th>정상 기준선</th><th>그림</th></tr></thead><tbody>'
  '<tr><td>① 집계표</td><td>bottleneck_line_data.csv</td><td>120행 × 9열 (6업종 × 4교대 × 5공정)</td><td>업종·교대·공정 한 묶음</td><td>가동률 0.85 이상 · 사이클 = 업종 평균 ± 10% · WIP 정상 범위</td><td>막대그래프</td></tr>'
  '<tr><td>② 시계열</td><td>process_anomaly_sensor.csv</td><td>240행 × 6열 (건조오븐 1분 간격)</td><td>한 시각의 센서값</td><td>5분 평균 ± 3σ 이내 · 연속 결측 30초 이하 · 드리프트·스파이크 없음</td><td>꺾은선</td></tr>'
  '<tr><td>③ 샘플표</td><td>hbeam_defect_small.csv</td><td>500행 × 11열 (정상 490 : 하자 10)</td><td>제품 1개 + 라벨(0/1)</td><td>불량률 2% 이하 · 치수 = 규격 ± 1%</td><td>산점도 + 라벨</td></tr></tbody></table>'
  '<p class="out">이 사이트의 챕터 15(병목 진단기) · 16(불량 판정) · 18(공정이상 감시기)에서 세 파일의 교육용 축소판을 브라우저 안에서 직접 계산합니다.</p>',
 steps=['3종 CSV의 위 1행씩 읽기 → 행·열 패턴 메모 → 셰입 라벨 정하기 → 조별 1분 발표 (15분 · 조별 4~5명)'],
 prompts=[('QWEN 셰입 확인 프롬프트', '아래 CSV 3개의 첫 5행을 보고 각각 집계표 / 시계열 / 샘플표 중 어떤 모양인지 분류하고, 한 행이 무엇을 뜻하는지 한 줄로 설명해줘. 그리고 각 모양에 맞는 정상 기준선을 하나씩 제안해줘.\n[CSV 3개 첫 5행 붙여넣기]')],
 lesson='파이프라인 설계는 「데이터가 어떤 모양으로 쌓이나」를 먼저 정하는 일이다. 모양이 정해지면 정상 기준선과 그림 종류가 따라 정해진다.'),
]

# ───────────────────────── 13 제조 핵심지표 — 병목 5대 신호
S['13'] = [
dict(origin='제조 교안 11챕터 · 「울산 제조업 병목 진단 실습 강의안」 Quick Win', title='그림 한 장으로 병목 바로 찾기 — 10초 안에',
 goal='가장 좁은 파이프가 전체 물살을 결정합니다. 전체 라인의 속도 = 가장 느린 공정의 속도. 아래 다섯 공정 중 어디가 막혔는지 눌러 보세요.',
 html='<div id="qwbox"></div><p class="out" id="qwout"></p>',
 js=r'''var P=[['① 원료투입',30],['② 가공',35],['③ 조립',110],['④ 검사',40],['⑤ 포장',28]],box=document.getElementById('qwbox');
P.forEach(function(p,i){var d=document.createElement('div');d.className='row';d.innerHTML='<button type="button" class="sb" style="min-width:7.5em">'+p[0]+'</button><span class="bar" style="width:'+(p[1]*2.4)+'px"></span> '+p[1]+'초/개';
d.querySelector('button').onclick=function(){var o=document.getElementById('qwout');var mx=Math.max.apply(null,P.map(function(q){return q[1]})),th=P[i][1]/mx;
var per=Math.round(3600/mx);o.innerHTML=(p[1]===mx?'<span class="ok">정답</span> — ③ 조립이 다른 공정의 약 3배 느려 라인 속도를 정합니다. 라인 전체는 시간당 '+per+'개(3600 ÷ '+mx+')를 넘을 수 없습니다. 앞(투입·가공)엔 재공재고가 쌓이고, 뒤(검사·포장)는 기다립니다.':'<span class="bad">아니에요</span> — '+p[0]+'은 '+p[1]+'초. 가장 긴 막대를 찾으세요.')};box.appendChild(d)});''',
 lesson='「여기가 제일 바쁘다」 ≠ 「여기가 병목이다」. 첫인상(가장 바쁜 곳)보다 수치의 논리를 따른다.'),
dict(origin='제조 교안 M2 · 5대 신호 판정 기준', title='병목을 짚는 5대 신호와 가중치',
 html='<table><thead><tr><th>신호</th><th>무엇을 보나</th><th>병목 의심 단서</th><th>가중치</th></tr></thead><tbody>'
  '<tr><td>① 사이클타임</td><td>한 개 만드는 시간(초/개)</td><td>다른 공정보다 1.3배 이상 길다</td><td>★★★</td></tr>'
  '<tr><td>② 가동률</td><td>설비가 실제 도는 시간 비율(%)</td><td>다른 공정보다 10%p 이상 낮다</td><td>★★★</td></tr>'
  '<tr><td>③ 재공재고(WIP)</td><td>아직 다 안 만든 중간 물건</td><td>병목 <b>직전</b> 공정에 쌓인다</td><td>★★★</td></tr>'
  '<tr><td>④ 불량률</td><td>버려진 비율(%)</td><td>직접 단서 아님 · 개선 때 함께 검토</td><td>★☆☆</td></tr>'
  '<tr><td>⑤ 교체시간</td><td>제품 바꿀 때 멈추는 시간</td><td>로트 전환 잦으면 누적 영향</td><td>★★☆</td></tr></tbody></table>'
  '<p class="out"><b>실질 시간 = 사이클타임 ÷ 가동률.</b> 아래에 값을 넣어 보세요. <label>사이클 <input id="et1" type="number" value="115" style="width:5em">초</label> <label>가동률 <input id="et2" type="number" value="75" style="width:4em">%</label> → <b id="et3"></b></p>'
  '<p><b>참·거짓 10문항 (교안 m2_신호분류)</b></p><div id="oxbox"></div><p class="out" id="oxout"></p>',
 js=r'''function et(){var c=parseFloat(document.getElementById('et1').value)||0,u=parseFloat(document.getElementById('et2').value)||1;document.getElementById('et3').textContent='실질 '+(c/(u/100)).toFixed(1)+'초/개'}['et1','et2'].forEach(function(i){document.getElementById(i).oninput=et});et();
var Q=[['사이클타임이 다른 공정의 1.3배 이상이면 병목 의심 신호다',1],['불량률이 가장 높은 공정이 곧 병목이다',0],['WIP는 병목 「직전」 공정에 쌓이는 경향이 있다',1],['가동률이 10%p 이상 낮으면 실질 시간이 늘어난다',1],['교체시간은 병목의 직접 단서다',0],['평균만 보면 막히는 타이밍이 가려질 수 있다',1],['3대 신호가 한 공정에 겹치면 병목 후보 확정이다',1],['가장 바쁜 공정이 항상 병목이다',0],['실질 사이클타임은 사이클타임 나누기 가동률이다',1],['불량률·교체시간은 개선안 검토 시 함께 본다',1]];
var box=document.getElementById('oxbox'),pk={};Q.forEach(function(q,i){var d=document.createElement('div');d.className='row';d.innerHTML='<span style="min-width:19em">'+(i+1)+'. '+q[0]+'</span>';[[1,'O'],[0,'X']].forEach(function(v){var b=document.createElement('button');b.type='button';b.className='sb';b.textContent=v[1];b.onclick=function(){pk[i]=v[0];d.querySelectorAll('button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');ck()};d.appendChild(b)});box.appendChild(d)});
function ck(){var n=Object.keys(pk).length,o=document.getElementById('oxout');if(n<10){o.textContent=n+' / 10';return}var ok=Q.filter(function(q,i){return pk[i]===q[1]}).length;o.innerHTML=(ok===10?'<span class="ok">10 / 10</span>':'<span class="bad">'+ok+' / 10</span>')+' — 거짓은 2·5·8번: 불량률과 교체시간은 「함께 볼 변수」이고, 가장 바쁜 곳은 앞에서 막힌 일감이 몰려서일 수 있습니다.'}''',
 lesson='사이클타임↑ + 가동률↓ + 직전 WIP↑ — 이 세 신호가 한 공정에서 동시에 보이면 병목 후보 확정.'),
]

# ───────────────────────── 14 데이터 수집·정제 — 비정상 3유형
S['14'] = [
dict(origin='제조 교안 M1 · 그룹 4~5 「비정상의 3가지 얼굴」 상황 카드', title='병목 · 공정이상 · 불량 — 데이터 흔적으로 가르기',
 goal='정제는 「이상한 값을 지우는 일」이 아니라 「어떤 비정상인지 이름 붙이는 일」입니다. 병목은 흐름의 문제(집계표에 흔적), 공정이상은 원인의 문제(시계열에 흔적), 불량은 결과의 문제(샘플표 라벨에 흔적)입니다.',
 html='<div id="cdbox"></div><p class="out" id="cdout"></p>',
 js=r'''var T=['병목','공정이상','불량'],Q=[['A 조립 공정 앞에만 반제품이 산더미처럼 쌓여 있다',0],['B 최종 검사에서 폭 규격을 벗어난 제품이 발견됐다',2],['C 오후부터 오븐 온도가 조금씩 계속 내려간다',1],['D 뒤 공정 작업대가 일감이 없어 자주 멈춘다',0],['E 진동값이 한 시점에만 평소의 4배로 튀었다',1],['F 같은 로트에서 표면 흠집 제품이 3개 나왔다',2],['G 특정 공정만 사이클타임이 다른 곳의 2배다',0],['H 코팅 두께가 기준선을 서서히 벗어나는 중이다',1],['I 초음파 검사에서 내부 결함 판정 1건이 나왔다',2]];
var box=document.getElementById('cdbox'),pk={};Q.forEach(function(q,i){var d=document.createElement('div');d.className='row';d.innerHTML='<span style="min-width:20em">'+q[0]+'</span>';T.forEach(function(t,j){var b=document.createElement('button');b.type='button';b.className='sb';b.textContent=t;b.onclick=function(){pk[i]=j;d.querySelectorAll('button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');ck()};d.appendChild(b)});box.appendChild(d)});
function ck(){var n=Object.keys(pk).length,o=document.getElementById('cdout');if(n<Q.length){o.textContent=n+' / 9';return}var w=Q.filter(function(q,i){return pk[i]!==q[1]}).map(function(q){return q[0][0]});
o.innerHTML=w.length?'<span class="bad">'+(9-w.length)+' / 9</span> — 다시 볼 카드: '+w.join(', ')+'. 흐름(쌓임·기다림·느림)=병목, 센서의 튐·흐름=공정이상, 제품 판정=불량.':'<span class="ok">9 / 9</span> — C·H는 드리프트, E는 스파이크(공정이상), A·D·G는 흐름(병목), B·F·I는 제품 판정(불량)입니다.'}''',
 lesson='세 얼굴은 연결돼 있다 — 공정이상(T+0, 센서 드리프트) → 불량 라벨 증가(T+10, 5% → 12%) → 재작업(T+15) → 검사·포장 WIP 증가로 병목(T+30). 시점 차이를 알면 원인부터 막을 수 있다.'),
]

# ───────────────────────── 15 제조 데이터 분석 ① — M3 병목 진단기 (실제 CSV)
_M3 = [[r['업종'], int(r['공정순서']), r['공정명'], float(r['사이클타임_초']), float(r['가동률_pct']), float(r['WIP_개']), float(r['불량률_pct']), float(r['교체시간_분'])] for r in _rows('m3_6업종_공정평균')]
S['15'] = [
dict(origin='제조 교안 M3 · 「QWEN 분석에서 구글 AI 스튜디오 앱까지」 + 실습 CSV m3_6업종_공정평균', title='병목 진단기 — 판독 3단계를 프롬프트 A~E로',
 goal='코드 한 줄 없이 CSV 한 장으로 6개 업종의 병목을 찾습니다. 판독 순서는 고정입니다: <b>1) 사이클타임 비교 → 2) 가동률 반영(실질 시간) → 3) WIP 위치</b>. 아래 계산기는 교안 실습 CSV(6업종 × 5공정 평균, 30행)를 그대로 넣어 브라우저에서 계산합니다. 업종을 고르고, 내 답을 먼저 찍은 뒤 A → E를 차례로 눌러 보세요.',
 html='<div class="row" id="m3ind"></div><div class="row" id="m3me"><b>내 답(먼저 찍기):</b></div>'
  '<div class="row"><button class="sb" type="button" data-s="A">A 사이클 순위</button><button class="sb" type="button" data-s="B">B 실질 시간</button><button class="sb" type="button" data-s="C">C WIP 위치</button><button class="sb" type="button" data-s="D">D 글자 막대</button><button class="sb" type="button" data-s="E">E 종합 판정</button><button class="sb" type="button" data-s="ALL">6업종 한 줄 결론</button></div>'
  '<div id="m3out" class="out"></div>',
 js=('var R=%s;' % J(_M3)) + r'''var ind='자동차부품',me=null,box=document.getElementById('m3ind'),meb=document.getElementById('m3me'),out=document.getElementById('m3out');
var INDS=[];R.forEach(function(r){if(INDS.indexOf(r[0])<0)INDS.push(r[0])});
function rows(i){return R.filter(function(r){return r[0]===i}).sort(function(a,b){return a[1]-b[1]})}
function eff(r){return r[3]/(r[4]/100)}
function top(rs,f){return rs.slice().sort(function(a,b){return f(b)-f(a)})[0]}
INDS.forEach(function(i){var b=document.createElement('button');b.type='button';b.className='sb'+(i===ind?' on':'');b.textContent=i;b.onclick=function(){ind=i;me=null;box.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});drawMe();out.innerHTML=''};box.appendChild(b)});
function drawMe(){meb.innerHTML='<b>내 답(먼저 찍기):</b>';rows(ind).forEach(function(r){var b=document.createElement('button');b.type='button';b.className='sb'+(me===r[2]?' on':'');b.textContent=r[2];b.onclick=function(){me=r[2];drawMe()};meb.appendChild(b)})}drawMe();
function tbl(h,rs,hl){return '<table><thead><tr>'+h.map(function(x){return '<th>'+x+'</th>'}).join('')+'</tr></thead><tbody>'+rs.map(function(r){return '<tr'+(r.hl?' class="hl"':'')+'>'+r.c.map(function(x){return '<td>'+x+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table>'}
function run(s){var rs=rows(ind),o='';
if(s==='A'){var so=rs.slice().sort(function(a,b){return b[3]-a[3]});o=tbl(['순위','공정','사이클타임(초)'],so.map(function(r,k){return {c:[k+1,r[2],r[3].toFixed(1)],hl:k===0}}))+'<p>1위와 2위의 격차 = '+(so[0][3]/so[1][3]).toFixed(2)+'배 — 1.3배 이상이면 병목 의심. 「1위만 보지 마라, 2~3위와의 격차가 곧 병목 강도」</p>'}
if(s==='B'){var a=rs.slice().sort(function(x,y){return y[3]-x[3]}),b=rs.slice().sort(function(x,y){return eff(y)-eff(x)});o=tbl(['공정','사이클(초)','가동률(%)','실질 = 사이클 ÷ (가동률÷100)','사이클 순위','실질 순위'],rs.map(function(r){var ra=a.indexOf(r)+1,rb=b.indexOf(r)+1;return {c:[r[2],r[3].toFixed(1),r[4].toFixed(1),eff(r).toFixed(1),ra,rb+(ra!==rb?' ⇄':'')],hl:rb===1}}))+'<p>'+(a[0]===b[0]?'사이클 1위가 실질에서도 1위 — 「가짜 1위」가 아닙니다.':'순위가 바뀌었습니다 — 실질 1위 '+b[0][2]+'를 다시 봅니다.')+'</p>'}
if(s==='C'){var w=top(rs,function(r){return r[5]});o=tbl(['공정','WIP_개 (공정 앞 대기재고)'],rs.map(function(r){return {c:[r[2],r[5].toFixed(1)],hl:r===w}}))+'<p>재고가 모이는 곳 = 흐름이 막힌 곳. 이 CSV의 WIP_개는 「그 공정 앞에 줄 선 대기재고」입니다. 최다: <b>'+w[2]+'</b> ('+w[5].toFixed(1)+'개)</p>'}
if(s==='D'){o='<pre class="ascii">'+rs.slice().sort(function(a,b){return b[3]-a[3]}).map(function(r){var n=Math.floor(r[3]/10),nm=r[2];while(nm.length<7)nm+='　';return nm+' '+Array(n+1).join('■')+' '+r[3].toFixed(1)}).join('\n')+'</pre><p>10초당 ■ 1개, 소수 버림 — 프롬프트 D가 요청하는 「글자 차트」입니다. 길이가 사이클에 비례하면 OK.</p>'}
if(s==='E'){var c1=top(rs,function(r){return r[3]}),c2=top(rs,eff),c3=top(rs,function(r){return r[5]}),u=rs.slice().sort(function(a,b){return a[4]-b[4]})[0];var same=c1===c2&&c2===c3;
o='<p>1) 사이클 1위 <b>'+c1[2]+'</b> · 2) 실질 1위 <b>'+c2[2]+'</b> (가동률 최저 '+u[2]+' '+u[4].toFixed(1)+'%) · 3) WIP 최다 <b>'+c3[2]+'</b></p><p>'+(same?'<span class="ok">세 신호가 한 공정에서 겹칩니다 → 병목 확정: '+ind+' · '+c1[2]+'</span>':'<span class="bad">신호가 갈립니다 — 후보를 좁혀 추가 확인이 필요합니다.</span>')+'</p>'+(me?'<p>내 답: <b>'+me+'</b> — '+(me===c1[2]&&same?'<span class="ok">일치</span>':'<span class="bad">다름</span> · 불량률 '+rows(ind).filter(function(r){return r[2]===me})[0][6]+'%처럼 「직접 단서가 아닌 신호」를 보고 고르지 않았는지 확인해 보세요.')+'</p>':'<p>내 답을 먼저 찍으면 비교해 줍니다.</p>')}
if(s==='ALL'){o=tbl(['업종','사이클 1위','실질 1위','WIP 최다','한 줄 결론'],INDS.map(function(i){var q=rows(i),c1=top(q,function(r){return r[3]}),c2=top(q,eff),c3=top(q,function(r){return r[5]});return {c:[i,c1[2],c2[2],c3[2],(c1===c2&&c2===c3?i+' · '+c1[2]:'후보 갈림')]}}))}
out.innerHTML=o}
document.querySelectorAll('#src1 [data-s]').forEach(function(b){b.onclick=function(){run(b.dataset.s)}});''',
 prompts=[('복붙 프롬프트 A · 사이클 순위', '아래 CSV에서 [업종명]의 공정별 사이클타임_초 평균을 구해 내림차순 순위표로 보여줘. [CSV 붙여넣기]'),
  ('복붙 프롬프트 B · 실질 시간', '같은 데이터에서 실질 사이클타임 = 사이클타임_초 ÷ (가동률_pct÷100)을 공정별로 계산해 순위가 바뀌는지 알려줘. [CSV 붙여넣기]'),
  ('복붙 프롬프트 C · WIP 위치', '[업종명]에서 WIP_개가 가장 큰 WIP 최다 지점 1개 공정명을 알려주고, 병목이 어디인지 WIP 위치로 추론해줘. [CSV]'),
  ('복붙 프롬프트 D · 글자 막대', '공정별 평균 사이클타임을 ■ 문자를 이용한 가로 막대그래프로 그려줘. 10초당 ■ 1개. [CSV]'),
  ('복붙 프롬프트 E · 종합 판정', '1) 사이클타임 비교 → 2) 가동률 반영 → 3) WIP 위치 순서로 판단해서 업종별 병목 공정을 한 줄씩 결론 내줘. [CSV]'),
  ('앱 ① 시스템 지시문 템플릿 (구글 AI 스튜디오)', '[정체성] 너는 120행 제조 데이터 CSV를 읽고 업종별 병목 공정을 판정하는 「병목 진단기」다.\n[그라운딩] 반드시 1) 사이클 비교 → 2) 가동률 반영 → 3) 직전 WIP 최다 순으로 판단한다. 불량률·교체시간은 의사결정에 사용하지 않는다. 데이터에 없는 수치는 지어내지 않고 「데이터에 없음」이라고 답한다.\n[기능1] 업종별 병목 공정 1개를 "업종명 · 병목공정" 형식으로 한 줄씩 결론을 낸다.\n[기능2] 결론마다 3단계 근거 수치를 표(5열 이내)로 댄다.\n[기능3] 설비 추가 없이 해 볼 수 있는 활용(Exploit) 아이디어 1개를 덧붙인다.\n[출력 스타일] 표는 5열 이내, 초보자 용어는 괄호로 풀이.',
   '구글 AI 스튜디오 5단계 — 새 프롬프트 → 시스템 지시문에 하네스 붙이기 → CSV 텍스트 장착 → 테스트 질문(「이차전지 라인 병목은? 근거 3단계로」) → 저장·공유 URL.')],
 watch=['출력이 표가 아니라 본문 서술로 나오면 → 「표를 다시 출력해줘」 한 줄 추가.', '교대 평균이 빠지면 → 「4교대 평균 후」 한 줄 추가.', '숫자가 반올림돼 비교가 어려우면 → 소수 1자리 명시.', '■ 개수가 안 맞으면 → 「소수 버림」 명시, 글자가 깨지면 「모노스페이스 출력」 요청.'],
 lesson='AI 결론이 맞다·틀리다보다 그 이유를 본다. 오답 포인트 — 조선에서 불량률 최고인 용접을, 석유화학에서 사이클 2위인 반응을 고르는 경우는 가동률·WIP로 반박한다.'),
]

# ───────────────────────── 16 불량 원인 분석 — M5 H빔 (실제 CSV)
_HB = [[float(r[k]) for k in ('Width', 'Height', 'Web_Thickness', 'Flange_Thickness', 'Weight', 'Surface_Roughness', 'UT_Value', 'Carbon_Content', 'Silicon_Content', 'Manganese_Content')] + [int(r['Target'])] for r in _rows('m5_hbeam_mini_120')]
_CM = [[r['모델'], int(r['TN']), int(r['FP']), int(r['FN']), int(r['TP'])] for r in _rows('m5_혼동행렬_4모델')]
_AT = [[r['케이스'], float(r['Surface_Roughness']), float(r['UT_Value']), float(r['Width'])] for r in _rows('m5_앱테스트_3건')]
S['16'] = [
dict(origin='제조 교안 M5 · 「H빔 미니 데이터 · ML 개념 → 판정 앱」 + 실습 CSV m5_hbeam_mini_120', title='H빔 120개 중 하자 6개 — 눈 대신 데이터로 찾기',
 goal='원본 500행을 120행(정상 114 : 하자 6 = 95 : 5)으로 줄인 교안 실습 데이터입니다. 실습 1은 일부러 실패하는 실습 — 표를 1분 동안 눈으로 훑어 하자 6개를 찾아보면 대부분 못 찾습니다. 그래서 분석이 필요합니다.',
 html='<div class="row"><button class="sb" type="button" id="hbA">실습 2 · 정상 vs 하자 평균 비교</button><button class="sb" type="button" id="hbB">실습 4 · 「전부 정상」 판정의 Accuracy</button><button class="sb" type="button" id="hbC">실습 4 · 4개 모델 비교</button></div><div id="hbo1" class="out"></div>'
  '<p style="margin-top:12px"><b>실습 5 · 내 판정 규칙 만들기</b> — 「Surface_Roughness가 [빈자리] 이상이거나 UT_Value가 [빈자리] 이상이면 하자」</p>'
  '<div class="row"><label>표면 조도 ≥ <b id="hbr1"></b><br><input type="range" id="hbr" min="3" max="7.5" step="0.1" value="6.0"></label><label>UT 값 ≥ <b id="hbu1"></b><br><input type="range" id="hbu" min="20" max="40" step="0.5" value="36"></label></div><div id="hbo2" class="out"></div><div id="hbo3" class="out"></div>',
 js=('var D=%s,CM=%s,AT=%s;' % (J(_HB), J(_CM), J(_AT))) + r'''var NM=['Width(폭)','Height(높이)','Web_Thickness(웹 두께)','Flange_Thickness(플랜지 두께)','Weight(무게)','Surface_Roughness(표면 조도)','UT_Value(초음파)','Carbon(탄소)','Silicon(규소)','Manganese(망간)'];
function mean(a){return a.reduce(function(s,x){return s+x},0)/a.length}function sd(a){var m=mean(a);return Math.sqrt(mean(a.map(function(x){return (x-m)*(x-m)})))}
var o1=document.getElementById('hbo1');
document.getElementById('hbA').onclick=function(){var n=D.filter(function(r){return r[10]===0}),d=D.filter(function(r){return r[10]===1});var rs=NM.map(function(nm,k){var a=n.map(function(r){return r[k]}),b=d.map(function(r){return r[k]}),z=(mean(b)-mean(a))/sd(a);return [nm,mean(a),mean(b),z]});
var ord=rs.slice().sort(function(x,y){return Math.abs(y[3])-Math.abs(x[3])}).slice(0,3).map(function(r){return r[0]});
o1.innerHTML='<table><thead><tr><th>변수</th><th>정상 평균 (114개)</th><th>하자 평균 (6개)</th><th>차이 ÷ 정상 표준편차</th></tr></thead><tbody>'+rs.map(function(r){return '<tr'+(ord.indexOf(r[0])>=0?' class="hl"':'')+'><td>'+r[0]+'</td><td>'+r[1].toFixed(3)+'</td><td>'+r[2].toFixed(3)+'</td><td>'+(r[3]>0?'+':'')+r[3].toFixed(2)+'</td></tr>'}).join('')+'</tbody></table><p>차이가 가장 큰 3개: <b>'+ord.join(' · ')+'</b>. 다만 하자는 6개뿐이라 작은 차이를 과대해석하지 않습니다.</p>'};
document.getElementById('hbB').onclick=function(){var n=D.filter(function(r){return r[10]===0}).length;o1.innerHTML='<p>120개를 전부 「정상」이라고 판정하면 Accuracy = '+n+' / 120 = <b>'+(n/120*100).toFixed(1)+'%</b>. 그런데 하자 6개 중 잡은 것은 0개 — <b>Recall 0%</b>. 정확도 95%짜리 「아무것도 안 하는 모델」입니다.</p>'};
document.getElementById('hbC').onclick=function(){o1.innerHTML='<table><thead><tr><th>모델</th><th>TN</th><th>FP</th><th>FN (놓친 하자)</th><th>TP</th><th>Accuracy</th><th>Recall</th></tr></thead><tbody>'+CM.map(function(m){var t=m[1]+m[2]+m[3]+m[4];return '<tr><td>'+m[0]+'</td><td>'+m[1]+'</td><td>'+m[2]+'</td><td>'+m[3]+'</td><td>'+m[4]+'</td><td>'+((m[1]+m[4])/t*100).toFixed(1)+'%</td><td><b>'+(m[4]/(m[4]+m[3])*100).toFixed(1)+'%</b></td></tr>'}).join('')+'</tbody></table><p>Accuracy는 넷 다 엇비슷하지만 Recall(하자를 잡은 비율)은 크게 갈립니다. KNN·SVM이 낮은 이유 — 정상이 압도적으로 많아 경계가 정상 쪽 밀도에 끌려갑니다.</p>'};
var r=document.getElementById('hbr'),u=document.getElementById('hbu');
function rule(){var a=+r.value,b=+u.value;document.getElementById('hbr1').textContent=a.toFixed(1);document.getElementById('hbu1').textContent=b.toFixed(1);var tn=0,fp=0,fn=0,tp=0;
D.forEach(function(x){var p=x[5]>=a||x[6]>=b,t=x[10]===1;if(p&&t)tp++;else if(p)fp++;else if(t)fn++;else tn++});
document.getElementById('hbo2').innerHTML='<table><thead><tr><th></th><th>예측 정상</th><th>예측 하자</th></tr></thead><tbody><tr><th>실제 정상</th><td>TN '+tn+'</td><td>FP '+fp+'</td></tr><tr><th>실제 하자</th><td class="'+(fn?'bad':'')+'">FN '+fn+'</td><td>TP '+tp+'</td></tr></tbody></table><p>Recall '+(tp/6*100).toFixed(1)+'% · 과검출(FP) '+fp+'건 · Accuracy '+((tn+tp)/120*100).toFixed(1)+'%. 문턱을 낮추면 Recall은 오르지만 FP도 함께 오릅니다 — 이 맞바꿈(Trade-off)을 몸으로 느끼는 것이 실습 5의 목표입니다.</p>';
document.getElementById('hbo3').innerHTML='<p><b>실습 6 · 판정 앱 테스트 3건</b> (설명용 규칙: 둘 중 하나라도 문턱 이상이면 하자, 문턱의 90% 이상이면 경계)</p><table><thead><tr><th>케이스</th><th>조도</th><th>UT</th><th>판정</th></tr></thead><tbody>'+AT.map(function(c){var v=(c[1]>=a||c[2]>=b)?'<span class="bad">하자</span>':(c[1]>=a*0.9||c[2]>=b*0.9)?'경계 (추가 검사 권고)':'<span class="ok">정상</span>';return '<tr><td>'+c[0]+'</td><td>'+c[1]+'</td><td>'+c[2]+'</td><td>'+v+'</td></tr>'}).join('')+'</tbody></table>'}
r.oninput=rule;u.oninput=rule;rule();''',
 prompts=[('실습 2 · 정상 vs 하자 비교', '아래 CSV에서 Target=0과 Target=1 그룹의 10개 변수 평균을 나란히 표로 비교하고, 차이가 가장 큰 변수 3개를 알려줘. [m5_hbeam_mini_120.csv 붙여넣기]'),
  ('실습 3 · 문자 히스토그램', 'Surface_Roughness를 0.5 단위 구간으로 나눠 Target=0과 Target=1의 분포를 ■ 문자 히스토그램 2개로 나란히 그려줘. [CSV 붙여넣기]'),
  ('실습 4 · Accuracy 함정과 혼동행렬', '① 120개 전부를 정상으로 판정하면 Accuracy가 몇 %인지 계산해줘. ② 아래 4개 모델의 Accuracy·Recall을 각각 계산해 표로 비교하고, 하자를 가장 잘 잡는 모델을 골라줘. [m5_혼동행렬_4모델.csv 붙여넣기]'),
  ('실습 5 · 내 판정 규칙 채점', '\'Surface_Roughness가 [빈자리] 이상이거나 UT_Value가 [빈자리] 이상이면 하자\'라는 규칙으로 120행 전체를 판정하고, TN/FP/FN/TP 혼동행렬과 Recall을 계산해줘. [m5_hbeam_mini_120.csv 붙여넣기]'),
  ('실습 6 · 판정 앱 테스트', '다음 3건의 하자 여부를 판정하고 근거 변수를 대줘. [m5_앱테스트_3건.csv 붙여넣기]', '앱 합격 기준 — 임계값 수치를 인용하고, 「Recall에는 한계가 있다(놓칠 수 있다)」는 고지 문구를 함께 출력할 것.')],
 lesson='불량 탐지에서 Accuracy 95%는 아무 뜻이 없을 수 있다. 하자를 몇 개 놓쳤나(FN)와 Recall을 먼저 본다.'),
]

# ───────────────────────── 17 데이터 시각화 ① — 불량 모니터링 대시보드
S['17'] = [
dict(origin='제조 교안 01차시 하위 · 「스마트 팩토리 제조업 예시(프롬프트)」 불량품 모니터링 대시보드', title='자연어로 주문한 불량 모니터링 대시보드 — 3일 이동평균 예측과 2% 경보',
 goal='교안의 첫 프로젝트 예시입니다. 공정 단계(조립 · 도색 · 포장)별 일별 생산량과 불량을 보여 주고, <b>최근 3일 이동평균으로 다음 날 불량률을 예측</b>해 임계값(기본 2%)을 넘으면 경보를 띄웁니다. 아래는 교안의 7일 예시 데이터로 그대로 만든 대시보드입니다.',
 html='<div class="row"><label>경보 임계값 <b id="dbt1"></b>% <input type="range" id="dbt" min="1.0" max="3.0" step="0.1" value="2.0"></label></div><div id="dbo"></div>',
 js=r'''var W=[['02-01',1200,24],['02-02',1150,20],['02-03',1300,18],['02-04',1250,32],['02-05',1180,21],['02-06',1220,24],['02-07',1260,28]],PS=[['조립',45,'정렬 불량, 부품 누락'],['도색',30,'색상 불일치, 도색 불균일'],['포장',25,'제품 손상, 라벨링 오류']];
var t=document.getElementById('dbt');function draw(){var th=+t.value;document.getElementById('dbt1').textContent=th.toFixed(1);
var P=W.reduce(function(s,r){return s+r[1]},0),B=W.reduce(function(s,r){return s+r[2]},0),rt=W.map(function(r){return r[2]/r[1]*100}),f=(rt[4]+rt[5]+rt[6])/3;
var h='<div class="row"><div class="sl-sit" style="margin:0"><b>총 생산량(7일)</b>'+P.toLocaleString()+'개</div><div class="sl-sit" style="margin:0"><b>총 불량품</b>'+B+'개</div><div class="sl-sit" style="margin:0"><b>평균 불량률</b>'+(B/P*100).toFixed(2)+'%</div><div class="sl-sit" style="margin:0;'+(f>=th?'border-color:#b3261e':'')+'"><b>예상 불량률(다음 날)</b>'+f.toFixed(2)+'% '+(f>=th?'<span class="bad">⚠ 경보</span>':'<span class="ok">정상</span>')+'</div></div>';
h+='<table><thead><tr><th>날짜</th><th>생산</th><th>불량</th><th>불량률</th><th>추이</th></tr></thead><tbody>'+W.map(function(r,i){return '<tr'+(rt[i]>=th?' class="hl"':'')+'><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+r[2]+'</td><td>'+rt[i].toFixed(2)+'%</td><td style="text-align:left"><span class="bar" style="width:'+(rt[i]*40)+'px;background:'+(rt[i]>=th?'#b3261e':'#0b7a86')+'"></span></td></tr>'}).join('')+'<tr><td>예측 02-08</td><td colspan="2">최근 3일 이동평균</td><td><b>'+f.toFixed(2)+'%</b></td><td style="text-align:left"><span class="bar" style="width:'+(f*40)+'px;background:#e2a23b"></span></td></tr></tbody></table>';
h+='<p><b>불량 발생 위치</b> '+PS.map(function(p){return p[0]+' '+p[1]+'% ('+p[2]+')'}).join(' · ')+'</p>';
h+='<p>'+(f>=th?'권장 조치 — 라인 점검 · 품질 관리팀 알림 · 최근 변경된 공정 파라미터 검토. 조립에 집중되면 상세 점검 · 작업자 재교육 · 설비 보전 일정 앞당김.':'예측값이 임계값 아래입니다. 다만 특정 공정 불량이 3일 연속 늘면 따로 경보를 띄웁니다(교안의 알림 조건 2).')+'</p>';document.getElementById('dbo').innerHTML=h}t.oninput=draw;draw();''',
 prompts=[('대시보드 주문 프롬프트 (교안 구성 그대로 요약)', '스마트팩토리 불량품 모니터링 대시보드를 만들어줘.\n- 데이터: 공정 단계(조립, 포장, 도색)별 일별 생산량 · 불량 수 · 불량률, 불량 유형(긁힘, 정렬 불량, 색상 불일치, 크기 문제)\n- KPI 카드: 총 생산량(7일), 총 불량품, 평균 불량률, 예상 불량률(다음 날)\n- 시각화: 불량률 추이 라인, 불량 발생 위치 파이, 상세 테이블\n- 예측: 최근 3일 이동평균으로 다음 날 불량률을 예측하고, 임계값(기본 2%)을 넘으면 알림을 띄우고 높은 날은 색으로 강조\n- 알림 조건: ① 불량률 2% 이상 예측 ② 특정 공정 불량 연속 3일 증가 ③ 새로운 불량 유형 발견\n- 권장 조치: 상승 시 라인 점검·QC 알림·최근 변경 파라미터 검토 / 특정 공정 집중 시 상세 점검·작업자 재교육·설비 보전 앞당김 / 새 유형 시 원인 분석 팀 소집·샘플 보관·예방 대책\n- 확장 계획: 3개월 실시간 연동·모바일 알림 / 6개월 ML 예측·이미지 연동 / 12개월 AI 이미지 불량 감지·디지털 트윈',
   '교안 원문은 담당자 이름까지 넣었지만, 현장 배포용에서는 사람 이름 대신 역할(품질 관리팀)을 씁니다.')],
 lesson='대시보드 주문서는 「데이터 · KPI · 그림 · 예측 규칙 · 경보 조건 · 권장 조치」 여섯 줄이면 된다. 예측 규칙(3일 이동평균)과 경보 문턱(2%)을 숫자로 박아야 매번 같은 화면이 나온다.'),
dict(origin='제조 교안 M3·M4 · 「QWEN 시각화: 글자 차트」', title='엑셀 없이 채팅창에서 그리는 글자 차트',
 goal='QWEN 채팅창은 그림 파일을 못 만들어도 글자로 차트를 그릴 수 있습니다. 교안은 이것을 「PPT·한글 어디든 그대로 복붙」되는 장점으로 씁니다.',
 prompts=[('M3 프롬프트 D · 가로 막대', '공정별 평균 사이클타임을 ■ 문자를 이용한 가로 막대그래프로 그려줘. 10초당 ■ 1개. [CSV]'),
  ('M4 프롬프트 D · 글자 꺾은선', '오븐온도_C를 20분 간격으로 샘플링해서 * 문자 꺾은선 그래프로 그려줘. 세로축은 온도. [CSV 붙여넣기]', '240분 ÷ 20분 = 약 12개 샘플. 같은 패턴으로 코팅 두께도 그려 두 장을 나란히 놓으면, 온도가 내려간 뒤 두께가 따라 움직이는 것이 보입니다(챕터 18).')],
 watch=['■ 개수가 안 맞으면 「소수 버림」 명시', '글자가 어긋나면 「모노스페이스로 출력」 요청', '별표 위치가 실제 시점과 ±5분 차이면 정상'],
 lesson='자연어 시각화의 핵심은 「변환 규칙」을 숫자로 주는 것 — 10초당 ■ 1개, 20분 간격, 세로축은 온도.'),
]

# ───────────────────────── 18 데이터 시각화 ② — M4 공정이상 감시기 (실제 CSV)
_M4 = [[int(r['시각_분']), float(r['오븐온도_C']), float(r['내부습도_pct']), float(r['라인속도_mpm']), float(r['진동_mms']), float(r['코팅두께_um'])] for r in _rows('m4_전체_다운샘플')]
S['18'] = [
dict(origin='제조 교안 M4 · 「센서 시계열을 QWEN 프롬프트로 읽다」 + 실습 CSV m4_전체_다운샘플', title='공정이상 감시기 — 건조오븐 240분에서 스파이크와 드리프트 찾기',
 goal='건조오븐은 1분마다 다섯 센서값을 남깁니다(정상 운전 사양: 온도 180℃ · 습도 8% · 속도 12 m/min · 진동 0.8 mm/s · 코팅 두께 95 µm). 아래 감시기는 교안 실습 CSV의 축소판(4분 간격 61행)을 그대로 넣어 계산합니다. 교안 전체 240행으로 계산한 값과는 소수점 아래가 조금 다릅니다.',
 html='<div class="row"><button class="sb" type="button" data-m="A">A 기초통계·3σ 한계선</button><button class="sb" type="button" data-m="B">B 진동 스파이크</button><button class="sb" type="button" data-m="C">C 온도 4구간 평균</button><button class="sb" type="button" data-m="E">E 선행-후행 시간차</button></div><div id="m4c"></div><div id="m4o" class="out"></div>',
 js=('var R=%s;' % J(_M4)) + r'''var NM=['오븐온도_C','내부습도_pct','라인속도_mpm','진동_mms','코팅두께_um'];function mean(a){return a.reduce(function(s,x){return s+x},0)/a.length}function sd(a){var m=mean(a);return Math.sqrt(mean(a.map(function(x){return (x-m)*(x-m)})))}
var base=R.filter(function(r){return r[0]<120});function lim(k){var v=base.map(function(r){return r[k]}),m=mean(v),s=sd(v);var v2=v.filter(function(x){return Math.abs(x-m)<3*s});m=mean(v2);s=sd(v2);return [m,s,m-3*s,m+3*s]}
function chart(k,L,mk){var W=640,H=190,p=34,x=function(t){return p+(W-2*p)*t/240},vs=R.map(function(r){return r[k]}),lo=Math.min.apply(null,vs.concat(L?[L[2]]:[])),hi=Math.max.apply(null,vs.concat(L?[L[3]]:[])),y=function(v){return H-p-(H-2*p)*(v-lo)/(hi-lo||1)};
var s='<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;max-width:640px" role="img" aria-label="'+NM[k-1]+' 시계열">';if(L){s+='<rect x="'+p+'" y="'+y(L[3])+'" width="'+(W-2*p)+'" height="'+(y(L[2])-y(L[3]))+'" fill="#e3f3f1"/>'}
s+='<polyline fill="none" stroke="#0b7a86" stroke-width="2" points="'+R.map(function(r){return x(r[0])+','+y(r[k])}).join(' ')+'"/>';(mk||[]).forEach(function(t){var r=R.filter(function(q){return q[0]===t})[0];if(r)s+='<circle cx="'+x(t)+'" cy="'+y(r[k])+'" r="6" fill="#e2a23b"/>'});
[0,60,120,180,240].forEach(function(t){s+='<text x="'+x(t)+'" y="'+(H-10)+'" font-size="11" text-anchor="middle">'+t+'분</text>'});s+='<text x="4" y="14" font-size="11">'+NM[k-1]+'</text></svg>';return s}
function run(m){var c=document.getElementById('m4c'),o=document.getElementById('m4o');
if(m==='A'){var rs=NM.map(function(n,i){var L=lim(i+1);return '<tr><td>'+n+'</td><td>'+L[0].toFixed(2)+'</td><td>'+L[1].toFixed(3)+'</td><td>'+L[2].toFixed(2)+'</td><td>'+L[3].toFixed(2)+'</td></tr>'});c.innerHTML=chart(1,lim(1));o.innerHTML='<table><thead><tr><th>컬럼</th><th>평균</th><th>σ</th><th>하한(−3σ)</th><th>상한(+3σ)</th></tr></thead><tbody>'+rs.join('')+'</tbody></table><p>정상 구간(0~119분)으로 「괜찮음 영역」을 정했습니다. 진동은 한 점이 튀어 σ를 부풀리므로, 그 점을 빼고 다시 계산한 값입니다.</p>'}
if(m==='B'){var L=lim(4),sp=R.filter(function(r){return r[4]>L[3]||r[4]<L[2]});c.innerHTML=chart(4,L,sp.map(function(r){return r[0]}));o.innerHTML='<p>진동 한계선('+L[2].toFixed(2)+' ~ '+L[3].toFixed(2)+') 밖: '+sp.map(function(r){return '<b>'+r[0]+'분 '+r[4].toFixed(2)+'</b> (상한 초과 +'+(r[4]-L[3]).toFixed(2)+')'}).join(' · ')+'. 앞뒤는 정상인데 한두 점만 크게 튐 → <b>스파이크</b>(설비 충격 · 이물질 · 급정지 가설).</p>'}
if(m==='C'){var q=[[0,60],[60,120],[120,180],[180,240]].map(function(a){return mean(R.filter(function(r){return r[0]>=a[0]&&r[0]<a[1]}).map(function(r){return r[1]}))});c.innerHTML=chart(1,lim(1));var st=-1;for(var i=1;i<4;i++){if(q[i]<q[0]-0.5){st=i;break}}
o.innerHTML='<table><thead><tr><th>구간</th><th>시각</th><th>평균 오븐온도</th></tr></thead><tbody>'+q.map(function(v,i){return '<tr'+(i===st?' class="hl"':'')+'><td>'+(i+1)+'구간</td><td>'+(i*60)+'~'+(i*60+59)+'분</td><td>'+v.toFixed(2)+'</td></tr>'}).join('')+'</tbody></table><p>개별 값은 사양 안에 머물러도 구간 평균은 한 방향으로 내려갑니다 → <b>드리프트</b>. 하락 시작: <b>'+(st+1)+'구간</b>. 히터 열화 · 오일 점도 증가 같은 장기 변화를 의심합니다.</p>'}
if(m==='E'){var w=5,roll=function(k){return R.map(function(r,i){var a=R.slice(Math.max(0,i-w+1),i+1).map(function(q){return q[k]});return mean(a)})},first=function(v,spec,tol){for(var i=0;i<v.length-3;i++){if(Math.abs(v[i]-spec)>tol&&Math.abs(v[i+1]-spec)>tol&&Math.abs(v[i+2]-spec)>tol)return R[i][0]}return null};
var tT=first(roll(1),180,1.0),tH=first(roll(5),95,1.0);c.innerHTML=chart(1,null,tT!==null?[tT]:[])+chart(5,null,tH!==null?[tH]:[]);o.innerHTML='<p>20분 이동평균 기준, 오븐온도가 사양 180℃에서 ±1.0℃ 이상 벗어나기 시작한 시각 <b>'+tT+'분</b> · 코팅 두께가 95 µm에서 ±1.0 µm 이상 벗어나기 시작한 시각 <b>'+tH+'분</b> → 시간차 <b>'+(tH-tT)+'분</b>. 원인(온도)이 먼저, 결과(두께)가 뒤따릅니다. 교안 전체 데이터(1분 간격)에서는 150분 → 160분, 10분 차이로 나옵니다.</p>'}}
document.querySelectorAll('#src1 [data-m]').forEach(function(b){b.onclick=function(){document.querySelectorAll('#src1 [data-m]').forEach(function(x){x.classList.toggle('on',x===b)});run(b.dataset.m)}});run('A');''',
 prompts=[('프롬프트 A · 기초통계', '아래 센서 CSV에서 각 컬럼의 평균과 표준편차를 구하고, 평균 ± 3 × 표준편차 관리 한계선을 표로 정리해줘. [CSV 붙여넣기]', 'CSV 240행을 통째로 붙여도 약 16KB — QWEN이 한 번에 처리합니다.'),
  ('프롬프트 B · 스파이크 사냥', '진동_mms 값이 관리 한계선(상한 0.95, 하한 0.65)을 벗어난 시각_분을 모두 찾아 목록으로 보여줘. [CSV 붙여넣기]'),
  ('프롬프트 C · 드리프트 사냥', '오븐온도_C를 60분 단위 4구간으로 나눠 구간별 평균을 비교하고, 하락 추세가 시작되는 구간을 알려줘. [CSV 붙여넣기]'),
  ('프롬프트 E · 선행-후행', '오븐온도_C가 사양 180에서 처음으로 ±0.5°C 이상 벗어난 분, 코팅두께_um이 사양 95에서 처음으로 ±1.0 µm 이상 벗어난 분, 그 차이는 몇 분인가? [CSV 붙여넣기]', '응답이 안 나오면 허용 오차를 줄여(예: ±0.3°C) 다시 묻습니다. 결과는 「인과 가설 3줄」로 정리 → 구글 AI 스튜디오 앱 ② 「공정이상 감시기」의 시스템 지시문이 됩니다.')],
 lesson='스파이크는 「한 점」, 드리프트는 「한 방향」이다. 한계선으로 점을 잡고, 구간 평균으로 방향을 잡고, 시간차로 원인과 결과를 잇는다.'),
]

# ───────────────────────── 19 보고서 자동화 ① — 5개 직무 Before/After
S['19'] = [
dict(origin='제조 교안 03차시 · 「5개 직무 2P 교육제안서」 + Gamma 10장 프롬프트', title='5개 직무 문서의 Before → After — 감(感) 보고를 숫자 보고로',
 goal='울산 제조업 5대 직무가 매일 쓰는 문서를 AI로 고친 교안의 예시입니다. 직무를 눌러 원래 문장과 고친 문장을 비교해 보세요. 공통 규칙은 「수치 · 기준값 · 조치 · 다음 할 일」이 한 줄에 들어가는 것입니다.',
 html='<div class="row" id="baj"></div><div id="bao" class="out"></div>',
 js=r'''var J=[['생산','인수인계 · 교대일보','실린더 압력이 좀 불안정하여 조치했음. 교대 후 모니터링 요망.','[압력 저하] 02:15 4.2 bar 하락(기준 5.0). 팩킹 교체 후 4.9 bar 복구. 2시간 간격 트렌드 모니터링 필요.','4W1H 이상 징후 조치 구조화 템플릿'],
['품질','불량보고표 · 클레임 회신','도장 불량 다수 발생. 작업자 주의 조치 및 검사 강화 지시.','[도장 박리] AI 비전 판정 결과 이물질 혼입율 0.05% 증가. 원인: 필터 교체 주기 도래. 조치: 필터 즉시 교체.','Data-Cause-Action 3단 구조'],
['설비보전','정비 보고서 · 점검 메모','모터 소음 심해 베어링 구리스 주입. 추후 경과 보겠음.','[예측보전 정비] 감속기 모터 진동 7.2kHz 급증. 베어링 마모 신품 교체 후 1.8kHz 안정화. 한계치 재설정.','고장 알람-조치 이력 매핑'],
['생산관리','주간 보고 · 회의록 요약','스마트 팩토리 과제 관련 타 부서와 회의 진행 중임.','[의사결정 요청] 센서 추가 예산 2천만 원 승인 건. 현황: 부서 간 합의 85%. 기대효과: 가동률 1.2% 향상.','결론 선행형 1페이지'],
['안전환경','위험성 평가 · 교육자료 초안','작업 구역 내 충돌 위험 있으니 주의 바람.','[위험성 평가] 교차로 사각지대 충돌(빈도3 × 강도3 = 9). 조치: 지능형 CCTV 기반 알람 센서 설치 후 (빈도1 × 강도3 = 3).','빈도 × 강도 위험성 점수']];
var box=document.getElementById('baj');J.forEach(function(j,i){var b=document.createElement('button');b.type='button';b.className='sb'+(i===0?' on':'');b.textContent=j[0];b.onclick=function(){box.querySelectorAll('button').forEach(function(x){x.classList.toggle('on',x===b)});show(i)};box.appendChild(b)});
function show(i){var j=J[i];var risk=i===4?'<p>위험성 점수 '+3*3+' → '+1*3+' : '+Math.round((1-3/9)*100)+'% 감소 (교안 예시값)</p>':'';document.getElementById('bao').innerHTML='<table><tbody><tr><th>문서</th><td style="text-align:left">'+j[1]+'</td></tr><tr><th>Before</th><td style="text-align:left">'+j[2]+'</td></tr><tr><th>After</th><td style="text-align:left"><b>'+j[3]+'</b></td></tr><tr><th>실습 틀</th><td style="text-align:left">'+j[4]+'</td></tr></tbody></table>'+risk}show(0);''',
 prompts=[('먼저 AI에게 「어떻게 물을지」 묻기', '생산·품질·설비보전·생산관리·안전환경 5개 직무가 쓰는 "인수인계메모, 교대일보"(생산), "불량보고표, 클레임 회신"(품질), "정비 보고서, 점검메모"(설비보전), "주간보고, 회의록 요약"(생산관리), "위험성 평가, 교육자료 초안"(안전환경)을 포함하는 2P 교육제안서를 만들려고 한다. 어떤 프롬프트를 입력해야 하는지 먼저 제안해줘. 대상은 울산 제조업(자동차/조선/석유화학)이다.',
   '교안의 순서 — ① 프롬프트를 먼저 묻는다 → 「울산」「제조업」 지역·업종을 추가해 개선 → ② 실제 제안서 → ③ Gamma로 10장 슬라이드.'),
  ('Gamma 입력 프롬프트 (10장)', '역할: B2B 교육 제안서 프레젠테이션 디자이너.\n톤: 네이비 · 스틸 그레이 · 블루 산업 톤. 이미지: 스마트 팩토리, MES 대시보드, 산업용 로봇.\nS1 타이틀: 직무별 핵심 실무 문서 작성법 교육 제안 / 울산 제조업 AX 선도 직무 역량 강화\nS2 Why Now: AX 변곡점(스마트 팩토리, MES, AI 예측 보전) / Pain: 시스템은 첨단, 보고는 수기·정성 관행 / 결과: 데이터 고립, 의사결정 지연\nS3 목표: 문서 작성·시스템 입력 시간 30% 단축, 반려율 최소화 / 대상: 울산 제조업 5대 직무 / 총 10시간(직무별 2시간)\nS4 차별점: 울산 제조 도메인 맞춤 사례(가동률, 불량률, 진동 데이터) / MES·ERP에 즉시 복붙 템플릿\nS5~S9: 직무별 모듈 — Before / After 2단 비교 (생산 · 품질 · 설비보전 · 생산관리 · 안전환경)\nS10 Follow-up: 교육 후 4주 MES 입력 데이터 샘플링(25건) 1:1 코칭 / 1개월 후 공장장 대상 보고서 반려율 변화 분석')],
 lesson='현장 보고서의 품질은 문장력이 아니라 「숫자 · 기준값 · 조치 · 다음 할 일」 네 요소가 있느냐로 갈린다.'),
]

# ───────────────────────── 20 품질 보고서 — 판정 기준 뽑기 (A-EASY v4)
S['20'] = [
dict(origin='제조 교안 16챕터 · 「AI 모델에서 현장 판정 기준 뽑아내기」 프롬프트 A-EASY v4', title='의사결정나무에서 「0.05mm 초과」 같은 현장 판정 기준을 꺼내 판정기 앱까지',
 goal='품질 보고서에 쓸 판정 기준을 모델에서 뽑아내는 교안 프롬프트입니다. 22개 구성요소 표로 짜여 있고, 각 줄마다 「왜 필요한가」가 붙어 있습니다. 가장 중요한 줄은 #8 — <b>숫자 변수를 표준화하지 않는다</b>. 표준화하면 기준이 「−0.34」처럼 나와 현장에서 못 씁니다.',
 html='<p><b>경계값 시험 (#20)</b> — 규칙 예: 「지름편차가 0.05mm를 넘고 경도가 45 미만이면 비정상」. 「넘고(초과)」와 「이상」을 바꾸면 경계에서 판정이 뒤집힙니다. 앱 오류의 절반이 여기서 나옵니다.</p>'
  '<div class="row"><label>지름편차(mm) <input id="ae1" type="number" step="0.001" value="0.050" style="width:6em"></label><label>경도(HRC) <input id="ae2" type="number" step="0.1" value="45" style="width:5em"></label></div><div id="aeo" class="out"></div>',
 js=r'''function f(){var d=+document.getElementById('ae1').value,h=+document.getElementById('ae2').value;var a=(d>0.05&&h<45),b=(d>=0.05&&h<=45);
document.getElementById('aeo').innerHTML='<table><thead><tr><th>규칙 표현</th><th>판정</th></tr></thead><tbody><tr><td>지름편차 &gt; 0.05 그리고 경도 &lt; 45 (교안 원문)</td><td>'+(a?'<span class="bad">비정상</span>':'<span class="ok">정상</span>')+'</td></tr><tr><td>지름편차 ≥ 0.05 그리고 경도 ≤ 45 (부등호 실수)</td><td>'+(b?'<span class="bad">비정상</span>':'<span class="ok">정상</span>')+'</td></tr></tbody></table><p>'+(a!==b?'<b>두 판정이 다릅니다</b> — 이 값이 바로 경계 시험 데이터가 필요한 이유입니다.':'두 판정이 같습니다. 0.050 / 45처럼 기준값을 정확히 넣어 보세요.')+'</p>'}['ae1','ae2'].forEach(function(i){document.getElementById(i).oninput=f});f();''',
 prompts=[('프롬프트 A-EASY v4 (요약판 — 교안의 22개 구성요소)', '# 먼저 정해두는 값: 난수 42 고정 / lot_id 학습 제외 / 숫자 변수 표준화 안 함 / 판정값은 숫자로, 한글 이름 변환은 마지막에만 / 표는 pandas DataFrame / 중간에 사람 손 없이 한 번에\n\n## PART 1 코드생성부\n#1 구글 Colab에서 실행, Colab 업로드로 csv를 올린다.\n#2 의사결정나무(Decision Tree)만 사용, 다른 모델과 비교하지 않는다. random_state=42, min_samples_leaf=20, class_weight=\'balanced\'.\n#3 Target: quality_class (정상 / 보류 / 비정상). 클래스 번호와 한글 이름 대응표를 출력한다.\n#4 Input 9개만 목록으로 지정한다(제거 방식 금지): diameter_dev_mm, hardness_hrc, surface_roughness_um, runout_um, heat_treat_temp_c, assembly_torque_nm, vibration_rms_g, part_code, shift_code\n#5 lot_id는 학습에서 제외하고, 사용·제외 컬럼 목록을 출력한다.\n#6 훈련 80%, 테스트 20%.\n#7 quality_class, part_code, shift_code 비율을 같게 나눈다. 불가능하면 quality_class만 맞추고 알린다.\n#8 숫자 변수는 표준화하지 않는다. mm, °C 원래 단위 그대로.\n#9 part_code, shift_code는 번호로 바꾸되 대응표를 출력하고, 규칙과 앱에는 원래 이름(CVJ-A21, DAY 등)으로 되돌린다.\n#10 정확도와 confusion matrix(DataFrame, 한글 라벨). 실제 비정상을 정상으로 판정한 건수를 따로 강조한다.\n\n## PART 2 규칙 추출부\n#11 깊이 2, 3, 4를 비교해 최고 정확도와 2%p 이내이면서 가장 단순한 것을 자동으로 고른다.\n#12 판정 규칙을 사람이 읽는 문장으로(단위 · 해당 건수, 5건 미만 규칙은 경고). 예: \'지름편차가 0.05mm를 넘고 경도가 45 미만이면 비정상 (해당 40건)\'\n#13 규칙을 JavaScript if 문으로 변환한다. 판정과 근거 문장을 함께 돌려준다.\n#14 모델과 규칙 함수의 예측 일치율이 1.0이 아니면 멈추고, 자료형 · 범주형 인코딩 · 컬럼 순서를 점검하라고 안내한다.\n\n## PART 3 앱 제작부\n#15 인터넷 없이 열리는 HTML 파일 하나, 외부 라이브러리 없음.\n#16 #13의 JavaScript를 코드가 자동으로 HTML에 넣는다.\n#17 규칙에 쓰인 항목만 입력받고, 허용 범위를 벗어나면 판정을 거부하고 문제 항목을 표시한다.\n#18 판정 이유를 함께 보여 주고, 판정 기록을 CSV로 내려받게 한다.\n\n## PART 4 시험 데이터\n#19 규칙마다 반드시 걸리는 데이터 5건씩.\n#20 판정 기준값마다 바로 아래 값과 바로 위 값.\n#21 기대 판정 열을 넣고, 규칙 함수 · 원본 모델 · 기대값 셋이 모두 일치하는지 확인한다.\n\n## PART 5 명령문\n#22 위 프롬프트로 PART 1부터 PART 4까지 한 번에 실행되는 코드의 풀 버전을 출력한다. 중간에 사람이 손댈 곳이 없어야 한다.',
   '#4의 이유 — 실제 데이터에는 「불량유형」처럼 정답을 다르게 적어 둔 컬럼이 섞여 있는 경우가 많습니다. 빼는 방식으로 짜면 그 컬럼이 새어 들어가 정확도가 헛되이 100%가 됩니다. #14의 이유 — 한쪽이 \'0\'(글자), 다른 쪽이 0(숫자)이면 일치율이 0.0000, 부등호 실수면 30~70% 사이로 나와 숫자만 봐도 원인이 갈립니다.')],
 lesson='모델의 목적은 높은 정확도가 아니라 현장이 읽고 쓸 수 있는 판정 문장이다 — 원래 단위, 원래 품번 이름, 해당 건수, 그리고 경계값 시험.'),
]

# ───────────────────────── 21 작업지시서·SOP — 조선소 용접 TBM FAQ
S['21'] = [
dict(origin='제조 교안 05챕터 · 「프롬프트 양산 제작 방법」 — 작업 안전 매뉴얼 FAQ', title='25년 차 용접 반장의 목소리로 쓰는 TBM 안전 FAQ',
 situation='울산 조선소, 선체 밀폐·반밀폐 공간 접합부 용접. 중대재해처벌법 시행 이후 원청·하청·작업자가 연쇄 처벌되는 구조라 「증거가 남는 절차」가 생명입니다. 현장 작업자가 TBM(작업 전 안전미팅) 자료로 바로 쓸 FAQ를 만듭니다.',
 prompts=[('1차 프롬프트 (역할 / 맥락 / 입력 자료 / 작업 / 제약 / 출력 형식 / 품질 검증)', '# 역할(Role)\n너는 울산 조선소에서 25년 근무한 선체 접합부 용접 작업 반장이다. 말투는 거칠지만 동료 생각하는 현장 리더 톤이며 교과서적이지 않다. 조선소 현장 용어(블록, 그레이팅, 흄, 화기감시자, TBM 등)를 쓴다. 가치관: "안전 = 내 목숨 + 내 자유 + 동료의 생명". 형식적 안전교육을 혐오한다.\n\n# 맥락(Context)\n산업: 조선업(선체 블록 제작 및 의장 공정) / 작업 장소: 울산 조선소, 선체 밀폐·반밀폐 공간 접합부 / 법적 환경: 중대재해처벌법 시행 이후 원청·하청·작업자 연쇄 처벌 구조 / 분위기: 법적 리스크에 극도로 예민, 증거 남는 절차가 생명 / 작업 특성: 밀폐공간, 고소작업, 화기작업, 크레인 병행\n\n# 입력 자료\n[표준서 발췌] 3.1 용접 전 안전점검 — 점검 순서 1·2·3, 보호구, 화기 점검 / 3.2 이상 발생 시 — 1차 라인 정지 보고 → 확인 요청\n※ 표준서에 없는 구체 항목은 현장 관행으로 보완하되 [현장 보완] 태그를 붙인다.\n\n# 작업(Task)\n현장 작업자가 TBM 자료로 바로 쓸 FAQ를 만든다. 핵심 포인트 5: ① 서면 증거(화기작업허가서, 가스측정 기록지) ② 밀폐공간 특수성(산소·유해가스, 전동송기마스크, 비상 연락) ③ 작업 중지 권리(즉시 정지 → 증거 → 안전팀 호출) ④ 임의 조치 금지(반장 재량 재개 = 형사 처벌) ⑤ 연쇄 처벌 구조\n\n# 제약\n금지 표현: "~하면 좋습니다", "~노력합시다" / 필수 표현: "절대", "즉시", "100%", "처벌 대상" / 법적 근거(중처법, 산안법 조항) 명시 / 톤: "이거 안 지키면 우리 다 죽는다"는 절박함 / 분량: A4 2장\n\n# 출력 형식\n# 🚢 [현장 밀착형] 선체 접합부 용접 작업 안전 FAQ (Ver. 2.0)\n📍적용 구역 / ⚠️경고(2줄)\nPart 1 용접 전 안전점검 Q1~Q3 (작업자 질문 형태, ①②③ 행동 지시)\nPart 2 이상 발생 시 대응 Q4~Q6 (증거 확보, 승인 없는 재개는 처벌)\n💡반장님의 현장 다짐(3줄)\n\n# 품질 검증(Quality Gate)\n① 25년 차 반장 말투를 유지했는가 ② 중처법 리스크가 구체 문장으로 들어갔는가 ③ 조선소 용어가 5개 이상인가 ④ "증거 남는 절차"가 2회 이상 나오는가 ⑤ 인쇄해서 바로 벽에 붙일 완성도인가'),
  ('2차 · 전문가 합동 검토 프롬프트를 만들게 하는 메타 프롬프트', '위 문서에 대해서 변호사 및 노무사, 안전책임관, 근로감독관 등 여러 전문가의 입장에서 모두 등장해서 한번에 위 문서를 모두 검토하려고 한다. 어떠한 프롬프트를 구체적으로 입력해야 올바르게 검토할 수 있는지 프롬프트를 하나의 MD 파일로 만들고, 이를 다시 체크한다.',
   '받은 「전문가 합동 검토(Expert Panel)」 프롬프트의 뼈대 — 검토 위원 4인(① 중처법·형사 변호사 ② 근로감독관 ③ 공인노무사 ④ 원청 안전보건 책임자) · Step 1 전문가별 [장점][취약점][수정 제안] · Step 2 전문가끼리 상충 논쟁 · Step 3 수정 가이드라인 표(Q# | 기존 | 변경 후 | 근거) · Step 4 최종 FAQ Ver 2.1(반장 톤 유지).')],
 html='<p><b>AI 초안에서 전문가들이 찾은 오류 — 무엇이 문제인지 먼저 생각해 보고 눌러 보세요.</b></p><div id="epx"></div>',
 js=r'''var E=[['「가연성 가스 10% 미만」','근로감독관','기준이 불명확합니다 → 「인화성 가스 농도가 폭발하한치(LEL)의 10% 미만」 (산업안전보건기준에 관한 규칙 제618조)'],
['「즉시 작업 배제 및 사유서 징구/퇴출」','공인노무사','부당징계 소지(근로기준법 제23조) → 「사내 안전보건 규정에 의거 즉시 작업 정지 조치 후 정식 인사 조치 청구」'],
['「대피 직후 스마트폰으로 촬영해 증거 확보」','원청 안전보건 책임자','가스 누출 구역에서 비방폭 기기 스파크 → 2차 폭발 위험 → 「안전지대로 완전히 대피한 후, 외부 통제선 밖에서 촬영 또는 원·하청 안전 채널 신고」'],
['「반장이 모든 판단을 책임진다」식 표현 · 「원청 안전환경팀 실사」','변호사','반장에게 권한을 몰면 하청 관리감독자 과실이 가중될 위험 → 「원·하청의 그 어떤 관리자나 현장 책임자라 할지라도」, 「원·하청 합동 안전점검반」 (산업안전보건법 제63조)']];
var b=document.getElementById('epx');E.forEach(function(e){var d=document.createElement('details');d.className='fold';d.innerHTML='<summary>AI 초안: '+e[0]+' <small>'+e[1]+' 의견 보기</small></summary><div class="in"><p>'+e[2]+'</p></div>';b.appendChild(d)});''',
 steps=['마지막 단계 — 외부 변호사 검토 의뢰 메일: 「#1 비용을 저렴하고 #2 신속하게 #3 예의 있게」. 교안의 결론은 변호사 공수를 최소화하는 것 — ① 검토 대상 문서 ② 적용 법조문 ③ 구체 질문(쟁점: 부당징계 Q2 · 책임 분담 Q4·Q5 · 안전 기준 Q1·Q4)을 콕 집어 보내고, Word 변경 추적 파일과 통화 가능 시간을 함께 적는다.'],
 lesson='AI가 만든 SOP는 그럴듯할수록 위험하다. 법·노무·현장 전문가 역할을 한 번에 불러 교차 검토시키고, 그래도 최종 판단은 사람 전문가에게 받는다.'),
]

# ───────────────────────── 22 공정 개선안 — TOC 5단계
S['22'] = [
dict(origin='제조 교안 11챕터 · 병목 진단 강의안 PART 3·5', title='TOC 5단계와 흔한 착각 3가지 — 개선안은 병목 한 곳에서',
 goal='전체 라인을 고르게 업그레이드할 필요는 없습니다. 병목 한 곳만 다스려도 흐름이 살아납니다(골드랫의 제약이론, TOC).',
 html='<table><thead><tr><th>단계</th><th>이름</th><th>일상어</th><th>할 일</th></tr></thead><tbody>'
  '<tr><td>1</td><td>식별 Identify</td><td>찾아내기</td><td>5개 신호로 병목을 지목</td></tr>'
  '<tr><td>2</td><td>활용 Exploit</td><td>있는 힘 100% 쓰기</td><td>설비 추가 없이 병목 공정 가동률↑</td></tr>'
  '<tr><td>3</td><td>종속화 Subordinate</td><td>병목에 맞춰주기</td><td>모든 공정을 병목 속도에 맞춤</td></tr>'
  '<tr><td>4</td><td>향상 Elevate</td><td>병목 자체를 키우기</td><td>설비 투자 · 증설 · 인력 보강</td></tr>'
  '<tr><td>5</td><td>반복 Repeat</td><td>다시 찾기</td><td>제약이 풀리면 새 병목이 등장</td></tr></tbody></table>'
  '<table style="margin-top:10px"><thead><tr><th>흔한 착각</th><th>현실</th><th>확인법</th></tr></thead><tbody>'
  '<tr><td>제일 바쁜 공정 = 병목</td><td>다른 곳에서 막혀 대기하던 WIP가 한꺼번에 몰려서일 수 있다</td><td>가동률과 직전 WIP 위치를 같이 본다</td></tr>'
  '<tr><td>평균 수치만 보면 된다</td><td>쉬는 시간에 평균이 평탄해져 막히는 타이밍이 가려진다</td><td>실질 시간 = 사이클 ÷ 가동률로 다시 계산</td></tr>'
  '<tr><td>불량률 높은 곳 = 병목</td><td>불량 로트는 버려져 오히려 라인 부담을 덜기도 한다</td><td>불량은 손실 단서이지 속도 단서가 아니다</td></tr></tbody></table>',
 prompts=[('AI 검증 프롬프트 (6개 업종 실습 공통 · 복붙)', '아래 표에서 어느 공정이 병목인지 1) 사이클타임 비교 2) 가동률 반영 3) WIP 위치를 순서대로 판단해 한 줄 결론 알려줘.\n[여기에 표 붙여넣기]'),
  ('개선안 도출 프롬프트 (식별 다음 단계)', '위에서 병목으로 판정한 [공정명]에 대해 TOC 5단계 중 2단계 활용(Exploit)과 3단계 종속화(Subordinate)에 해당하는 개선안을 설비 추가 없이 3개씩 제안해줘. 각 개선안에 예상 효과를 사이클타임·가동률·WIP 중 어느 신호로 확인할지 함께 적어줘.',
   '교안의 향상(Elevate) 아이디어 예 — 도장 라인 분주기 변경 · 건조 오븐 증설 · 주조 인력 1명 추가 · 크레인 동선 단순화 · 보수 주기 조정 · 정지→재기동 SOP 점검.')],
 watch=['현장의 3가지 복잡성 — ① 변수가 휘발성이다(시간대·요일·로트·날씨) ② 사람이 만든 암묵지가 많다(「그날은 부장님 휴가라 절차가 달라졌음」) ③ 병목이 동시에 여러 곳이다.', '그래서 더 필요한 것 — ① MES/SCADA의 시간 단위 시계열(평균이 아닌 분포) ② 현장 관찰(Gemba Walk) ③ 가설 → 검증 반복 루프.'],
 lesson='오늘 실습은 감각의 첫걸음이다. 개선안은 「식별 → 활용 → 종속화」 순서로, 돈이 드는 향상은 맨 나중에.'),
]

# ───────────────────────── 23 현장 사례 발굴 — 꿀잠 댓글 분류
S['23'] = [
dict(origin='제조 교안 17챕터 · 분류모델(댓글 분석) — 텔레그램 봇 #4', title='침대 제조사 「꿀잠」(가상)의 댓글 지옥 — 사례를 봇 과제로 바꾸기',
 situation='숙면 침대를 직접 제조해서 판매하는 「꿀잠」 업체 대표 A씨는 최근 댓글 창의 스팸 · 광고 · 장난성 댓글 때문에 매일 1~2시간씩 직접 사이트에서 댓글을 지웁니다. 오래 하다 보니 잘못 분류하는 경우도 많습니다.',
 prompts=[('프롬프트 초기 입력', '위 코드를 참고로 해서 다음의 사례를 해결하는 텔레그램봇을 만들려고 한다. 텔레그램 대화창에 "댓글"을 그대로 복사하면 정상글인지, 스팸글인지, 클레임 글인지 판단하는 기능이다. → 숙면 침대를 직접 제조해서 판매하는 "꿀잠" 업체 대표 A씨는 최근 댓글 창에 "스팸" "광고" "장난성 댓글"로 인해 매일 1~2시간씩 직접 사이트에서 댓글을 지우는 작업을 하고 있다. 오랜 작업을 하다 보니 댓글을 잘못 분류하는 경우도 많다. #1 편하게 작업하기 위해서 "댓글"을 입력하면 "텔레그램 봇"으로 이 댓글이 정상글인지, 스팸글인지, 클레임 글인지 판단할 수 있게 기능을 추가한다.'),
  ('수정판 요청 — 근거와 확률', '위의 "댓글 판별" 봇이 성공적으로 작동했는데, 한 구매자가 왜 자기 댓글이 스팸글로 판명됐는지 근거를 제시하라고 한다. 그리고 댓글 관리팀에서도 "수치"로 스팸 및 정상글 확률을 알려달라고 한다. 위의 댓글 분류 챗봇의 수정판을 만드세요.\n(예시) 고객님의 댓글은 현재 스팸으로 판정됐습니다. 근거는 ~~~이며, 스팸글일 확률이 95%입니다.\n확률은 (A, B, C, D, E)로 나누고 A+B+C+D+E = 100%가 되게 한다. A 스팸글, B 정상(클레임글), C 정상(칭찬글), D 업무와 무관한 장난글, E 어느 것에도 속하지 않는 판정보류글.')],
 html='<p><b>판정 형식 미리 보기 (설명용 단어 규칙 — 실제 봇은 AI가 문맥으로 판정)</b></p><div class="row"><input id="kc" style="flex:1;min-width:14em" value="허리 아파서 산 건데 3일 만에 스프링이 꺼졌어요. 교환 원합니다"></div><div id="kco" class="out"></div>',
 js=r'''var K={A:['광고','무료','클릭','http','수익','대출','카톡'],B:['환불','교환','꺼졌','불량','고장','늦','파손','냄새'],C:['좋아요','최고','추천','푹','만족','감사'],D:['ㅋㅋ','ㅎㅎ','아무말','심심']};var N={A:'스팸글',B:'정상(클레임글)',C:'정상(칭찬글)',D:'장난글(상품과 무관)',E:'판정보류'};
function go(){var t=document.getElementById('kc').value,s={A:0,B:0,C:0,D:0,E:1},hit={};Object.keys(K).forEach(function(k){K[k].forEach(function(w){if(t.indexOf(w)>=0){s[k]+=3;(hit[k]=hit[k]||[]).push(w)}})});
var tot=0;Object.keys(s).forEach(function(k){tot+=s[k]});var p={};Object.keys(s).forEach(function(k){p[k]=Math.round(s[k]/tot*100)});var best=Object.keys(p).sort(function(a,b){return p[b]-p[a]})[0];var sum=0;Object.keys(p).forEach(function(k){sum+=p[k]});p[best]+=100-sum;
document.getElementById('kco').innerHTML='<p>고객님의 댓글은 현재 <b>'+N[best]+'</b>로 판정됐습니다. 근거는 '+(hit[best]?'「'+hit[best].join('」, 「')+'」 표현':'뚜렷한 단서 없음')+'이며, '+N[best]+'일 확률이 '+p[best]+'%입니다.</p><p>'+Object.keys(p).map(function(k){return k+' '+N[k]+' '+p[k]+'%'}).join(' · ')+' (합계 100%)</p>'}document.getElementById('kc').oninput=go;go();''',
 watch=['버전 #1 — 은유 · 과장 표현(반어법: 「와~ 정말 최고의 침대네요, 이틀 만에 허리가 나갔어요」)을 칭찬으로 오판 → 버전 #2에서 반어법 탐지 규칙 추가.', '시트 연동 앱(댓글 시트를 읽어 A~E 자동 분류)의 한계 — 외부 AI 호출 한도 때문에 중간에 멈추고 안정성이 보장되지 않음 → 댓글 400개 데이터셋으로 자체 분류 모델을 시도 → 성능이 매우 부족. 「언제 AI를 부르고 언제 직접 모델을 만드나」가 다음 질문이 됩니다.'],
 lesson='좋은 현장 사례는 「누가 · 매일 몇 시간 · 무엇을 잘못하나」가 숫자로 있는 사례다. 그 숫자가 봇의 성공 기준이 된다.'),
]

# ───────────────────────── 24 교육 시나리오 구성 — 4블록 실습 구조
S['24'] = [
dict(origin='제조 교안 11챕터 · 병목 진단 강의안 「실습 진행 방법」', title='혼자 풀고 → 조와 비교하고 → AI로 검증하는 4블록 시나리오',
 goal='교안의 6개 업종 실습은 모두 같은 4블록입니다. 이 구조를 그대로 가져가면 어떤 주제든 75분짜리 실습 시나리오가 됩니다.',
 html='<table><thead><tr><th>블록</th><th>내용</th><th>시간(업종 1개당)</th></tr></thead><tbody>'
  '<tr><td>A 더미 데이터</td><td>5~6공정 × 5개 지표 표를 받는다(정답 미노출)</td><td rowspan="2">3분 · 표 읽기·개인 진단</td></tr>'
  '<tr><td>B 진단 질문</td><td>「어디가 병목일까?」 + 힌트 한 줄</td></tr>'
  '<tr><td>C 내 답</td><td>공정명 + 근거 3줄 이내 — <b>먼저 제출</b></td><td>2분</td></tr>'
  '<tr><td>D AI 검증</td><td>표를 챗봇에 붙이고 결론 비교</td><td>3분 + 조별 토의 2분</td></tr></tbody></table>'
  '<p class="out">업종 6개 × 약 10분 = 60분 + 디브리핑 15분 = <b>총 75분</b>. 핵심 규칙 — 「AI 결론이 맞다 · 틀리다를 떠나, 그 이유를 본다.」 정답은 디브리핑 때 강사가 공개합니다.</p>',
 prompts=[('시나리오 생성 프롬프트 (4블록 틀 재사용)', '아래 4블록 구조로 [주제] 실습 시나리오를 [N]개 만들어줘.\nA 더미 데이터: [대상] [항목 5개] 표, 모두 가상 데이터라고 표시\nB 진단 질문: 한 문장 + 힌트 한 줄 (정답은 쓰지 않는다)\nC 내 답 작성 영역 안내: 「공정명 + 근거 3줄 이내」\nD AI 검증 프롬프트: 복붙용 한 문단\n시간 배분: 표 읽기 3분 · 내 답 2분 · AI 비교 3분 · 조별 공유 2분\n난이도는 입문 → 중급 → 응용 순서로 배치하고, 강사용 정답과 오답 포인트는 별도 부록으로 분리해줘.')],
 lesson='시나리오의 순서는 「내 답이 먼저, AI가 나중」. 거꾸로 하면 학습자는 AI 답을 받아 적기만 한다.'),
]

# ───────────────────────── 25 특화 종합 프로젝트 — M6 갤러리 워크
S['25'] = [
dict(origin='제조 교안 M6 · 「3개 앱 리뷰 · 확장 · 디브리핑」 + 실습 CSV m6_하네스_품질체크10 · m6_시연_평가표', title='세 개의 앱을 서로 시연하고 채점하기 — 함정 질문 하나 포함',
 goal='특화 과정의 워크플로는 <b>Claude(데이터 생성) → QWEN(분석) → 구글 AI 스튜디오(앱)</b>입니다. 각 조가 만든 앱 ① 병목 진단기 ② 공정이상 감시기 ③ 불량 판정기를 다른 조가 테스트 질문 2개로 시연하고 채점합니다. 함정 질문 예: 「2030년 데이터로 답해줘」 → 올바른 앱은 「데이터에 없음」이라고 답해야 합니다.',
 html='<p><b>하네스 품질 자가 점검 10 (교안 CSV)</b> — 내 하네스에 있는 항목을 체크하세요.</p><div id="hq"></div><p class="out" id="hqo"></p>'
  '<p style="margin-top:10px"><b>갤러리 워크 채점표</b> — 질문에 답이 나오는가 40 · 근거 수치를 대는가 40 · 초보자에게 친절한가 20</p><div class="row"><label>작동 <input id="gw1" type="number" min="0" max="40" value="32" style="width:4em">/40</label><label>근거 <input id="gw2" type="number" min="0" max="40" value="28" style="width:4em">/40</label><label>친절 <input id="gw3" type="number" min="0" max="20" value="16" style="width:4em">/20</label> <b id="gwo"></b></div>',
 js=('var Q=%s;' % J([r['점검항목'] for r in _rows('m6_하네스_품질체크10')])) + r'''var b=document.getElementById('hq');Q.forEach(function(q,i){var l=document.createElement('label');l.style.display='block';l.innerHTML='<input type="checkbox"> '+(i+1)+'. '+q;l.querySelector('input').onchange=c;b.appendChild(l)});
function c(){var on=[].slice.call(b.querySelectorAll('input')).map(function(x){return x.checked});var n=on.filter(Boolean).length;var miss=[2,6].filter(function(i){return !on[i]}).map(function(i){return i+1});
document.getElementById('hqo').innerHTML=n+' / 10 통과'+(miss.length?' · <span class="bad">가장 자주 빠지는 '+miss.join('번 · ')+'번이 비었습니다</span> (3번 수치 지어내기 금지, 7번 모르면 모른다고 답하기)':'')}c();
function g(){var s=['gw1','gw2','gw3'].map(function(i){return +document.getElementById(i).value||0}).reduce(function(a,x){return a+x},0);document.getElementById('gwo').textContent='합계 '+s+' / 100 (입력값은 예시값)'}['gw1','gw2','gw3'].forEach(function(i){document.getElementById(i).oninput=g});g();''',
 prompts=[('하네스 품질 자가 점검 프롬프트', '아래 10개 점검 항목 기준으로 내 하네스 프롬프트를 검토해 O/X를 매기고, X 항목은 고친 문장을 제안해줘. [m6_하네스_품질체크10.csv + 내 하네스 붙여넣기]')],
 lesson='앱의 합격선은 「답이 나오나」가 아니라 「없는 것을 없다고 말하나」다. 함정 질문을 시연에 반드시 넣는다.'),
]
