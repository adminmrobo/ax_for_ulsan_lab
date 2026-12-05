# 챕터 12 · 생성형 AI 실습 — 사전교육 6차 교안(RTPASKFC 8요소 · 14가지 기법 · 카페 창업 / 온라인 패션 쇼핑몰 사례)
PAGE = dict(
num='12', slug='genai_lab', short='생성형 AI 실습', scene='slot',
title='생성형 AI 실습', title_en='Generative AI lab', subtitle='카페 하나를 차리는 결정 다섯 개를, 기법 다섯 개로 이어서 푼다',
kicker='챕터 12 · 도구 실습 · 실습',
question='“입지 · 가격 · 이름 · 문제 해결을 AI에게 한 번에 물으면 될까, 결정마다 다른 방법으로 물어야 할까?”',
desc='공통과정 챕터 12 해설 — 사전교육 6차 교안의 카페 창업 사례로 RTPASKFC 8요소 지시서 뜯어보기와 목표 역산, 단계별 점수로 입지 고르기(생각의 사슬), 세 가지 방법으로 가격 맞춰 보기(자기 일관성), 기준표 투표로 이름 고르기, 분석 · 실행 · 평가를 되풀이하는 문제 해결(ReAct)과 도구 잇기.',
cover_alt='흰 바닥의 3D 작업대. 도구 실습 단계 챕터 12 장면으로 작은 카페 모형과 계산기가 놓여 있다.',
hud='<b>챕터 12</b> · 생성형 AI 실습 — 끌어서 둘러보기',
intro='<p>사전교육 6차 교안은 <b>카페 창업</b>과 <b>온라인 패션 쇼핑몰</b>을 예로, 지시서 8요소(RTPASKFC)와 14가지 기법을 보여 줍니다. 챕터 5에서 기법을 하나씩 익혔다면, 오늘은 <b>결정 하나에 맞는 기법 하나</b>를 골라 이어 붙입니다. 입지는 단계별 점수로, 가격은 세 방법의 비교로, 이름은 기준표 투표로, 문제는 분석 → 실행 → 평가의 되풀이로. 마지막에는 챕터 9 · 10 · 11의 그림 · 음악 · 발표까지 이어 하나의 결과물로 묶습니다.</p>',
kpis=[('8요소', 'R · T · P · A · S · K · F · C'), ('27 · 23 · 27', '입지 A · B · C 단계별 점수 합(교안)'), ('약 5,530원', '세 가격 방법의 평균(교안 결론 5,300~5,800원)'), ('3주기', '분석 → 실행 → 평가 되풀이')],
hero_talk=[('doc', 'front', '오늘은 사장님이 되어 봅니다. 결정마다 AI에게 묻는 방법을 바꿔 보세요.'),
           ('robo', 'happy', '“카페 창업 계획 다 짜 줘” 한 줄이면 끝 아니야?'),
           ('fly', 'magnify', '그러면 입지도 가격도 이름도 그럴듯한 말만 나와. 결정마다 기준과 숫자가 있어야 해.')],
first3=('결정의 종류마다 알맞은 질문 방법이 있습니다. 비교는 단계별 점수, 값 정하기는 여러 방법의 평균, 고르기는 기준표 투표, 문제 해결은 분석 · 실행 · 평가의 되풀이.',
        '한 줄 질문보다 결과의 근거가 또렷해서, 팀원 · 상사에게 왜 그렇게 정했는지 설명할 수 있습니다.',
        '공장에서는 설비 구매 비교(단계별 점수), 단가 정하기(세 방법), 개선 아이디어 고르기(투표), 불량 원인 찾기(되풀이)에 그대로 씁니다.'),
abbr=[('RTPASKFC', 'Role · Task · Policy · Audience · Style · Knowledge · Format · Constraints — 지시서 8요소'), ('CoT', 'Chain of Thought — 생각의 사슬, 단계별로 따져 보기'), ('ReAct', 'Reasoning + Acting — 생각하고 행동하고 결과를 보고 다시 생각하기')],
recap='챕터 5에서 퓨샷 · 생각의 사슬 · 이어 묻기 · 자기 평가 · 투표를, 챕터 9~11에서 그림 · 음악 · 발표 도구를 익혔습니다. 오늘은 그 모두를 한 사례에 엮습니다.',
crew={'asst': '단계 1 발표', 'x1': '단계 1 질문', 'sia': '단계 2 발표', 'moa': '단계 3 발표', 'x2': '단계 4 질문', 'x3': '단계 5 먼저 눌러 보기'},
why=[('결정은 하나씩', '창업 · 개선 계획은 작은 결정의 묶음입니다. 한꺼번에 물으면 각 결정의 근거가 흐려집니다.'),
     ('기준이 곧 설명', '단계별 점수 · 기준표가 있으면 결과를 다른 사람에게 설명하고, 나중에 되돌아볼 수 있습니다.'),
     ('도구 잇기', '말로 정한 것을 그림 · 음악 · 발표로 이어 붙여야 결과물이 됩니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 5(기법) + 챕터 9~11(그림 · 음악 · 발표) → <b>챕터 12(사례 하나에 이어 붙이기)</b> → 챕터 13(산업별 활용) → 챕터 15(최종 실습)</p>',
why_say=('moa', 'sparkle', '카페 대신 우리 공장 개선 과제를 넣어도 똑같이 되겠네요!'),
steps=[
dict(id='s1', short='8요소 · 목표', title='지시서 8요소 뜯어보기 — 그리고 목표를 숫자로 거꾸로 풀기', concept='RTPASKFC 프레임워크', en='RTPASKFC prompt framework', tag='교안: RTPASKFC 프레임워크 8요소',
 scenes=[('조별발표', '주판봇팀', '하루'), ('질문', '초파리팀', 'X1')], sim='문장마다 요소 이름 붙이기 + 목표 역산 계산기',
 situation='교안의 카페 메뉴 개발 지시서를 문장 여덟 개로 나눴습니다. 각 문장은 8요소 중 무엇일까요? 그리고 쇼핑몰 사례의 목표 “3개월 내 월매출 3천만 원, 전환율 2.5%, 객단가 6만 원”이면 한 달에 몇 명이 들어와야 할까요?',
 why=dict(problem='요소 이름을 모르면 지시서를 고칠 때 무엇이 빠졌는지 알 수 없습니다.', limit='“매출을 늘려 줘”처럼 숫자가 없는 목표(Task)는 AI도 사람도 측정할 수 없습니다.', solution='교안의 8요소: <b>Role</b> 역할 · <b>Task</b> 목표 · <b>Policy</b> 정책 · <b>Audience</b> 대상 · <b>Style</b> 말투 · <b>Knowledge</b> 참고 자료 · <b>Format</b> 형식 · <b>Constraints</b> 제약. 교안 팁대로 “Role, Task, Format은 거의 모든 지시서에” 넣고, Task는 숫자로 씁니다.', easy='요리 주문서에 “누가 만들지 · 무슨 요리 · 몇 인분 · 알레르기 · 예산”을 적는 것과 같습니다.'),
 talk=[('asst', 'board', '문장 옆 버튼을 눌러 요소 이름을 붙여 보세요. 여덟 개 다 맞히면 초록이에요.'),
       ('x1', 'hint', 'Policy(정책)랑 Constraints(제약)는 뭐가 달라요?'),
       ('asst', 'ledger', '정책은 지켜야 할 품질 · 윤리 기준(예: 알레르기 표시), 제약은 시간 · 예산 · 자원 한계(예: 6단계 이내, 원가 1,500원)예요.'),
       ('robo', 'calc', '목표 역산은 내가! 3천만 ÷ 6만 = 500건, 500 ÷ 2.5% = 2만 명!')],
 panel_title='직접 해 보기 — 요소 이름 붙이기와 목표 역산',
 panel='<div id="rk"></div><div class="w-out" id="rko"></div><h4 style="margin:12px 0 4px">목표 역산 (교안 쇼핑몰 사례)</h4><div class="w-row"><span class="sl">월매출 목표</span><input type="range" id="gr" min="1000" max="6000" step="500" value="3000"><b id="grv">3,000</b>만 원</div><div class="w-row"><span class="sl">객단가</span><input type="range" id="ga" min="3" max="12" step="1" value="6"><b id="gav">6</b>만 원</div><div class="w-row"><span class="sl">전환율</span><input type="range" id="gc" min="0.5" max="5" step="0.5" value="2.5"><b id="gcv">2.5</b>%</div><div class="w-out" id="gro"></div>',
 explain='<p>8요소를 모두 넣을 필요는 없습니다. 교안도 “작업 맥락에 따라 중요한 요소들을 선별적으로 적용”하라고 합니다. 다만 <b>Role · Task · Format</b> 셋은 거의 늘 넣습니다. 챕터 5의 RAKT-PF와 겹치는 요소가 많습니다. 이름이 달라도 생각은 같습니다.</p><p>목표 역산 계산: 월 주문 수 = 월매출 ÷ 객단가 = 3,000만 ÷ 6만 = 500건. 필요한 방문자 = 주문 수 ÷ 전환율 = 500 ÷ 0.025 = 20,000명. 이 숫자를 Task에 넣으면 AI의 전략이 “방문자 2만 명을 어떻게 모을까”로 구체화됩니다.</p>',
 interp='공장 버전: “3개월 안에 3호기 멈춤 월 9회 → 3회(Task), 설비 보전 10년 차 엔지니어(Role), 표로(Format), 예산 500만 원 이내(Constraints)”.',
 limit='교안의 “응답 정확도 평균 68% 향상”, “제작 시간 90% 단축” 같은 숫자는 출처가 밝혀져 있지 않아 이 페이지에서는 쓰지 않습니다.',
 quiz=[dict(q='교안이 “거의 모든 지시서에 넣으라”고 한 세 요소는?', o=['Role · Task · Format', 'Policy · Style · Knowledge', 'Audience · Constraints · Style'], a=0, why='역할 · 목표 · 형식은 거의 모든 지시서에 효과적입니다.'),
       dict(q='월매출 3,000만 원, 객단가 6만 원, 전환율 2.5%면 필요한 월 방문자는?', o=['5,000명', '20,000명', '75,000명'], a=1, why='3,000만 ÷ 6만 = 500건, 500 ÷ 0.025 = 20,000명입니다.')]),
dict(id='s2', short='입지 · 단계별 점수', title='입지 고르기 — 기준을 나눠 점수를 매기고, 무게를 정한다', concept='생각의 사슬로 비교하기', en='chain-of-thought comparison', tag='교안: Chain of Thought — 카페 입지 선정',
 scenes=[('조별발표', '초파리팀', '시아'), ('반론', '주판봇팀', '주판봇')], sim='기준별 무게 슬라이더 + 지역별 합계 막대',
 situation='후보 지역 A · B · C. 교안은 유동인구 · 경쟁 점포 · 임대료 대비 수익성 · 타겟 접근성 네 단계로 점수를 매겼더니 A 27점, B 23점, C 27점이 나왔습니다. A와 C가 같습니다. 어떻게 고를까요?',
 why=dict(problem='“어디가 좋아?”라고 한 번에 물으면 AI는 근거 없이 하나를 고르거나, 모두의 장단점만 나열합니다.', limit='단계별 점수를 단순히 더하면 동점이 나오고, 우리 사업에 무엇이 더 중요한지가 반영되지 않습니다.', solution='교안대로 <b>단계를 나누고 단계마다 1~10점</b>을 매기게 합니다. 그리고 교안의 팁 “단순 합산이 아닌 비즈니스 목표에 따른 가중치”를 넣습니다. 직장인 테이크아웃이 목표면 타겟 접근성에, 차별화가 목표면 경쟁 점포에 무게를 더 줍니다.', easy='이사할 집을 고를 때 “출퇴근 · 집값 · 학교”에 점수를 매기고, 우리 집에 아이가 있으면 학교 점수에 두 배를 주는 것과 같습니다.'),
 talk=[('sia', 'explain', '네 기준의 무게를 바꿔 보세요. 막대 길이가 바로 바뀌어요. 무게가 모두 1이면 교안 그대로 A · C 27점 동점이에요.'),
       ('robo', 'chart', '유동인구 무게를 3으로! 그럼 B가 1등!'),
       ('fly', 'point', 'B는 임대료가 3점이야. 사람은 많은데 남는 게 없을 수 있어. 무게는 우리 목표로 정해야지, 원하는 답으로 정하면 안 돼.'),
       ('doc', 'judge', '무게를 먼저 정하고 점수를 보세요. 순서가 바뀌면 결론에 맞춰 무게를 고르게 됩니다.')],
 panel_title='직접 해 보기 — 기준별 무게 정하기',
 panel='<div id="lw"></div><div id="lbars" style="margin-top:8px"></div><div class="w-out" id="lwo"></div>',
 explain='<p>교안의 점수(1~10, 높을수록 좋음): 유동인구 A 7 · B 9 · C 5, 경쟁 점포(적을수록 높음) A 5 · B 4 · C 8, 임대료 대비 수익성 A 6 · B 3 · C 8, 타겟 접근성 A 9 · B 7 · C 6. 합계 A 7+5+6+9 = 27, B 9+4+3+7 = 23, C 5+8+8+6 = 27. 다시 계산해도 교안과 같습니다.</p><p>무게를 넣으면 합계 = Σ(점수 × 무게)입니다. 예를 들어 타겟 접근성만 2로 올리면 A 36, B 30, C 33으로 A가 앞섭니다. 수익성만 2로 올리면 A 33, B 26, C 35로 C가 앞섭니다. 교안의 결론 “A(직장인 타겟) 또는 C(차별화 기회), 세부 목표에 따라 최종 선택”이 바로 이 뜻입니다.</p>',
 interp='공장 버전: 설비 구매 후보 세 대를 가격 · 정비 편의 · 생산 속도 · 공급사 지원 네 단계로 점수 매기게 하고, 우리 공장이 올해 중요하게 보는 기준에 무게를 주세요.',
 limit='점수 자체가 AI의 추정일 수 있습니다. 유동인구 · 임대료처럼 확인 가능한 숫자는 실제 자료로 바꿔 넣으세요(챕터 6의 근거 확인).',
 quiz=[dict(q='교안 입지 점수의 합계 A · B · C는?', o=['27 · 23 · 27', '25 · 25 · 25', '30 · 20 · 27'], a=0, why='A 7+5+6+9, B 9+4+3+7, C 5+8+8+6입니다.'),
       dict(q='동점일 때 무게를 정하는 바른 순서는?', o=['원하는 결론에 맞춰 무게를 고른다', '사업 목표로 무게를 먼저 정하고 점수를 본다', '무게 없이 아무거나 고른다'], a=1, why='무게를 먼저 정해야 결론에 끌려가지 않습니다.')]),
dict(id='s3', short='가격 · 세 방법', title='가격 정하기 — 세 가지 방법으로 따로 구하고, 맞춰 본다', concept='자기 일관성(Self-Consistency)', en='self-consistency', tag='교안: Self-Consistency — 시그니처 라떼 가격 책정',
 scenes=[('조별발표', '주판봇팀', '모아'), ('질문', '초파리팀', 'X2')], sim='세 방법 무게 슬라이더 + 추천 가격',
 situation='시그니처 라떼 가격을 정하려 합니다. 교안은 원가 기반 4,500원, 경쟁사 기반 5,600원, 가치 기반 6,500원을 구하고 “5,300~5,800원이 적정”이라고 결론 냈습니다. 이 범위는 어디서 나왔을까요?',
 why=dict(problem='한 가지 방법만 쓰면 그 방법의 약점이 그대로 가격에 들어갑니다. 원가만 보면 너무 싸고, 가치만 보면 너무 비쌀 수 있습니다.', limit='AI에게 “라떼 가격 정해 줘”라고 하면 근거 없는 숫자 하나가 나옵니다.', solution='교안의 자기 일관성: <b>같은 문제를 서로 다른 방법으로 풀게 하고, 결과를 비교</b>합니다. 세 값이 모이는 곳이 믿을 만한 범위입니다. 세 값의 평균은 (4,500 + 5,600 + 6,500) ÷ 3 ≈ 5,533원으로, 교안의 범위 5,300~5,800원 한가운데에 있습니다.', easy='길을 모를 때 세 사람에게 물어서 두세 명이 같은 방향을 가리키면 그쪽으로 가는 것과 같습니다.'),
 talk=[('moa', 'guide', '세 방법의 무게를 바꾸면 추천 가격이 움직여요. 무게가 모두 같으면 약 5,530원이에요.'),
       ('x2', 'hint', '원가 기반 4,500원은 어떻게 나온 거예요?'),
       ('asst', 'ledger', '교안은 원두 · 우유 · 시럽 · 인건비 · 임대료 몫을 더해 원가 3,600원, 그래서 최소 4,500원은 받아야 한다고 했어요.'),
       ('fly', 'clip', '여기 하나 고칠 게 있어. 교안 지시서에 “원가율 30% 목표”라고 돼 있는데, 3,600원에 30%를 맞추면 12,000원이야. 4,500원과 안 맞아.')],
 panel_title='직접 해 보기 — 세 방법의 무게와 추천 가격',
 panel='<div id="pw"></div><div id="pbar" style="position:relative;height:74px;margin:12px 0;background:linear-gradient(90deg,#eef2f6,#f8fafc);border-radius:8px"></div><div class="w-out" id="pwo"></div>',
 explain='<p><b>원자료 바로잡기 —</b> 원자료의 “원가율 30% 목표”를 이 페이지에서는 “<b>재료비 기준</b> 원가율 30% 목표”로 바꿔 읽습니다. 인건비 · 임대료까지 넣은 원가 3,600원에 원가율 30%를 맞추면 판매가는 3,600 ÷ 0.3 = 12,000원이 되어 교안의 4,500원 · 결론 범위와 맞지 않기 때문입니다. 4,500원은 3,600 ÷ 4,500 = 원가율 80%, 즉 “손해는 안 보는 최소 가격”입니다.</p><p>세 값의 흩어짐(4,500~6,500원, 폭 2,000원)도 정보입니다. 폭이 넓으면 아직 근거가 약하다는 뜻이니, 교안 말대로 “실제 판매 후 데이터로 접근법의 가중치를 조정”합니다.</p>',
 interp='공장 버전: 신규 부품 납품 단가를 원가 기반 · 경쟁사 견적 기반 · 고객 가치(불량 감소 효과) 기반 세 가지로 구하게 하고, 세 값이 모이는 범위를 협상 기준으로 쓰세요.',
 limit='무게는 설명용입니다. 실제로는 시장 · 고객 · 원가 자료의 믿을 만한 정도에 따라 무게를 정합니다.',
 quiz=[dict(q='4,500 · 5,600 · 6,500원의 평균에 가장 가까운 것은?', o=['5,000원', '5,533원', '6,000원'], a=1, why='16,600 ÷ 3 ≈ 5,533원입니다.'),
       dict(q='원가 3,600원에 원가율 30%를 맞추면 판매가는?', o=['4,680원', '12,000원', '5,400원'], a=1, why='3,600 ÷ 0.3 = 12,000원입니다. 그래서 30%는 재료비 기준으로 읽습니다.')]),
dict(id='s4', short='이름 · 투표', title='이름 고르기 — 후보 일곱 개를 기준표로 점수 매기기', concept='샘플링 투표', en='sampling and voting', tag='교안: 샘플링 투표 — 카페 브랜드 네이밍',
 scenes=[('조별발표', '초파리팀', '초파리'), ('질문', '주판봇팀', 'X2')], sim='기준 배점 슬라이더 + 후보 순위',
 situation='“편안함과 수공예 가치를 담은 동네 카페 이름” 후보 일곱 개가 나왔습니다. 교안의 기준은 기억하기 쉬움 30 · 차별성 25 · 발음 편의성 15 · 의미 적합성 30점. 결과는 ‘온기’와 ‘손결’이 1 · 2위였습니다.',
 why=dict(problem='이름은 취향 싸움이 되기 쉽습니다. 목소리 큰 사람의 후보가 뽑힙니다.', limit='AI에게 “좋은 이름 하나”를 달라고 하면 비교할 후보가 없습니다.', solution='교안대로 <b>후보를 여러 개 만들게 하고, 미리 정한 기준과 배점으로 점수를 매기게</b> 합니다. 배점이 곧 우리가 중요하게 여기는 것입니다. 상위 2~3개는 실제 고객 설문으로 한 번 더 확인합니다.', easy='회사 행사 장소를 정할 때 “거리 30 · 비용 30 · 분위기 20 · 주차 20” 표를 먼저 만들고 후보를 채점하는 것과 같습니다.'),
 talk=[('fly', 'magnify', '배점을 바꿔 봐. 차별성 배점을 올리면 순위가 바뀌어. 배점이 우리 생각이야.'),
       ('x2', 'hint', '‘홈브루’는 기억하기 쉬운데 왜 아래예요?'),
       ('fly', 'arms', '흔한 말이라 차별성이 3점(예시값)이야. 다른 가게에서도 쓸 수 있는 이름이지.'),
       ('robo', 'blush', '내 후보 ‘공드림’은… 발음이 좀 어렵구나.')],
 panel_title='직접 해 보기 — 기준 배점 바꾸기',
 panel='<div id="nw"></div><div id="nr" style="margin-top:8px"></div><div class="w-out" id="nwo"></div>',
 explain='<p>후보별 점수(기준마다 10점 만점, 설명용 예시값)에 배점 ÷ 10을 곱해 더합니다. 예: 온기 = 10×3 + 7×2.5 + 10×1.5 + 10×3 = 92.5점. 교안 기본 배점(30 · 25 · 15 · 30)에서는 온기 92.5, 손결 87.5로 교안의 결론과 같은 1 · 2위가 나옵니다.</p><p>교안의 덧붙임: 같은 기준으로 <b>경쟁사 이름도 채점</b>해 보면 차별화 포인트가 보입니다. 그리고 최종 결정 전에 상표 검색(이미 쓰는 이름인지)을 꼭 합니다.</p>',
 interp='공장 버전: 개선 제안 열 건을 “효과 40 · 비용 20 · 실행 쉬움 20 · 안전 20”으로 채점하게 하고, 상위 세 건만 회의에 올리세요.',
 limit='배점 합이 100이 아니어도 순위 비교는 됩니다. 다만 보고할 때는 100점 기준으로 맞추는 편이 읽기 쉽습니다.',
 quiz=[dict(q='교안 기본 배점에서 1위 후보는?', o=['홈브루', '온기', '공드림'], a=1, why='온기가 92.5점(예시값)으로 1위, 손결이 2위입니다.'),
       dict(q='샘플링 투표에서 배점을 정하는 때는?', o=['후보 점수를 본 뒤', '후보를 채점하기 전', '최종 발표 후'], a=1, why='배점을 먼저 정해야 원하는 후보에 맞춰 배점을 고르지 않습니다.')]),
dict(id='s5', short='되풀이 · 잇기', title='문제 해결은 되풀이로, 결과물은 도구 잇기로', concept='ReAct 순환과 도구 연결', en='ReAct cycle and tool chaining', tag='교안: REACT — 오전 매출 저조 문제',
 scenes=[('조별발표', '초파리팀', '박사'), ('질문', '주판봇팀', 'X3')], sim='분석 · 실행 · 평가 단계 넘기기 + 도구 잇기 순서',
 situation='개업 후 오전(7~10시) 매출이 목표의 40%입니다. 교안은 분석 → 실행 → 평가를 되풀이해 원인을 좁혔습니다. 그리고 지금까지 정한 입지 · 가격 · 이름을 로고 그림 · 매장 음악 · 오픈 발표로 이어야 합니다.',
 why=dict(problem='한 번의 분석으로 원인을 다 찾기는 어렵습니다. 첫 해결책이 일부만 고치는 경우가 많습니다.', limit='해결책을 실행하고 결과를 재지 않으면, 무엇이 효과가 있었는지 모릅니다.', solution='<b>분석(Reasoning) → 실행(Acting) → 평가(관찰)</b>를 한 주기로, 평가 결과를 다음 분석의 입력으로 씁니다. 교안의 첫 주기: 대기 5분(경쟁사 3분), 손님 90%가 아메리카노 · 라떼 → 모닝 세트 3종 · 테이크아웃 전담 1명 · 메뉴 간소화 → 대기 2.5분, 객단가 4,500 → 6,000원, 오전 매출 목표 대비 40% → 60%. 남은 문제(매장이 눈에 안 띔)가 둘째 주기의 분석이 됩니다.', easy='고장 난 기계를 고칠 때 “의심 → 부품 교체 → 시운전 → 아직 소리 남 → 다시 의심”을 되풀이하는 것과 같습니다.'),
 talk=[('doc', 'scale', '“다음 단계”를 눌러 한 주기씩 따라가 보세요. 평가에서 남은 문제가 다음 분석이 됩니다.'),
       ('x3', 'hint', '객단가가 4,500원에서 6,000원이면 몇 퍼센트 오른 거예요?'),
       ('robo', 'calc', '(6,000 − 4,500) ÷ 4,500 = 33.3%!'),
       ('fly', 'coffee', '그리고 아래 도구 잇기. 말로 정한 이름이 그림(챕터 9)이 되고, 음악(챕터 10)이 깔리고, 발표(챕터 11)로 나가.')],
 panel_title='직접 해 보기 — 주기 따라가기와 도구 잇기',
 panel='<div id="ra"></div><div class="w-row"><button type="button" class="bt" id="ran">다음 단계 ▶</button><button type="button" class="bt" id="rar">처음으로</button></div><div class="w-out" id="rao"></div><h4 style="margin:12px 0 4px">도구 잇기 — 순서대로 누르기</h4><div class="chipset" id="pp"></div><div class="promptbox" id="ppp" style="margin-top:6px"></div><div class="w-out" id="ppo"></div>',
 explain='<p><b>원자료 바로잡기 —</b> 원자료의 “REACT(Reasoning, Acting, Evaluating in a Cycle, Together)”를 이 페이지에서는 “<b>ReAct(Reasoning + Acting)</b>”로 바꿉니다. 이 기법을 처음 제안한 논문(Yao 외, 2022)은 생각(Reasoning)과 행동(Acting)을 번갈아 하고, 행동의 결과(관찰)를 보고 다시 생각하는 방식으로 정의합니다. 교안의 “평가”는 이 관찰에 해당하므로 내용은 그대로 쓸 수 있습니다.</p><p>도구 잇기는 챕터 5의 이어 묻기(체이닝)를 도구 사이로 넓힌 것입니다. 앞 단계의 결과(이름 · 가격 · 콘셉트)를 다음 도구의 지시서에 그대로 넣어야 결과물이 한 벌처럼 맞습니다.</p>',
 interp='공장 버전: 불량률이 오르면 “원인 추정 → 한 가지 조치 → 일주일 측정 → 남은 원인 추정”을 AI와 함께 기록하세요. 주기마다 숫자 하나를 남기는 것이 핵심입니다.',
 limit='교안의 개선 숫자(대기 시간 · 객단가 · 매출)는 교안이 든 사례 값입니다. 실제 결과는 매장마다 다릅니다.',
 check=dict(title='스스로 점검', items=['지시서에 Role · Task(숫자 목표) · Format을 넣었나요?', '비교는 단계별 점수로, 무게는 목표로 먼저 정했나요?', '값을 정할 때 세 가지 방법으로 구해 맞춰 봤나요?', '고르기는 기준표 배점을 먼저 정하고 채점했나요?', '문제 해결은 주기마다 숫자를 재고, 남은 문제를 다음 분석에 넣었나요?'], ask='우리 [과제]를 결정 다섯 개로 나눠 줘. 결정마다 알맞은 질문 방법(단계별 점수 · 세 방법 비교 · 기준표 투표 · 분석-실행-평가 되풀이)을 고르고, 그 방법으로 쓴 지시서를 하나씩 만들어 줘. 숫자는 내가 준 것만 쓰고 없으면 [확인 필요]로 둬.'),
 quiz=[dict(q='객단가 4,500원 → 6,000원은 몇 % 상승인가?', o=['25%', '33.3%', '50%'], a=1, why='1,500 ÷ 4,500 = 33.3%입니다.'),
       dict(q='ReAct에서 평가(관찰) 결과는 어디에 쓰나?', o=['보고서 끝에만 적는다', '다음 주기의 분석 입력으로 쓴다', '버린다'], a=1, why='관찰을 보고 다시 생각하는 것이 ReAct의 핵심입니다.')]),
],
duel=dict(q='카페 창업 계획, 한 줄로 한꺼번에 묻기냐 결정마다 기법을 골라 묻기냐?', intro='계획을 상사에게 설명할 수 있는 정도(근거의 또렷함, 100점 만점)를 비교합니다. 단계 1의 요소 이름 붙이기와 단계 5의 도구 잇기 결과를 그대로 씁니다.',
 fly_pick='결정마다 기법 하나씩', fly_line='입지는 점수표, 가격은 세 방법, 이름은 투표. 근거가 남아.', robo_pick='“창업 계획 다 짜 줘” 한 줄', robo_line='한 번에 다 나오잖아!',
 metric='근거의 또렷함(점)', step=3,
 run='var a=window.RKN?window.RKN():0,b=window.PPN?window.PPN():0;var fly=Math.min(95,35+a*4+b*5),robo=38;return {fly:fly,robo:robo,flyTxt:fly+"점",roboTxt:robo+"점"};',
 announce='return "결정마다 기법 "+r.fly+"점, 한 줄 질문 "+r.robo+"점(설명용 값).";',
 verdict='return res==="F"?"초파리팀 승. 결정마다 기준과 숫자가 남아 있어 누구에게나 설명할 수 있습니다.":res==="D"?"무승부. 단계 1 · 5를 더 진행해 보세요.":"주판봇팀 승. 요소 이름 붙이기가 아직 덜 됐네요.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>결정 → 기법</th><th>공장에서는</th></tr></thead><tbody>'
 '<tr><td>1 8요소 · 목표</td><td>지시서 = R · T · P · A · S · K · F · C, Task는 숫자로 거꾸로 풀기</td><td>“멈춤 월 9회 → 3회, 예산 500만 원”</td></tr>'
 '<tr><td>2 입지</td><td>단계별 점수 + 목표로 정한 무게 (27 · 23 · 27)</td><td>설비 구매 후보 비교</td></tr>'
 '<tr><td>3 가격</td><td>세 방법 → 모이는 범위 (평균 약 5,533원)</td><td>납품 단가 협상 기준</td></tr>'
 '<tr><td>4 이름</td><td>후보 여러 개 + 기준 배점 먼저 (온기 92.5)</td><td>개선 제안 고르기</td></tr>'
 '<tr><td>5 문제 해결 · 잇기</td><td>분석 → 실행 → 평가 되풀이, 도구 이어 붙이기</td><td>불량 원인 좁히기, 결과 발표</td></tr></tbody></table></div>'
 '<p class="recap"><b>오해를 뒤집는 한 문장 —</b> 좋은 계획은 좋은 한 줄 질문에서 나오지 않습니다. 결정을 나누고, 결정마다 맞는 방법으로 물을 때 나옵니다.</p>',
outro=[('doc', 'verdict', '챕터 13에서는 오늘의 방법을 제조 · 경영지원 등 산업별 사례에 옮겨 봅니다.'),
       ('robo', 'blush', '한 줄 질문은… 근거가 하나도 안 남았어.'),
       ('fly', 'coffee', '대신 점수표 하나, 가격 범위 하나, 투표표 하나가 남았지.'),
       ('sia', 'proud', '무게는 목표로 먼저! 기억했어요.'),
       ('moa', 'cheer', '우리 공장 개선 과제에도 바로 써 볼래요!'),
       ('asst', 'proud', '숫자 정리: 27 · 23 · 27, 약 5,533원, 온기 92.5점, 객단가 33.3% 상승!'),
       ('x1', 'hint', '방문자 2만 명 역산, 신기했어요.'), ('x2', 'hint', '배점이 곧 우리 생각이라는 말이 와닿았어요.'), ('x3', 'hint', '주기마다 숫자 하나, 기억할게요.')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch13_industry.html">챕터 13 산업별 AI 활용</a>에서 오늘의 방법을 우리 업무 사례에 옮깁니다.</p>',
gloss={'RTPASKFC': ('RTPASKFC', '용어', '지시서 8요소: 역할 · 목표 · 정책 · 대상 · 말투 · 참고 자료 · 형식 · 제약.', 'rtpaskfc', 's1'),
       '자기 일관성': ('자기 일관성', '용어', '같은 문제를 여러 방법으로 풀게 하고 결과가 모이는 곳을 고르는 기법(Self-Consistency).', 'self-consistency', 's3'),
       'ReAct': ('ReAct', '용어', '생각(Reasoning)과 행동(Acting)을 번갈아 하고, 결과를 보고 다시 생각하는 방식.', 'react', 's5')},
facts=[('F1', '교안은 프롬프트 8요소를 RTPASKFC(Role · Task · Policy · Audience · Style · Knowledge · Format · Constraints)로 제시한다', '문헌 사실', 'p6', 's1', 'RTPASKFC 프레임워크 8요소'),
       ('F2', '교안의 입지 점수 합계는 A 27 · B 23 · C 27점이다(재계산 일치)', '문헌 사실', 'p6', 's2', 'Chain of Thought 활용 팁'),
       ('F3', '교안의 라떼 가격 세 방법은 4,500 · 5,600 · 6,500원이고 결론 범위는 5,300~5,800원이다', '문헌 사실', 'p6', 's3', 'Self-Consistency - 카페 메뉴 가격 책정'),
       ('F4', '원자료의 “원가율 30% 목표”를 “재료비 기준 원가율 30% 목표”로 바꿔 읽는다(3,600 ÷ 0.3 = 12,000원 불일치)', '정정', 'p6', 's3', ''),
       ('F5', '교안의 네이밍 기준 배점은 30 · 25 · 15 · 30점이고 온기 · 손결이 상위다', '문헌 사실', 'p6', 's4', '샘플링 투표 - 카페 브랜드 네이밍'),
       ('F6', '원자료의 REACT 풀이를 ReAct(Reasoning + Acting)로 바꾼다', '정정', 'yao', 's5', 'ReAct: Synergizing Reasoning and Acting in Language Models'),
       ('F7', '후보 이름 점수와 대항전 점수는 설명용 값이다', '문헌 사실', 'p6', 's4', '')],
refs=[dict(id='p6', title='사전교육 6차 교안 「프롬프트 엔지니어링 실전 — 카페 창업 & 패션 쇼핑몰 사례」', by='안상선'),
      dict(id='yao', title='ReAct: Synergizing Reasoning and Acting in Language Models (ICLR 2023)', by='Yao, S. 외', URL='https://arxiv.org/abs/2210.03629')],
models=['입지 · 가격 숫자는 교안 값을 다시 계산해 그대로 씁니다. 무게는 사용자가 정하는 설명용입니다.', '이름 후보의 기준별 점수는 교안 결론(온기 · 손결 상위)에 맞춘 설명용 예시값입니다.', '대항전 점수는 설명용 값입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
function fmt(n){return Math.round(n).toLocaleString('ko-KR');}
/* 단계 1 */
var RN=['Role 역할','Task 목표','Policy 정책','Audience 대상','Style 말투','Knowledge 참고','Format 형식','Constraints 제약'];
var RK=[['당신은 메뉴 개발 경력 10년의 바리스타입니다.',0],['봄 시즌 시그니처 음료 3종을 개발해 주세요.',1],['주요 알레르기 성분(유제품 · 견과류)을 반드시 표시하세요.',2],['손님은 근처 오피스 20~30대 직장인입니다.',3],['따뜻하고 친근한 말투로 메뉴 설명을 써 주세요.',4],['첨부한 지난 분기 판매 상위 메뉴 자료를 참고하세요.',5],['메뉴마다 이름 · 재료 · 레시피 · 원가 · 판매가를 표로 주세요.',6],['레시피는 6단계 이내, 잔당 재료비 1,500원 이내.',7]],rv=RK.map(function(){return -1;});
function rk(){var ok=0;$('#rk').innerHTML=RK.map(function(c,i){var st=rv[i],good=st<0?null:st===c[1];if(good)ok++;return '<div class="w-row"><span style="flex:1;font-size:14px">'+c[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st<0?'요소 고르기':RN[st])+'</button></div>';}).join('');
 $('#rko').innerHTML='맞게 붙인 요소 <b class="big">'+ok+'/8</b>'+(ok===8?' — 정책(품질 · 윤리 기준)과 제약(시간 · 예산 · 자원)을 구분했습니다.':'');
 $$('#rk .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;rv[i]=(rv[i]+1)%8;rk();};});}
window.RKN=function(){var k=0;rv.forEach(function(v,i){if(v===RK[i][1])k++;});return k;};rk();
function gr(){var r=+$('#gr').value,a=+$('#ga').value,c=+$('#gc').value,o=r/a,v=o/(c/100);$('#grv').textContent=fmt(r);$('#gav').textContent=a;$('#gcv').textContent=c;
 $('#gro').innerHTML='월 주문 = '+fmt(r)+'만 ÷ '+a+'만 = <b>'+fmt(o)+'건</b> → 필요한 월 방문자 = '+fmt(o)+' ÷ '+c+'% = <b class="big">'+fmt(v)+'명</b> (하루 약 '+fmt(v/30)+'명)';}
['#gr','#ga','#gc'].forEach(function(id){$(id).oninput=gr;});gr();
/* 단계 2 */
var LC=['유동인구','경쟁 점포(적을수록 ↑)','임대료 대비 수익성','타겟 접근성'],LS={A:[7,5,6,9],B:[9,4,3,7],C:[5,8,8,6]},lw=[1,1,1,1];
function lwf(){$('#lw').innerHTML=LC.map(function(c,i){return '<div class="w-row"><span class="sl" style="min-width:150px">'+c+'</span><input type="range" min="0" max="3" step="1" value="'+lw[i]+'" data-i="'+i+'"><b>×'+lw[i]+'</b></div>';}).join('');
 var t={},mx=0;Object.keys(LS).forEach(function(k){t[k]=LS[k].reduce(function(s,x,i){return s+x*lw[i];},0);mx=Math.max(mx,t[k]);});
 $('#lbars').innerHTML=Object.keys(LS).map(function(k){var w=mx?t[k]/mx*100:0;return '<div class="w-row"><b style="width:52px">'+k+'지역</b><div style="flex:1;background:#eef2f6;border-radius:6px"><div style="width:'+w+'%;background:'+(t[k]===mx?'#0f766e':'#94a3b8')+';color:#fff;border-radius:6px;padding:3px 6px;font-size:13px">'+t[k]+'점</div></div></div>';}).join('');
 var top=Object.keys(t).filter(function(k){return t[k]===mx;});
 $('#lwo').innerHTML=(top.length>1?'<b>동점: '+top.join(' · ')+'</b> — 무게를 목표에 맞게 정해 보세요.':'앞선 지역 <b class="big">'+top[0]+'</b>')+' · 계산: Σ(점수 × 무게)';
 $$('#lw input').forEach(function(r){r.oninput=function(){lw[+r.dataset.i]=+r.value;lwf();};});}
lwf();
/* 단계 3 */
var PM=[['원가 기반',4500],['경쟁사 기반',5600],['가치 기반',6500]],pw=[1,1,1];
function pwf(){$('#pw').innerHTML=PM.map(function(p,i){return '<div class="w-row"><span class="sl" style="min-width:110px">'+p[0]+' '+fmt(p[1])+'원</span><input type="range" min="0" max="3" step="1" value="'+pw[i]+'" data-i="'+i+'"><b>×'+pw[i]+'</b></div>';}).join('');
 var sw=pw.reduce(function(a,b){return a+b;},0),avg=sw?PM.reduce(function(s,p,i){return s+p[1]*pw[i];},0)/sw:0,lo=4000,hi=7000;function x(v){return (v-lo)/(hi-lo)*100;}
 $('#pbar').innerHTML='<div style="position:absolute;left:'+x(5300)+'%;width:'+(x(5800)-x(5300))+'%;top:0;bottom:0;background:#d1fae5;border-radius:4px"></div>'+PM.map(function(p){return '<div style="position:absolute;left:'+x(p[1])+'%;top:6px;transform:translateX(-50%);font-size:11px;text-align:center">●<br>'+fmt(p[1])+'</div>';}).join('')+(sw?'<div style="position:absolute;left:'+x(avg)+'%;bottom:2px;transform:translateX(-50%);font-size:12px;color:#b45309;font-weight:700">▲ '+fmt(avg)+'</div>':'');
 $('#pwo').innerHTML=sw?'추천 가격 = Σ(값 × 무게) ÷ Σ무게 = <b class="big">'+fmt(avg)+'원</b> '+(avg>=5300&&avg<=5800?'— 교안 범위(초록, 5,300~5,800원) 안':'— 교안 범위 밖. 한 방법에 너무 기댄 건 아닌지 보세요.'):'무게를 하나 이상 주세요.';
 $$('#pw input').forEach(function(r){r.oninput=function(){pw[+r.dataset.i]=+r.value;pwf();};});}
pwf();
/* 단계 4 */
var NC=['기억하기 쉬움','차별성','발음 편의성','의미 적합성'],nwv=[30,25,15,30],NM=[['온기',[10,7,10,10]],['손결',[9,8,9,9]],['포근담다',[7,8,7,9]],['손끝모카',[7,7,7,8]],['아틀리에 커피',[6,5,8,8]],['홈브루',[8,3,9,6]],['공드림',[6,7,6,5]]];
function nwf(){$('#nw').innerHTML=NC.map(function(c,i){return '<div class="w-row"><span class="sl" style="min-width:110px">'+c+'</span><input type="range" min="0" max="50" step="5" value="'+nwv[i]+'" data-i="'+i+'"><b>'+nwv[i]+'점</b></div>';}).join('');
 var sc=NM.map(function(n){return [n[0],n[1].reduce(function(s,x,i){return s+x*nwv[i]/10;},0)];}).sort(function(a,b){return b[1]-a[1];}),mx=sc[0][1]||1;
 $('#nr').innerHTML=sc.map(function(s,i){return '<div class="w-row"><b style="width:22px">'+(i+1)+'</b><span style="width:96px">'+s[0]+'</span><div style="flex:1;background:#eef2f6;border-radius:6px"><div style="width:'+(s[1]/mx*100)+'%;background:'+(i<2?'#0f766e':'#94a3b8')+';color:#fff;border-radius:6px;padding:2px 6px;font-size:12px">'+(s[1]%1?s[1].toFixed(1):s[1])+'</div></div></div>';}).join('');
 var tot=nwv.reduce(function(a,b){return a+b;},0);$('#nwo').innerHTML='배점 합 '+tot+'점 · 1위 <b class="big">'+sc[0][0]+'</b>, 2위 '+sc[1][0]+' (후보 점수는 설명용 예시값)';
 $$('#nw input').forEach(function(r){r.oninput=function(){nwv[+r.dataset.i]=+r.value;nwf();};});}
nwf();
/* 단계 5 */
var RA=[['분석 1','POS 자료: 오전 손님 대부분 테이크아웃 직장인, 주문 후 제공까지 평균 5분(경쟁사 3분), 90%가 아메리카노 · 라떼만 주문.'],['실행 1','모닝 세트(음료 + 미니 베이커리) 3종, 테이크아웃 전담 바리스타 1명, 오전 메뉴 간소화.'],['평가 1','대기 5분 → 2.5분, 객단가 4,500원 → 6,000원(+33.3%), 오전 매출 목표 대비 40% → 60%. 남은 문제: 지나가는 사람 대비 들어오는 비율이 낮다.'],['분석 2','7~9시 보행자 관찰: 매장을 알아보는 비율이 낮고 간판이 잘 안 보인다.'],['실행 2 · 평가 2 …','간판 · 입구 안내를 바꾸고 다시 잰다. 주기마다 숫자 하나를 남긴다.']],ri=0;
function ra(){$('#ra').innerHTML=RA.slice(0,ri+1).map(function(r,i){return '<div class="dpanel" style="margin:4px 0'+(i===ri?';border-color:#0f766e':'')+'"><b>'+r[0]+'</b> — '+r[1]+'</div>';}).join('');
 $('#rao').innerHTML='주기 '+(ri<3?1:2)+' · '+(ri+1)+'/'+RA.length+' 단계'+(ri===2?' — 평가의 “남은 문제”가 다음 분석이 됩니다.':'');$('#ran').disabled=ri>=RA.length-1;}
$('#ran').onclick=function(){if(ri<RA.length-1)ri++;ra();};$('#rar').onclick=function(){ri=0;ra();};ra();
var PP=[['입지 (단계별 점수)','A지역'],['가격 (세 방법)','라떼 5,500원'],['이름 (투표)','온기'],['로고 그림 (챕터 9)','“온기” 글자가 든 따뜻한 손그림 로고'],['매장 음악 (챕터 10)','Calm acoustic, 80 BPM'],['오픈 발표 (챕터 11)','6장: 표지 · 문제 · 해결 · 결과 · 결과 · 다음 계획']],SHF=[3,0,5,2,4,1],pk=[],pwr=-1;
function pp(){$('#pp').innerHTML=SHF.map(function(k){var d=pk.indexOf(k)>=0;return '<button type="button" class="bt'+(d?' good':k===pwr?' badc':'')+'" data-k="'+k+'"'+(d?' disabled':'')+'>'+PP[k][0]+'</button>';}).join('')+'<button type="button" class="bt" id="ppr">다시</button>';
 $('#ppp').innerHTML=pk.length?pk.map(function(k){return PP[k][0]+' → <b>'+PP[k][1]+'</b>';}).join('<br>'):'앞 결과가 다음 도구의 입력이 되도록 순서대로 누르세요.';
 $('#ppo').innerHTML='이은 단계 <b class="big">'+pk.length+'/6</b>'+(pk.length===6?' — 이름 · 가격 · 콘셉트가 그림 · 음악 · 발표에 그대로 들어가 한 벌이 됩니다.':pwr>=0?' · 그 도구는 앞 결과가 아직 없습니다.':'');
 $$('#pp .bt[data-k]').forEach(function(b){b.onclick=function(){var k=+b.dataset.k;if(k===pk.length){pk.push(k);pwr=-1;}else pwr=k;pp();};});$('#ppr').onclick=function(){pk=[];pwr=-1;pp();};}
window.PPN=function(){return pk.length;};pp();
'''
)
