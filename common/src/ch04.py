# 챕터 4 · 프롬프트 디자인 및 최적화 — 사전교육 4차 교안(MODULE 02-01: Ideogram · Gamma · Suno로 강의 콘텐츠 만들기)
PAGE = dict(
num='04', slug='prompt_design', short='프롬프트 디자인', scene='slot',
title='프롬프트 디자인 및 최적화', title_en='Prompt design and optimization', subtitle='그림 · 슬라이드 · 음악 — 결과물 모양에 맞춰 지시서를 고친다',
kicker='챕터 4 · 기초 이론 · 실습',
question='“‘예쁜 포스터 만들어 줘’와 ‘AI WEEK 문구가 가운데, 흰 배경, 네온 블루 포인트’ — 그림 AI는 무엇을 보고 그릴까?”',
desc='공통과정 챕터 4 해설 — 목적별 AI 도구 지도(그림 · 슬라이드 · 음악), 이미지 프롬프트의 주제 · 스타일 · 구도 · 글자, 모순 피하기와 부정 프롬프트, 슬라이드 구조 프롬프트, 음악 프롬프트와 다듬기 4단계, 사용 범위(라이선스) 확인.',
cover_alt='흰 바닥의 3D 작업대. 기초 이론 단계 챕터 4 장면으로 포스터 · 슬라이드 · 음표 상자가 놓여 있다.',
hud='<b>챕터 4</b> · 프롬프트 디자인 — 끌어서 둘러보기',
intro='<p>챕터 3에서 글로 답하는 AI에게 주는 <b>작업 지시서</b>를 만들었습니다. 이번에는 결과물이 <b>그림 · 슬라이드 · 음악</b>입니다. 교안은 세 도구(그림은 Ideogram, 슬라이드는 Gamma, 음악은 Suno)로 강의 콘텐츠를 만드는데, 이 페이지는 도구 이름보다 <b>“결과물 모양에 맞춰 지시서를 고치는 법”</b>을 연습합니다. 도구가 바뀌어도 이 원리는 그대로 씁니다.</p>',
kpis=[('3갈래', '그림 · 슬라이드 · 음악'), ('6요소', '주제 · 스타일 · 구도 · 조명 · 색 · 글자'), ('5장면', '표지 · 문제 · 해결 · 결과 · 다음 계획'), ('4단계', '고르기 → 고치기 → 키우기 → 내보내기')],
hero_talk=[('doc', 'front', '오늘은 글이 아니라 그림 · 슬라이드 · 음악으로 답하는 AI에게 지시서를 씁니다. 원리는 같고, 들어갈 항목이 다릅니다.'),
           ('robo', 'wow', '그림 AI는 “멋지게”라고만 해도 멋지게 그려 주던데?'),
           ('fly', 'magnify', '“멋지게”가 흰 배경인지 검은 배경인지 AI가 어떻게 알아? 무작위로 고른 거야.')],
first3=('그림 · 슬라이드 · 음악을 만드는 AI에게, 결과물 모양에 맞는 항목(주제 · 스타일 · 구도 · 글자 · 분위기 · 장면 순서)을 채운 지시서를 줍니다.',
        '모호한 형용사(예쁜 · 멋진)를 쓰면 결과가 무작위로 나옵니다. 항목을 채우면 원하는 결과가 몇 번 만에 나옵니다.',
        '교육 홍보 포스터 · 발표 자료 · 배경음악을 한나절에 만들고, 쓰기 전에 사용 범위(라이선스)까지 확인합니다.'),
abbr=[('Negative prompt', '부정 프롬프트 — 결과에서 빼고 싶은 요소를 적는 지시'), ('Remix', '리믹스 — 마음에 든 결과를 바탕으로 일부만 바꿔 다시 만들기'), ('Upscale', '업스케일 — 그림의 해상도를 키우기'), ('BPM', '1분당 박자 수, 곡의 빠르기')],
recap='챕터 3에서 작업 지시서를 네 구역(#CONTEXT · #GOAL · #INFORMATION · #OUTPUT)으로 나눴습니다. 오늘은 #OUTPUT이 그림 · 슬라이드 · 음악일 때 무엇을 더 적는지 봅니다.',
crew={'asst': '단계 1 발표', 'x1': '단계 1 질문', 'sia': '단계 2 발표', 'x2': '단계 3 숫자 확인', 'moa': '단계 4 발표', 'x3': '단계 5 먼저 눌러 보기'},
why=[('결과물마다 빠진 항목이 다르다', '그림은 구도와 글자, 슬라이드는 장면 순서, 음악은 분위기와 빠르기가 빠지기 쉽습니다.'),
     ('모호한 말은 무작위가 된다', '“예쁜”의 기준은 사람마다 달라 AI가 아무 쪽이나 고릅니다.'),
     ('한 번에 끝내지 않는다', '고르기 → 고치기 → 키우기 → 내보내기 순서로 다듬는 것까지가 디자인입니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 3(지시서 양식) → <b>챕터 4(결과물 모양별 지시서)</b> → 챕터 5(고급 기법) · 그리고 도구 실습 단계의 챕터 9(그림) · 10(음악) · 11(발표 자료)에서 오늘 만든 지시서를 그대로 씁니다.</p>',
why_say=('moa', 'sparkle', '포스터, 발표 자료, 배경음악까지 하루에요? 행사 준비가 확 줄겠어요!'),
steps=[
dict(id='s1', short='도구 지도', title='목적별 AI 도구 지도 — 그림 · 슬라이드 · 음악', concept='목적별 생성형 AI 도구', en='purpose-based generative AI tools', tag='교안: Visual · Slide · Sound',
 scenes=[('조별발표', '주판봇팀', '하루'), ('질문', '초파리팀', 'X1')], sim='일감 → 도구 짝짓기',
 situation='다음 달 사내 교육 행사를 맡았습니다. 홍보 포스터, 발표 자료, 쉬는 시간 배경음악이 필요합니다. 어떤 AI에게 무엇을 맡길까요?',
 why=dict(problem='글 AI 하나에 모든 걸 시키면, 그림 속 글자가 깨지거나 슬라이드 디자인을 다시 손봐야 합니다.', limit='도구마다 잘하는 결과물이 다릅니다. 그림 속 글자에 강한 도구, 구조를 잡아 슬라이드로 바꾸는 도구, 가사와 분위기로 곡을 만드는 도구가 따로 있습니다.', solution='교안의 세 갈래로 나눕니다. ① Visual — 포스터 · 배너 · 로고 시안(그림 속 글자 표현이 강점) ② Slide — 아이디어를 구조화된 문서 · 슬라이드로(웹 공유 · 협업) ③ Sound — 분위기를 정하는 테마 음악 · 배경음악.', easy='이삿짐을 옮길 때 냉장고는 2인 운반, 책은 상자, 화분은 손으로 옮기는 것처럼 짐 모양에 맞는 방법을 고릅니다.'),
 talk=[('asst', 'board', '아래 여섯 일감을 그림 · 슬라이드 · 음악 중 어디에 맡길지 골라 보세요. 저는 다 맞히는 데 두 번 걸렸어요.'),
       ('x1', 'hint', '로고 시안은 그림이죠? 그럼 회의 요약은요?'),
       ('robo', 'happy', '회의 요약도 슬라이드 도구에 넣으면 알아서 예쁘게 나오겠지!'),
       ('fly', 'point', '요약 글은 글 AI가 먼저야. 슬라이드는 그 요약을 받아서 모양을 입히는 단계고.')],
 panel_title='직접 해 보기 — 일감마다 맡길 도구 고르기',
 panel='<div id="map6"></div><div class="w-out" id="map6o"></div>',
 explain='<p>교안의 세 도구 비교: Ideogram(Visual)은 포스터 · 배너 · 로고 시안 제작에 맞고 특히 <b>이미지 안의 글자(타이포그래피)</b>를 정확히 넣는 데 강합니다. Gamma(Structure)는 메모나 주제어만 넣어도 구조를 잡고 디자인을 입힌 슬라이드를 만들고, 웹 링크로 공유하며 동시에 편집합니다. Suno(Auditory)는 문장 · 가사만으로 보컬 · 악기 · 멜로디가 있는 곡을 만듭니다.</p><p>세 결과물을 이어 붙이면 <b>시각 + 문서 + 청각</b>이 하나의 콘텐츠가 됩니다(교안: 통합 워크플로우). 도구 이름은 바뀌어도 이 세 갈래는 그대로입니다.</p>',
 interp='팀에서 이번 분기에 만들 홍보물 · 보고 자료 · 영상을 적고, 세 갈래 중 어디에 속하는지 표시해 보세요. 한 갈래에 몰려 있으면 그 도구부터 익히면 됩니다.',
 limit='도구마다 무료 · 유료 범위와 회사 보안 규정이 다릅니다. 업무에 쓰기 전에 허용 도구 목록을 먼저 확인하세요(챕터 14).',
 quiz=[dict(q='교육 행사 포스터에 “AI WEEK” 글자를 정확히 넣으려면 어떤 갈래의 도구가 맞나?', o=['음악 생성', '그림 속 글자에 강한 그림 생성', '글 요약'], a=1, why='교안은 이미지 속 텍스트 표현이 강점인 그림 도구(Ideogram)를 포스터 · 로고 시안에 권합니다.'),
       dict(q='메모만 넣어도 구조를 잡아 슬라이드로 만들고 링크로 공유하는 갈래는?', o=['Visual', 'Slide(Structure)', 'Sound'], a=1, why='Gamma처럼 아이디어를 구조화된 슬라이드로 바꾸는 갈래입니다.')]),
dict(id='s2', short='그림 지시서', title='그림 지시서의 여섯 항목 — 주제 · 스타일 · 구도 · 조명 · 색 · 글자', concept='이미지 프롬프트 구성', en='image prompt components', tag='비교: “예쁜 포스터” vs 항목을 채운 지시서',
 scenes=[('실습', '초파리팀', '시아')], sim='포스터 지시서 조립기',
 situation='“예쁜 포스터 만들어 줘.” 그림 AI가 네 장을 줬는데, 네 장의 배경색 · 글자 · 구도가 다 다릅니다.',
 why=dict(problem='“예쁜”은 사람마다 기준이 달라, AI가 내용 · 스타일 · 용도를 모두 짐작합니다.', limit='짐작한 결과는 매번 달라서, 마음에 드는 시안이 나올 때까지 운에 맡기게 됩니다.', solution='교안의 원칙대로 항목을 채웁니다. 무엇을(주제) · 어떤 화풍으로(스타일) · 어디에 무엇을(구도) · 어떤 빛으로(조명) · 어떤 색으로(색) 그리고 그림에 넣을 글자는 따옴표(" ")로 감싸 짧게.', easy='사진관에서 “잘 찍어 주세요” 대신 “흰 배경, 정면, 상반신, 밝은 조명”이라고 말하는 것과 같습니다.'),
 talk=[('sia', 'explain', '아래 항목을 하나씩 켜 볼게요. 지시서가 길어질수록 “AI가 짐작할 자리”가 줄어듭니다.'),
       ('robo', 'chart', '항목을 다 켜면 무조건 100점이지?'),
       ('sia', 'think', '항목이 서로 부딪치면 오히려 떨어져요. 그건 다음 단계에서 볼게요.'),
       ('fly', 'arms', '그리고 글자는 꼭 따옴표 안에, 짧게. 길면 철자가 깨져.')],
 panel_title='직접 해 보기 — 교육 행사 포스터 지시서 조립 (예시)',
 panel='<div class="chipset" id="ip"></div><div class="promptbox" id="ipp" style="margin-top:8px"></div><div class="two" style="margin-top:8px"><canvas id="ipc" width="320" height="420" style="width:100%;max-width:320px;display:block;border:1px solid #d5dbe2;border-radius:10px;background:#fff" aria-label="지시서 항목에 따라 바뀌는 포스터 미리보기(설명용)"></canvas><div class="w-out" id="ipo"></div></div>',
 explain='<p>교안의 나쁜 예와 좋은 예: “예쁜 포스터 만들어줘”는 ① 모호한 형용사(“예쁜”의 기준이 주관적) ② 세부 정보 부재(내용 · 스타일 · 용도 누락) ③ 결과 예측 불가(무작위 생성)입니다. 좋은 예 “<b>AI WEEK 문구가 중앙에 있는 미니멀한 행사 포스터, 흰 배경, 산세리프 폰트, 네온 블루 포인트, 그리드 레이아웃, 상단 로고 공간 확보</b>”는 넣을 글자 · 스타일 · 구도를 모두 정했습니다.</p><p>스타일 낱말의 예(교안): 실사 느낌 “Photorealistic, Cinematic”, 3D 그래픽 “3D Render”, 깔끔한 아이콘 “Flat design, Vector art”, 예술 화풍 “Watercolor, Oil painting”, 색감 “Pastel, Neon, Monochrome”, 구도 “Wide angle, Close-up, Symmetrical”, 조명 “Soft lighting, Dramatic shadows”.</p><p>그림 속 글자 4원칙(교안): 문구는 짧고 굵게(대문자면 더 잘 읽힘) · 위치 힌트(“Top text”, “Bottom text”) · 배경과 글자의 대비 명시 · 글자 주변 여백(“Negative space”) 요청.</p>',
 interp='교육 안내 포스터라면 “행사명 · 날짜”만 그림 속 글자로 넣고, 장소 · 신청 방법 같은 긴 문장은 그림 밖(메일 본문, 게시판 글)에 적는 편이 오타가 없습니다.',
 limit='미리보기는 항목에 따라 모양이 바뀌는 설명용 그림입니다. 실제 그림 AI는 같은 지시서로도 매번 조금씩 다른 시안을 줍니다(챕터 1의 확률로 고르기).',
 quiz=[dict(q='그림 속에 넣을 문구를 지시서에 적는 교안의 방법은?', o=['문구를 길게 풀어 쓴다', '따옴표(" ")로 감싸 짧고 명료하게', '문구는 적지 않는다'], a=1, why='넣을 텍스트는 따옴표로 감싸 짧게 쓸수록 오타 없이 생성됩니다.'),
       dict(q='“예쁜 포스터 만들어줘”의 문제가 아닌 것은?', o=['모호한 형용사', '세부 정보 부재', '글자 수가 너무 많음'], a=2, why='교안이 짚은 문제는 모호한 형용사, 세부 정보 부재, 결과 예측 불가입니다.')]),
dict(id='s3', short='모순 · 부정', title='모순 피하기와 부정 프롬프트 — 부딪치는 말은 빼고, 원치 않는 것은 적는다', concept='모순 회피와 부정 프롬프트', en='consistency and negative prompts', tag='점검: 서로 부딪치는 낱말 찾기',
 scenes=[('쪽지시험', '초파리팀', 'X2')], sim='모순 낱말 찾기 + 부정 프롬프트',
 situation='“미니멀하면서 화려하고 복잡한, 잔잔한 하드록 분위기의 포스터.” 결과가 이도 저도 아닙니다. 어디가 문제일까요?',
 why=dict(problem='서로 반대되는 형용사가 함께 있으면 AI가 어느 쪽을 따를지 몰라 완성도가 떨어집니다.', limit='원하는 것만 적으면, 흐릿함 · 왜곡 · 잘린 글자처럼 원하지 않는 결과는 그대로 남을 수 있습니다.', solution='① 부딪치는 낱말 쌍을 찾아 하나만 남깁니다(교안: 모순 회피) ② 빼고 싶은 요소를 따로 적습니다(교안: 부정 프롬프트 — 예: 흐릿함, 왜곡, 낮은 품질).', easy='“조용하면서 시끄러운 식당 추천해 줘”라고 하면 아무도 제대로 추천하지 못하는 것과 같습니다.'),
 talk=[('x2', 'hint', '여섯 낱말 쌍 중 서로 부딪치는 쌍이 몇 개인지 세어 볼게요. 숫자로 확인해야 마음이 놓여요.'),
       ('robo', 'meh', '부딪치면 AI가 중간쯤으로 알아서 섞어 주지 않아?'),
       ('fly', 'clip', '섞는 게 아니라 흔들리는 거야. 네 장이 다 다른 쪽으로 가.'),
       ('doc', 'think', '그리고 “빼 달라”는 말은 따로 한 줄로 적으세요. 원하는 것과 섞으면 헷갈립니다.')],
 panel_title='직접 해 보기 — 부딪치는 낱말 쌍 찾기 (누를 때마다 괜찮음 ↔ 부딪침)',
 panel='<div id="cx"></div><div class="w-out" id="cxo"></div><h4 style="margin:12px 0 4px">빼고 싶은 요소 고르기 (부정 프롬프트)</h4><div class="chipset" id="ng"></div><div class="promptbox" id="ngp" style="margin-top:8px"></div>',
 explain='<p>교안의 이미지 기본 원칙 네 가지: ① 핵심 주제와 스타일 명확화 ② 텍스트 삽입 팁(따옴표, 짧게) ③ <b>모순 회피</b> — “미니멀하면서 복잡한”처럼 상충되는 형용사는 AI를 혼란스럽게 해 완성도가 떨어진다 ④ <b>부정 프롬프트</b> — 제외하고 싶은 요소(흐릿함, 왜곡, 낮은 품질)를 명시해 결과를 정제한다.</p><p>음악도 같습니다. 교안의 음악 가이드: “잔잔한”과 “하드록”처럼 서로 모순되는 키워드는 AI에게 혼란을 준다. 명확하고 일관된 분위기를 고르라.</p>',
 interp='팀에서 함께 쓰는 지시서를 검토할 때, 형용사만 형광펜으로 칠해 보세요. 반대말 쌍이 보이면 회의에서 어느 쪽인지 먼저 정합니다.',
 limit='도구에 따라 부정 프롬프트를 따로 적는 곳이 있고, 본문에 “~는 빼고”로 써야 하는 곳도 있습니다. 쓰는 도구의 입력 창을 확인하세요.',
 quiz=[dict(q='교안이 말하는 “모순 회피”의 예는?', o=['흰 배경 + 검은 글자', '미니멀하면서 복잡한', '산세리프 폰트 + 대문자'], a=1, why='상충되는 형용사 쌍은 AI를 혼란스럽게 해 완성도를 떨어뜨립니다.'),
       dict(q='부정 프롬프트에 적기 알맞은 것은?', o=['흐릿함, 왜곡, 낮은 품질', '행사명 “AI WEEK”', '네온 블루 포인트'], a=0, why='부정 프롬프트에는 결과에서 빼고 싶은 요소를 적습니다.')]),
dict(id='s4', short='슬라이드 지시서', title='슬라이드 지시서 — 장면 순서를 먼저 정하고, 블록으로 다듬기', concept='슬라이드 구조 프롬프트', en='presentation structure prompt', tag='교안 과제: 5~8장 · 다섯 장면',
 scenes=[('조별발표', '주판봇팀', '모아')], sim='발표 장면 순서 맞추기',
 situation='“AI 교육 결과 발표 자료 만들어 줘.” 슬라이드 12장이 나왔는데, 문제 정의 없이 도구 소개만 길고 마지막에 결론이 없습니다.',
 why=dict(problem='주제만 주면 AI가 장면 순서와 장수를 마음대로 정합니다.', limit='장수가 많아도 꼭 필요한 장면(문제 · 해결 · 결과 · 다음 계획)이 빠지면 발표가 설득력을 잃습니다.', solution='교안 과제의 필수 구성 다섯 장면을 순서대로 지시서에 적습니다. ① 표지 ② 문제 정의 ③ 해결 방법 ④ 결과물 제시 ⑤ 향후 계획 · 발전 방향. 장수(5~8장)와 분위기(전문적 · 감성적)도 함께 정합니다.', easy='여행 계획을 짤 때 “출발 → 숙소 → 일정 → 귀가”를 먼저 정하고 맛집을 채우는 것과 같습니다.'),
 talk=[('moa', 'report', '아래 다섯 장면 카드를 발표 순서대로 눌러 볼게요! 틀리면 다시 섞을 수 있어요.'),
       ('robo', 'coin', '장수는 많을수록 성의 있어 보이잖아! 20장 가자!'),
       ('fly', 'coffee', '교안 과제는 5~8장이야. 장수보다 다섯 장면이 다 있느냐가 먼저.'),
       ('asst', 'ledger', '초안이 나오면 블록을 끌어 옮기고, 표나 목록으로 바꾸는 건 그다음이에요.')],
 panel_title='직접 해 보기 — 발표 다섯 장면 순서 맞추기 + 지시서 만들기',
 panel='<div class="chipset" id="sl"></div><div id="slq" style="margin-top:8px"></div><div class="w-row"><button type="button" class="bt" id="slr">다시 섞기</button></div><div class="promptbox" id="slp" style="margin-top:8px"></div><div class="w-out" id="slo"></div>',
 explain='<p>교안의 슬라이드 4단계: ① 주제 입력(발표 주제나 간단한 개요) ② 초안 생성(AI가 내용을 분석해 이미지 · 레이아웃이 있는 초안) ③ 구조 조정(장수 조절, 전문적 · 감성적 등 분위기 설정) ④ 배포 · 공유(웹 링크로 바로 발표하거나 PDF · PPT로 내려받기).</p><p>초안을 고칠 때는 <b>블록</b> 단위로 다룹니다. 끌어서 옮기기 · 복제 · 삭제, 텍스트를 표 · 목록 · 강조 상자로 바꾸기, 다른 장으로 가는 링크 걸기(교안: 블록 레이아웃 관리). 기본 테마 그대로 두면 폰트 · 색 · 대비가 평범해지니, 주제에 맞는 포인트 색과 글자 크기 체계를 정합니다(교안: Before vs After).</p>',
 interp='보고 자료가 자주 같은 순서라면(현황 → 문제 → 대책 → 일정), 그 순서를 팀 지시서 첫 줄에 고정해 두세요. 누가 만들어도 같은 뼈대가 나옵니다.',
 limit='AI가 만든 슬라이드의 숫자 · 그래프는 원자료와 다시 맞춰 봐야 합니다. 그럴듯한 그래프가 근거 없이 들어가는 경우가 있습니다.',
 quiz=[dict(q='교안 과제가 요구하는 발표 자료의 필수 장면이 아닌 것은?', o=['문제 정의', '해결 방법', '도구 가격표'], a=2, why='필수 구성은 표지 · 문제 정의 · 해결 방법 · 결과물 제시 · 향후 계획입니다.'),
       dict(q='초안을 받은 뒤 텍스트를 표나 목록으로 바꾸는 작업은 어느 단계?', o=['주제 입력', '블록 편집(구조 조정)', '배포 · 공유'], a=1, why='블록 유형 전환은 초안을 다듬는 편집 단계에서 합니다.')]),
dict(id='s5', short='음악 · 다듬기', title='음악 지시서와 다듬기 4단계 — 분위기 · 장르 · 악기 · 빠르기, 그리고 사용 범위 확인', concept='음악 프롬프트와 반복 개선', en='music prompt and iterative refinement', tag='교안: Mood · Genre · Structure · Select',
 scenes=[('실습', '주판봇팀', 'X3'), ('토론', '두 팀', '')], sim='배경음악 지시서 + 다듬기 4단계',
 situation='교육 쉬는 시간에 틀 30초짜리 배경음악이 필요합니다. “좋은 음악 만들어 줘”라고 했더니 가사가 있는 신나는 댄스곡이 나왔습니다.',
 why=dict(problem='분위기 · 장르 · 악기 · 빠르기를 정하지 않으면 AI가 아무 곡이나 고릅니다.', limit='마음에 드는 곡이 나와도, 무료 · 유료 계획에 따라 회사 행사에 써도 되는지가 다릅니다.', solution='교안의 4단계로 지시합니다. ① 분위기(차분한 · 밝은) ② 장르와 주요 악기(어쿠스틱 기타 아르페지오처럼 주법까지) ③ 빠르기와 구조(BPM 90~100, 보컬 유무) ④ 두 곡을 비교해 고르기. 그리고 쓰기 전에 사용 범위(라이선스)를 확인합니다.', easy='카페 사장님이 “잔잔하고, 피아노 위주에, 말소리 안 묻히게 느린 곡”이라고 매장 음악을 고르는 것과 같습니다.'),
 talk=[('x3', 'hint', '버튼부터 눌러 볼게요! 분위기는… 차분한, 악기는 피아노!'),
       ('robo', 'happy', '하드록이랑 잔잔한 거 둘 다 켜면 더 풍성하지 않을까?'),
       ('fly', 'arms', '단계 3에서 봤잖아. 부딪치는 분위기는 한쪽만.'),
       ('sia', 'firm', '그리고 회사 행사에 쓰기 전에 사용 범위 확인 단계를 꼭 지나야 해요.'),
       ('doc', 'judge', '좋습니다. 마지막 4단계는 그림 · 슬라이드 · 음악 모두 같은 순서예요.')],
 panel_title='직접 해 보기 — 쉬는 시간 배경음악 지시서 (예시) + 다듬기 4단계',
 panel='<div id="mu"></div><div class="promptbox" id="mup" style="margin-top:8px"></div><div class="w-out" id="muo"></div><h4 style="margin:12px 0 4px">다듬기 4단계 — 순서대로 누르기</h4><div class="chipset" id="rf"></div><div class="w-out" id="rfo"></div>',
 explain='<p>교안의 음악 지시 4단계: ① 분위기 및 감정(Uplifting, Calm 등) ② 장르 및 악기(K-Pop, Jazz, Piano, Synthesizer) ③ 길이 및 구조(빠른 템포, 강한 베이스, 여성 보컬) ④ 생성된 두 트랙을 비교해 최적의 결과물 선택. 최적화 가이드: 상충하는 스타일 피하기 · 원하는 분위기의 곡 스타일을 1~2개 언급 · 악기 주법을 구체적으로(“Guitar” 대신 “Acoustic Guitar Arpeggio”) · BPM 범위 제시(90~100).</p><p>두 가지 만들기 방식(교안): <b>단순 모드</b>는 분위기 · 장르 · 빠르기만 문장으로(빠른 아이디어 스케치), <b>커스텀 모드</b>는 직접 쓴 가사와 구조 표시([Verse] · [Chorus])로 메시지를 정확히 담을 때 씁니다.</p><p>다듬기 4단계는 그림에서도 같습니다(교안): <b>고르기</b>(마음에 드는 시안으로 비슷한 대안 만들기) → <b>고치기</b>(리믹스로 색 · 조명 · 구도 조정) → <b>키우기</b>(업스케일로 해상도 높이기) → <b>내보내기</b>(내려받기 · 라이브러리 저장). 음악은 고르기 → 파일 형식(MP3 · WAV · MP4) → 발표 자료 · 영상에 넣기 → <b>사용 범위 확인</b>입니다.</p>',
 interp='교육용 콘텐츠를 만들 때는 “지시서 원문 + 결과 파일 + 사용 범위 확인 날짜”를 한 폴더에 함께 보관하세요. 교안 과제도 결과물과 프롬프트 원문을 함께 제출합니다.',
 limit='생성 음악 · 그림의 상업적 이용 범위는 서비스와 계획(무료 · 유료)에 따라 다르고 바뀔 수 있습니다. 사용 시점에 서비스 약관을 직접 확인하세요.',
 check=dict(title='스스로 점검', items=['만들 결과물(그림 · 슬라이드 · 음악)에 맞는 항목을 지시서에 채웠나요?', '서로 부딪치는 형용사 쌍이 없나요?', '빼고 싶은 요소를 따로 적었나요?', '쓰기 전에 사용 범위(라이선스)를 확인했나요?'], ask='이 그림(또는 음악) 지시서에서 서로 부딪치는 낱말과 빠진 항목(주제 · 스타일 · 구도 · 조명 · 색 · 글자, 또는 분위기 · 장르 · 악기 · 빠르기)을 찾아 고친 지시서를 써 줘.'),
 quiz=[dict(q='교안이 권하는 악기 지시 방법은?', o=['“Guitar”처럼 짧게', '“Acoustic Guitar Arpeggio”처럼 주법까지', '악기는 적지 않는다'], a=1, why='악기 주법을 구체적으로 묘사하면 디테일이 살아납니다.'),
       dict(q='만든 음악을 회사 교육 행사에 쓰기 전 반드시 할 일은?', o=['BPM을 올린다', '사용 중인 계획의 상업적 이용 범위를 확인한다', '두 곡을 이어 붙인다'], a=1, why='교안의 마지막 단계는 라이선스 준수 — 플랜별 이용 범위를 확인하는 것입니다.')]),
],
duel=dict(q='교육 행사 포스터, 한 줄 지시로 여러 번 뽑기냐 항목을 채운 지시서로 다듬기냐?', intro='같은 포스터를 두 방식으로 만들 때, 원하는 결과와 맞는 정도(100점 만점)를 비교합니다. 단계 2에서 켠 항목 수와 단계 3에서 찾은 부딪치는 쌍을 그대로 씁니다.',
 fly_pick='항목을 채운 지시서 + 부딪치는 말 빼기', fly_line='짐작할 자리를 줄이면 몇 번 만에 끝나.', robo_pick='“예쁜 포스터”로 열 번 뽑기', robo_line='열 번 뽑으면 하나는 걸리겠지!',
 metric='원하는 결과와 맞는 정도(점)', step=2,
 run='var n=window.IPN?window.IPN():0,c=window.CXN?window.CXN():0;var fly=Math.min(95,30+n*10+c*4),robo=38;return {fly:fly,robo:robo,flyTxt:fly+"점",roboTxt:robo+"점"};',
 announce='return "항목 지시서 "+r.fly+"점, 열 번 뽑기 "+r.robo+"점(설명용 값).";',
 verdict='return res==="F"?"초파리팀 승. 항목을 채우고 부딪치는 말을 빼면 몇 번 만에 원하는 시안에 닿습니다.":res==="D"?"무승부. 단계 2에서 항목을 더 켜 보세요.":"주판봇팀 승. 단계 2에서 항목을 거의 켜지 않았네요. 돌아가 켜 보세요.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 도구 지도</td><td>그림 · 슬라이드 · 음악, 결과물 모양에 맞는 도구</td><td>분기 홍보물 목록을 세 갈래로 나누기</td></tr>'
 '<tr><td>2 그림 지시서</td><td>주제 · 스타일 · 구도 · 조명 · 색 · 글자(따옴표)</td><td>행사명 · 날짜만 그림 속 글자로</td></tr>'
 '<tr><td>3 모순 · 부정</td><td>부딪치는 말은 하나만, 빼고 싶은 것은 따로</td><td>형용사에 형광펜 칠하기</td></tr>'
 '<tr><td>4 슬라이드 지시서</td><td>표지 · 문제 · 해결 · 결과 · 다음 계획, 5~8장</td><td>팀 보고 순서를 첫 줄에 고정</td></tr>'
 '<tr><td>5 음악 · 다듬기</td><td>분위기 · 장르 · 악기 · 빠르기 → 고르기 · 고치기 · 키우기 · 내보내기</td><td>지시서 원문 + 파일 + 사용 범위 확인을 한 폴더에</td></tr></tbody></table></div>'
 '<p class="recap"><b>오해를 뒤집는 한 문장 —</b> 좋은 그림 · 슬라이드 · 음악은 많이 뽑아서가 아니라, 결과물 모양에 맞는 항목을 채운 지시서에서 나옵니다.</p>',
outro=[('doc', 'verdict', '오늘의 지시서 세 장(그림 · 슬라이드 · 음악)은 도구 실습 단계에서 그대로 다시 씁니다.'),
       ('robo', 'blush', '열 번 뽑기가 질 줄은 몰랐어…'),
       ('fly', 'coffee', '열 번 뽑는 시간에 항목 여섯 개를 채우는 게 빨라.'),
       ('sia', 'proud', '저는 따옴표 안에 글자 넣는 걸 기억할게요.'),
       ('moa', 'cheer', '발표 다섯 장면, 행사 끝나고 결과 보고에도 그대로 쓸래요!'),
       ('asst', 'proud', '숫자 정리: 갈래 3개, 그림 항목 6개, 발표 장면 5개, 다듬기 4단계!'),
       ('x1', 'hint', '다음엔 더 어려운 기법이죠?'), ('x2', 'hint', '부딪치는 쌍, 제가 세어 둔 거 맞았죠.'), ('x3', 'hint', '배경음악 버튼 또 눌러 봐도 돼요?')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch05_prompt_advanced.html">챕터 5 고급 프롬프트 엔지니어링 기법</a>에서 단계적 사고 · 예시 주기 · 자기 검토 같은 고급 기법을 봅니다.</p>',
gloss={'부정 프롬프트': ('부정 프롬프트', '용어', '결과에서 빼고 싶은 요소(흐릿함 · 왜곡 · 낮은 품질 등)를 적는 지시.', 'negative-prompt', 's3'),
       '리믹스': ('리믹스', '용어', '마음에 드는 결과를 바탕으로 지시서나 스타일 일부만 바꿔 다시 만드는 기능.', 'remix', 's5'),
       '업스케일': ('업스케일', '용어', '그림의 해상도를 높이고 질감을 선명하게 보강하는 작업.', 'upscale', 's5'),
       '타이포그래피': ('타이포그래피', '용어', '글자의 모양 · 배치 · 크기로 전달력을 높이는 디자인. 교안은 그림 속 글자 표현을 이렇게 부른다.', 'typography', 's2')},
facts=[('F1', '세 도구의 갈래: 그림(Visual) · 슬라이드(Structure) · 음악(Auditory)', '문헌 사실', 'p4', 's1', 'Comparison & Strategy'),
       ('F2', '이미지 지시 원칙: 주제 · 스타일 명확화, 텍스트는 따옴표로 짧게, 모순 회피, 부정 프롬프트', '문헌 사실', 'p4', 's2', 'Basic Principles for Prompting'),
       ('F3', '발표 자료 과제의 필수 구성: 표지 · 문제 정의 · 해결 방법 · 결과물 · 향후 계획(5~8장)', '문헌 사실', 'p4', 's4', 'Slide Creation Challenge'),
       ('F4', '음악 지시 4단계: 분위기 · 장르와 악기 · 길이와 구조 · 두 트랙 비교 선택', '문헌 사실', 'p4', 's5', 'AI에게 원하는 곡을 지시하는 4단계'),
       ('F5', '생성 음악은 플랜에 따른 상업적 이용 범위를 사전에 확인해야 한다', '문헌 사실', 'p4', 's5', '라이선스 및 저작권 확인'),
       ('F6', '대항전의 점수는 설명용 값이다', '문헌 사실', 'p4', 's2', '')],
refs=[dict(id='p4', title='사전교육 4차 교안 「다양한 생성형 AI 도구 및 프롬프트를 활용한 강의 콘텐트(이미지, 강의 슬라이드, 배경음악) 만들기」(MODULE 02-01)', by='안상선')],
models=['포스터 미리보기는 지시서 항목에 따라 모양이 바뀌는 설명용 그림이며 실제 그림 AI의 결과가 아닙니다.', '지시서 예시와 출력은 예시이며 실제 실행 기록이 아닙니다.', '대항전 점수는 설명용 값입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
/* 단계 1 */
var TL=['그림','슬라이드','음악','글 AI 먼저'];
var MP=[['교육 행사 포스터 (“AI WEEK” 글자 포함)',0],['교육 결과 보고 발표 자료 6장',1],['쉬는 시간 30초 배경음악',2],['회의록 3쪽을 5줄로 요약',3],['팀 로고 시안 네 가지',0],['신입 안내 영상의 테마 음악',2]],mv=MP.map(function(){return null;});
function mp(){var ok=0;$('#map6').innerHTML=MP.map(function(p,i){return '<div class="w-row" style="flex-wrap:wrap"><span style="flex:1 1 220px">'+p[0]+'</span><span class="chipset">'+TL.map(function(n,j){var on=mv[i]===j;return '<button type="button" class="bt'+(on?(j===p[1]?' good':' badc'):'')+'" data-i="'+i+'" data-j="'+j+'" aria-pressed="'+on+'">'+n+'</button>';}).join('')+'</span></div>';}).join('');
 mv.forEach(function(v,i){if(v===MP[i][1])ok++;});$('#map6o').innerHTML='맞힘 <b class="big">'+ok+'/6</b>'+(ok===6?' — 요약 글은 글 AI가 먼저 만들고, 슬라이드 도구는 그 글에 모양을 입힙니다.':'');
 $$('#map6 .bt').forEach(function(b){b.onclick=function(){mv[+b.dataset.i]=+b.dataset.j;mp();};});}
mp();
/* 단계 2 */
var IP=[['주제','교육 행사 포스터, 가운데에 “AI WEEK”'],['스타일','미니멀 플랫 디자인, 산세리프 폰트'],['구도','그리드 레이아웃, 상단에 로고 자리 비우기'],['조명','부드러운 조명'],['색','흰 배경, 네온 블루 포인트 두 색'],['글자','그림 속 글자는 “AI WEEK” 와 “2026.07.01” 만, 대문자, 주변 여백']],ion=[false,false,false,false,false,false];
$('#ip').innerHTML=IP.map(function(s,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="false">'+s[0]+'</button>';}).join('');
function ipdraw(){var c=$('#ipc'),g=c.getContext('2d'),W=c.width,H=c.height,on=function(i){return ion[i];};
 g.clearRect(0,0,W,H);var bg=on(4)?'#ffffff':'#f3d9e9',ac=on(4)?'#1e9bff':'#e28b2d';g.fillStyle=bg;g.fillRect(0,0,W,H);
 if(!on(4)){g.fillStyle='#9fd18b';g.beginPath();g.arc(70,90,60,0,7);g.fill();g.fillStyle='#b48be0';g.fillRect(200,260,110,140);}
 if(on(2)){g.strokeStyle='#e3e8ee';g.lineWidth=1;for(var x=40;x<W;x+=40){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke();}g.strokeStyle='#9aa7b4';g.setLineDash([5,4]);g.strokeRect(20,16,W-40,46);g.setLineDash([]);g.fillStyle='#9aa7b4';g.font='12px sans-serif';g.fillText('로고 자리',W/2-26,44);}
 if(on(3)){var gr=g.createRadialGradient(W/2,H/2,20,W/2,H/2,260);gr.addColorStop(0,'rgba(255,255,255,.0)');gr.addColorStop(1,'rgba(0,0,0,.06)');g.fillStyle=gr;g.fillRect(0,0,W,H);}
 var ty=on(2)?H/2:H*.38+(on(0)?0:60),tx=on(2)?W/2:W*.42;g.textAlign='center';
 if(on(0)){g.fillStyle=ac;g.font=(on(1)?'bold ':'italic ')+(on(5)?'54px ':'40px ')+(on(1)?'sans-serif':'serif');g.fillText(on(5)?'AI WEEK':'Al WEFK',tx,ty);
  g.font=(on(5)?'bold 22px ':'16px ')+'sans-serif';g.fillStyle='#16212b';g.fillText(on(5)?'2026.07.01':'2O26.O7.O1 행사 안내 참석 신청은…',tx,ty+40);}
 else{g.fillStyle='#5b6874';g.font='16px sans-serif';g.fillText('(무엇을 그릴지 모름)',W/2,H/2);}
 if(on(1)){g.fillStyle=ac;g.fillRect(on(2)?W/2-60:40,ty+62,120,6);}
 g.textAlign='left';}
function ip(){var n=0,t=[];IP.forEach(function(s,i){if(ion[i]){n++;t.push(s[1]);}});
 $('#ipp').textContent=n?t.join(', '):'예쁜 포스터 만들어 줘.';
 var miss=IP.filter(function(s,i){return !ion[i];}).map(function(s){return s[0];});
 $('#ipo').innerHTML='<span class="tag">설명용 미리보기</span><br>채운 항목 <b class="big">'+n+'/6</b><br>'+(miss.length?'AI가 짐작할 자리: '+miss.join(', '):'AI가 짐작할 자리가 없습니다.')+(ion[0]&&!ion[5]?'<br>글자 항목이 없어 철자가 깨졌습니다(AI WEFK).':'');
 $$('#ip .bt').forEach(function(b,i){b.setAttribute('aria-pressed',ion[i]);b.classList.toggle('good',ion[i]);});ipdraw();}
window.IPN=function(){return ion.filter(Boolean).length;};
$$('#ip .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;ion[i]=!ion[i];ip();};});ip();
/* 단계 3 */
var CX=[['미니멀한','복잡한',1],['흰 배경','네온 블루 포인트',0],['잔잔한','하드록',1],['산세리프 폰트','대문자',0],['밝은 파스텔','어두운 모노톤',1],['부드러운 조명','그리드 레이아웃',0]],cs=CX.map(function(){return 0;});
function cx(){var ok=0;$('#cx').innerHTML=CX.map(function(c,i){var st=cs[i],good=st===0?null:(st===2)===(c[2]===1);if(good)ok++;return '<div class="w-row"><span style="flex:1">“'+c[0]+'” + “'+c[1]+'”</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st===0?'판정하기':st===1?'괜찮음':'부딪침')+'</button></div>';}).join('');
 $('#cxo').innerHTML='맞게 판정 <b class="big">'+ok+'/6</b>'+(ok===6?' — 부딪치는 쌍은 셋: 미니멀↔복잡, 잔잔↔하드록, 파스텔↔모노톤. 각각 하나만 남깁니다.':'');
 $$('#cx .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;cs[i]=cs[i]===1?2:1;cx();};});}
window.CXN=function(){var k=0;cs.forEach(function(v,i){if(v===2&&CX[i][2]===1)k++;});return k;};
cx();
var NG=['흐릿함','왜곡된 글자','낮은 품질','잘린 로고','과한 장식'],non=[false,false,false,false,false];
$('#ng').innerHTML=NG.map(function(s,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="false">'+s+'</button>';}).join('');
function ng(){var t=NG.filter(function(s,i){return non[i];});$('#ngp').textContent=t.length?'빼 줘(부정 프롬프트): '+t.join(', '):'빼 줘(부정 프롬프트): (아직 없음)';$$('#ng .bt').forEach(function(b,i){b.setAttribute('aria-pressed',non[i]);b.classList.toggle('good',non[i]);});}
$$('#ng .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;non[i]=!non[i];ng();};});ng();
/* 단계 4 */
var SL=['표지','문제 정의','해결 방법','결과물 제시','향후 계획'],ord=[],sh=[];
function shuf(){sh=SL.map(function(s,i){return i;});for(var i=sh.length-1;i>0;i--){var j=(i*7+3)%(i+1),t=sh[i];sh[i]=sh[j];sh[j]=t;}ord=[];sl();}
function sl(){$('#sl').innerHTML=sh.map(function(k){var used=ord.indexOf(k)>=0;return '<button type="button" class="bt'+(used?' good':'')+'" data-k="'+k+'"'+(used?' disabled':'')+'>'+SL[k]+'</button>';}).join('');
 var right=ord.every(function(k,i){return k===i;});
 $('#slq').innerHTML=ord.length?'<div class="fishrow">'+ord.map(function(k,i){return '<span class="'+(k===i?'ok':'no')+'">'+(i+1)+'장 '+SL[k]+'</span>';}).join(' ')+'</div>':'<span style="color:#5b6874">위 카드를 발표 순서대로 누르세요.</span>';
 if(ord.length===5&&right){$('#slp').textContent='#GOAL 사내 AI 교육 결과 보고 발표 자료\n#OUTPUT 6장, 전문적 분위기, 회사 포인트 색 1개\n1장 표지 / 2장 문제 정의 / 3~4장 해결 방법 / 5장 결과물 제시 / 6장 향후 계획 · 발전 방향\n장마다 핵심 3줄, 숫자는 [확인필요]로 표시';$('#slo').innerHTML='순서 <b class="big">5/5</b> — 이 지시서를 슬라이드 도구에 넣으면 다섯 장면이 빠짐없이 나옵니다.';}
 else{$('#slp').textContent='AI 교육 결과 발표 자료 만들어 줘.';$('#slo').innerHTML='맞게 놓은 장면 <b class="big">'+ord.filter(function(k,i){return k===i;}).length+'/5</b>'+(ord.length===5&&!right?' — 순서가 다릅니다. “다시 섞기”로 다시 해 보세요.':'');}
 $$('#sl .bt').forEach(function(b){b.onclick=function(){if(ord.length<5){ord.push(+b.dataset.k);sl();}};});}
$('#slr').onclick=shuf;shuf();
/* 단계 5 */
var MU=[['분위기',['차분한','밝은','신나는','잔잔한 + 하드록']],['장르 · 악기',['어쿠스틱 기타 아르페지오','피아노 솔로','강한 신시사이저']],['빠르기',['BPM 70~80','BPM 90~100','BPM 140']],['보컬',['연주곡(보컬 없음)','여성 보컬']]],mus=[null,null,null,null];
function mu(){$('#mu').innerHTML=MU.map(function(g,i){return '<div class="w-row" style="flex-wrap:wrap"><span class="sl" style="min-width:90px">'+g[0]+'</span><span class="chipset">'+g[1].map(function(o,j){var on=mus[i]===j;return '<button type="button" class="bt'+(on?' good':'')+'" data-i="'+i+'" data-j="'+j+'" aria-pressed="'+on+'">'+o+'</button>';}).join('')+'</span></div>';}).join('');
 var t=[],n=0;MU.forEach(function(g,i){if(mus[i]!==null){n++;t.push(g[1][mus[i]]);}});
 $('#mup').textContent=n?'교육 쉬는 시간 30초 배경음악, '+t.join(', '):'좋은 음악 만들어 줘.';
 var warn=[];if(mus[0]===3)warn.push('분위기가 서로 부딪칩니다(잔잔한 + 하드록)');if(mus[3]===1)warn.push('쉬는 시간 대화를 덮을 수 있습니다(보컬)');if(mus[2]===2)warn.push('쉬는 시간치고 빠릅니다');
 $('#muo').innerHTML='채운 항목 <b class="big">'+n+'/4</b>'+(warn.length?' · ⚠ '+warn.join(' · '):(n===4?' — 쉬는 시간에 맞는 지시서입니다.':''));
 $$('#mu .bt').forEach(function(b){b.onclick=function(){mus[+b.dataset.i]=+b.dataset.j;mu();};});}
mu();
var RF=['고르기 — 두 결과 비교','고치기 — 리믹스로 일부 조정','키우기 — 해상도 · 파일 형식','내보내기 — 사용 범위 확인 후 저장'],rk=0;
function rf(){$('#rf').innerHTML=RF.map(function(s,i){return '<button type="button" class="bt'+(i<rk?' good':'')+'" data-i="'+i+'">'+(i+1)+'. '+s+'</button>';}).join('');
 $('#rfo').innerHTML='진행 <b class="big">'+rk+'/4</b>'+(rk===4?' — 그림 · 슬라이드 · 음악 모두 이 순서로 다듬습니다.':'');
 $$('#rf .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;if(i===rk){rk++;}else if(i>rk){$('#rfo').innerHTML='순서가 아닙니다. '+(rk+1)+'단계 “'+RF[rk]+'”부터.';return;}rf();};});}
rf();
'''
)
