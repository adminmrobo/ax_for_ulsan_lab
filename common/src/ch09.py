# 챕터 9 · 이미지 생성 AI 이해 및 실습 — 9회차 실습(원샷 이미지 프롬프트: 오렌지 · 바나나 캐릭터) + 사전교육 4차 교안의 이미지 지시 원칙
PAGE = dict(
num='09', slug='image_ai', short='이미지 생성', scene='slot',
title='이미지 생성 AI 이해 및 실습', title_en='Image generation AI', subtitle='잘 된 그림 지시서 하나를 뜯어보고, 뼈대는 두고 주제만 바꿔 쓴다',
kicker='챕터 9 · 도구 실습 · 실습',
question='“오렌지 캐릭터를 만든 지시서에서 ‘오렌지’만 ‘안전모 쓴 볼트’로 바꾸면, 우리 공장 마스코트가 나올까?”',
desc='공통과정 챕터 9 해설 — 그림 AI가 흐린 점들에서 그림을 조금씩 드러내는 원리, 실습의 원샷 지시서(오렌지 캐릭터)를 여덟 부분으로 뜯어보기, 뼈대는 두고 주제만 바꿔 새 그림 만들기, 네 시안 고르기와 한 번에 하나만 바꾸는 리믹스, 업무에 쓰기 전 권리 · 오해 점검.',
cover_alt='흰 바닥의 3D 작업대. 도구 실습 단계 챕터 9 장면으로 액자 네 개와 물감 통이 놓여 있다.',
hud='<b>챕터 9</b> · 이미지 생성 — 끌어서 둘러보기',
intro='<p>챕터 4에서 그림 지시서의 여섯 항목(주제 · 스타일 · 구도 · 조명 · 색 · 글자)을 익혔습니다. 9회차 실습은 한 걸음 더 갑니다. <b>잘 만들어진 지시서 하나(원샷)</b>를 받아 뜯어보고, 그 뼈대에 내 주제를 넣어 새 그림을 만듭니다. 실습의 예는 사람처럼 서서 말하는 <b>오렌지 캐릭터</b>와 <b>바나나 캐릭터</b>입니다.</p>',
kpis=[('8부분', '원샷 지시서 뜯어보기'), ('1개', '바꾸는 것은 주제뿐(뼈대는 그대로)'), ('4시안', '고르기 기준표로 비교'), ('4점검', '권리 · 로고 · 사람 · 사실 오해')],
hero_talk=[('doc', 'front', '오늘은 남이 잘 만든 지시서를 해부합니다. 뼈대를 알면 주제만 바꿔 몇 번이고 다시 씁니다.'),
           ('robo', 'wow', '그림 AI는 그냥 “귀여운 오렌지”라고 해도 잘 그리던데!'),
           ('fly', 'magnify', '잘 그리긴 하지. 그런데 다음에 똑같은 느낌으로 바나나를 그려 달라면? 뼈대가 없으면 못 맞춰.')],
first3=('잘 된 그림 지시서를 주제 · 질감 · 조명 · 동작 · 세부 · 배경 · 글자 · 스타일 꼬리표 여덟 부분으로 나눠 보고, 주제만 바꿔 다시 씁니다.',
        '뼈대가 같으면 여러 장의 그림이 같은 느낌(시리즈)으로 나옵니다. 교육 자료 · 홍보물에 통일감이 생깁니다.',
        '사내 교육 자료의 마스코트, 안전 수칙 포스터, 행사 배너를 시리즈로 만들고, 쓰기 전에 권리와 오해 소지를 점검합니다.'),
abbr=[('Diffusion', '확산 모델 — 흐린 점(잡음)에서 시작해 그림을 조금씩 드러내는 방식'), ('One-shot', '원샷 — 잘 된 예시 하나를 보여 주고 따라 하게 하기(챕터 5)'), ('Hyper-realistic', '실사보다 더 실사 같은 표현을 뜻하는 스타일 꼬리표')],
recap='챕터 4에서 그림 지시서의 여섯 항목과 다듬기 4단계(고르기 · 고치기 · 키우기 · 내보내기)를, 챕터 5에서 원샷 패턴을 봤습니다. 오늘은 둘을 합칩니다.',
crew={'asst': '단계 1 발표', 'x1': '단계 1 질문', 'sia': '단계 2 발표', 'moa': '단계 3 발표', 'x2': '단계 4 점수 확인', 'x3': '단계 5 먼저 눌러 보기'},
why=[('한 장보다 시리즈', '교육 자료 · 포스터는 여러 장이 같은 느낌이어야 합니다. 뼈대가 있으면 맞출 수 있습니다.'),
     ('남의 좋은 지시서가 교과서', '잘 된 지시서를 뜯어보면 어떤 낱말이 어떤 효과를 내는지 빨리 배웁니다.'),
     ('그림은 오해를 부른다', '실사처럼 보이는 그림은 사실로 오해받기 쉽고, 로고 · 사람 얼굴은 권리 문제가 생깁니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 4(그림 지시서 항목) + 챕터 5(원샷) → <b>챕터 9(뜯어보고 바꿔 쓰기)</b> → 챕터 11(발표 자료에 넣기) → 챕터 12(도구 잇기) → 챕터 14(저작권 · 윤리)</p>',
why_say=('moa', 'sparkle', '우리 공장 안전 마스코트를 만들 수 있다니, 안전 교육 자료가 확 달라지겠어요!'),
steps=[
dict(id='s1', short='원리', title='그림 AI는 어떻게 그리나 — 흐린 점에서 조금씩 드러내기', concept='확산 기반 이미지 생성', en='diffusion image generation', tag='원리: 잡음 → 그림, 단계마다 조금씩',
 scenes=[('조별발표', '주판봇팀', '하루'), ('질문', '초파리팀', 'X1')], sim='잡음 걷어 내기 단계 슬라이더',
 situation='같은 지시서로 “생성”을 두 번 눌렀더니 비슷하지만 다른 그림 두 장이 나왔습니다. 그림 AI는 어디서부터 그림을 시작하길래 매번 다를까요?',
 why=dict(problem='그림 AI가 붓으로 한 번에 그린다고 생각하면, 같은 지시서에서 다른 그림이 나오는 이유를 이해하기 어렵습니다.', limit='원리를 모르면 결과가 마음에 안 들 때 무엇을 고쳐야 할지 감이 오지 않습니다.', solution='많이 쓰이는 방식(확산)은 <b>무작위 흐린 점(잡음)</b>에서 시작해, 지시서의 뜻에 맞는 방향으로 잡음을 조금씩 걷어 내며 그림을 드러냅니다. 시작하는 잡음이 매번 달라서 결과도 매번 조금씩 다릅니다.', easy='김 서린 유리창을 닦아 낼 때, 어디부터 닦느냐에 따라 같은 풍경도 조금 다르게 드러나는 것과 같습니다.'),
 talk=[('asst', 'board', '슬라이더를 오른쪽으로 밀면 잡음이 단계마다 걷히면서 그림이 드러나요. 맨 처음은 그냥 점들이에요.'),
       ('x1', 'hint', '“다시 섞기”를 누르면 왜 그림이 조금 달라져요?'),
       ('robo', 'chart', '단계를 1,000번으로 늘리면 무조건 더 좋아지겠지!'),
       ('fly', 'point', '어느 정도부터는 거의 안 바뀌어. 결과를 바꾸는 건 단계 수보다 지시서야.')],
 panel_title='직접 해 보기 — 잡음을 걷어 내며 그림이 드러나는 과정 (설명용 그림)',
 panel='<canvas id="df" width="320" height="240" style="width:100%;max-width:420px;display:block;border:1px solid #d5dbe2;border-radius:10px" aria-label="잡음에서 오렌지 그림이 드러나는 설명용 그림"></canvas><div class="w-row"><span class="sl">단계</span><input type="range" id="dfs" min="0" max="10" step="1" value="0"><b id="dfv">0</b>/10</div><div class="w-row"><button type="button" class="bt" id="dfr">시작 잡음 다시 섞기</button></div><div class="w-out" id="dfo"></div>',
 explain='<p>확산 방식의 큰 흐름: ① 무작위 잡음 그림에서 시작 ② 지시서를 숫자로 바꿔(챕터 2의 임베딩) “이 뜻에 가까운 그림”의 방향을 정함 ③ 정해진 횟수만큼 잡음을 조금씩 걷어 냄 ④ 마지막에 또렷한 그림. 시작 잡음(무작위 씨앗)이 다르면 같은 지시서라도 그림이 조금씩 다릅니다. 챕터 1의 “확률로 고르기”와 같은 성질입니다.</p><p>그래서 그림 도구는 보통 한 번에 여러 시안(예: 네 장)을 보여 주고, 사람이 고르게 합니다(단계 4).</p>',
 interp='같은 지시서로 시안이 마음에 안 들면 “다시 생성”을 몇 번 해 보고, 그래도 안 되면 지시서를 고치세요. 운(시작 잡음)의 문제인지 지시서의 문제인지 가리는 순서입니다.',
 limit='이 그림은 원리를 보여 주는 설명용입니다. 실제 그림 AI는 수천만 개의 숫자로 된 공간에서 이 과정을 하며, 서비스마다 방식이 조금씩 다릅니다.',
 quiz=[dict(q='같은 지시서로 그림을 다시 만들면 조금 다른 그림이 나오는 이유는?', o=['AI가 지시서를 잊어서', '시작하는 잡음(무작위 씨앗)이 매번 달라서', '인터넷 속도 때문에'], a=1, why='확산 방식은 무작위 잡음에서 시작하므로 매번 조금씩 다른 결과가 나옵니다.'),
       dict(q='시안이 계속 마음에 안 들 때 먼저 할 일은?', o=['단계 수만 늘린다', '몇 번 다시 생성해 보고, 그래도 안 되면 지시서를 고친다', '도구를 바로 바꾼다'], a=1, why='운의 문제인지 지시서의 문제인지 먼저 가립니다.')]),
dict(id='s2', short='원샷 해부', title='원샷 지시서 해부 — 오렌지 캐릭터의 여덟 부분', concept='이미지 프롬프트 구조 분석', en='anatomy of an image prompt', tag='실습 자료: 원샷 프롬프트(오렌지)',
 scenes=[('실습', '초파리팀', '시아')], sim='문장 조각 → 부분 이름 붙이기',
 situation='실습에서 받은 오렌지 캐릭터 지시서는 영어 여섯 문장과 꼬리표 다섯 개입니다. 어느 문장이 무슨 역할을 하는지 알면, 다른 주제에도 쓸 수 있습니다.',
 why=dict(problem='긴 영어 지시서를 통째로 복사해 쓰면, 어디를 바꿔야 할지 몰라 엉뚱한 곳을 고치게 됩니다.', limit='챕터 4의 여섯 항목만으로는 질감 · 동작 · 세부처럼 캐릭터 그림에 중요한 부분이 따로 보이지 않습니다.', solution='문장마다 부분 이름을 붙입니다. ① 주제와 첫인상 ② 질감 · 재질 ③ 조명 ④ 자세 · 동작 ⑤ 얼굴 · 세부 ⑥ 배경 ⑦ 그림 속 글자 ⑧ 스타일 꼬리표. 각 부분이 그림의 어느 곳을 정하는지 보입니다.', easy='맛있는 요리의 레시피를 “재료 · 손질 · 불 세기 · 양념 · 담기”로 나눠 적으면, 재료만 바꿔 다른 요리를 할 수 있는 것과 같습니다.'),
 talk=[('sia', 'explain', '아홉 조각에 부분 이름을 붙여 볼게요. 누를 때마다 다음 이름으로 바뀌어요.'),
       ('robo', 'happy', '영어니까 그냥 통째로 쓰면 되는 거 아냐?'),
       ('sia', 'think', '통째로 쓰면 다음에 바나나로 바꿀 때 “peel shines”를 어떻게 할지 몰라요. 질감 부분이란 걸 알아야 “바나나 껍질의 매끈함”으로 바꾸죠.'),
       ('fly', 'clip', '그리고 그림 속 글자 “PJ”는 우리 그림엔 필요 없으면 지워. 부분을 알아야 지울 수 있어.')],
 panel_title='직접 해 보기 — 오렌지 지시서 조각에 부분 이름 붙이기 (누를 때마다 다음 이름)',
 panel='<div id="an"></div><div class="w-out" id="ano"></div>',
 explain='<p>실습의 원샷 지시서(원문 영어): “A hyper-realistic photograph captures a plump, vibrant orange character with human-like features. The textured orange peel shines under soft studio lighting, giving it a glossy, lifelike appearance. The orange stands upright on two small legs, with tiny arms gesturing outward as if mid-conversation. Two wide, curious eyes are set into its surface, and a single green leaf curls from its stem. The smooth gradient background fades from pale blue to soft white, highlighting the whimsical subject. The artist\'s initials "PJ" is signed at the bottom in small letters., photo, hyper-realistic, minimalism, vibrant, character design”</p><p>뜯어보면: 주제(통통하고 선명한 오렌지 캐릭터) · 질감(결이 있는 껍질, 광택) · 조명(부드러운 스튜디오 조명) · 동작(두 다리로 서서 팔을 벌려 말하는 중) · 세부(호기심 어린 두 눈, 꼭지의 초록 잎) · 배경(옅은 파랑에서 흰색으로 이어지는 단색 배경) · 글자(아래쪽 작은 “PJ”, 챕터 4의 따옴표 원칙) · 꼬리표(photo, hyper-realistic, minimalism, vibrant, character design).</p>',
 interp='잘 나온 그림의 지시서는 부분 이름을 붙여 라이브러리(챕터 7)에 저장하세요. 다음에는 “주제 · 세부”만 바꾸면 같은 시리즈 그림이 나옵니다.',
 limit='도구마다 영어 · 한국어 지시서의 반응이 다릅니다. 같은 뜻이라도 결과가 다르면 영어 꼬리표만 남기고 문장은 한국어로 써 보는 식으로 비교하세요.',
 quiz=[dict(q='“The smooth gradient background fades from pale blue to soft white”는 어느 부분?', o=['질감', '배경', '조명'], a=1, why='그림 뒤쪽의 색과 이어짐을 정하는 배경 부분입니다.'),
       dict(q='“photo, hyper-realistic, minimalism, vibrant”처럼 쉼표로 이은 낱말들의 역할은?', o=['그림 속 글자', '스타일 꼬리표', '주제'], a=1, why='화풍 · 분위기를 정하는 스타일 꼬리표입니다.')]),
dict(id='s3', short='주제 바꾸기', title='뼈대는 두고 주제만 바꾸기 — 오렌지 → 바나나 → 우리 공장 마스코트', concept='원샷 이미지 프롬프트 재사용', en='reusing a one-shot image prompt', tag='실습: 원샷 프롬프트를 적용한 이미지(바나나)',
 scenes=[('조별발표', '주판봇팀', '모아')], sim='주제 · 세부만 바꾸는 템플릿',
 situation='오렌지 지시서로 실습의 바나나 캐릭터를 만들었습니다. 이번에는 같은 느낌으로 안전 교육용 마스코트 “안전모 쓴 볼트”를 만들고 싶습니다.',
 why=dict(problem='새 지시서를 처음부터 쓰면 앞 그림과 느낌(조명 · 배경 · 화풍)이 달라져 시리즈가 안 됩니다.', limit='주제 낱말만 바꾸고 질감 · 세부를 그대로 두면 “오렌지 껍질 질감의 볼트” 같은 이상한 그림이 나옵니다.', solution='여덟 부분 중 <b>상수</b>(조명 · 배경 · 스타일 꼬리표 · 구도)는 그대로, <b>변수</b>(주제 · 질감 · 세부 · 글자)만 바꿉니다. 챕터 7의 라이브러리 방식 그대로입니다.', easy='같은 사진관에서 같은 조명 · 같은 배경으로 가족사진을 찍으면, 사람만 바뀌어도 앨범이 한 세트처럼 보이는 것과 같습니다.'),
 talk=[('moa', 'guide', '주제를 하나씩 골라 볼게요! 바뀌는 부분만 색이 달라져요.'),
       ('robo', 'coin', '“orange”만 “bolt”로 바꾸면 끝 아냐?'),
       ('fly', 'coffee', '그러면 볼트에 껍질이 생겨. 질감이랑 세부도 같이 바꿔야지.'),
       ('asst', 'firm', '대신 조명 · 배경 · 꼬리표는 손대지 마세요. 그래야 오렌지 · 바나나 · 볼트가 한 세트로 보여요.')],
 panel_title='직접 해 보기 — 주제 고르기 (바뀐 부분 = 변수, 그대로인 부분 = 상수)',
 panel='<div class="chipset" id="sb"></div><div class="promptbox" id="sbp" style="margin-top:8px;line-height:1.9"></div><div class="w-out" id="sbo"></div>',
 explain='<p>원샷 재사용의 규칙: ① 상수 — 조명(soft studio lighting) · 배경(gradient, pale blue → soft white) · 스타일 꼬리표 · 화면 구도 ② 변수 — 주제(무엇) · 질감(무슨 재질) · 세부(눈 · 소품) · 글자(넣을 문구). 변수를 바꿀 때 서로 어울리는지(볼트에는 껍질 대신 금속 광택) 확인합니다.</p><p>교육용 마스코트라면 소품 · 동작에 메시지를 담을 수 있습니다. 예: 안전모 · 장갑을 착용하고 엄지를 든 볼트, 그림 속 글자 “SAFETY FIRST”(짧게, 대문자 — 챕터 4).</p>',
 interp='안전 수칙 다섯 개를 포스터로 만든다면, 같은 마스코트 지시서에서 “동작 · 글자”만 수칙마다 바꾸세요. 다섯 장이 한 세트가 됩니다.',
 limit='같은 지시서라도 시작 잡음 때문에 캐릭터 얼굴 · 비율이 조금씩 달라질 수 있습니다. 시리즈의 첫 그림을 참고 그림으로 함께 넣는 기능이 있는 도구라면 그것을 쓰세요.',
 quiz=[dict(q='오렌지 지시서로 볼트 마스코트를 만들 때 그대로 두어야 할 것은?', o=['질감(textured orange peel)', '조명과 배경, 스타일 꼬리표', '주제'], a=1, why='시리즈의 느낌을 정하는 조명 · 배경 · 꼬리표는 상수로 둡니다.'),
       dict(q='“orange”만 “bolt”로 바꿨을 때 생길 수 있는 문제는?', o=['볼트에 오렌지 껍질 질감이 남는다', '그림이 안 나온다', '배경이 바뀐다'], a=0, why='질감 · 세부가 오렌지용으로 남아 어색한 그림이 됩니다.')]),
dict(id='s4', short='시안 · 리믹스', title='네 시안 고르기와 리믹스 — 기준으로 고르고, 한 번에 하나만 바꾼다', concept='시안 선택과 반복 수정', en='selecting drafts and controlled remix', tag='교안: 베리에이션 → 리믹스 → 업스케일 → 내보내기',
 scenes=[('쪽지시험', '초파리팀', 'X2')], sim='시안 채점 + 한 가지만 바꾸는 리믹스',
 situation='볼트 마스코트 시안 네 장이 나왔습니다. 팀원마다 마음에 드는 시안이 다릅니다. 그리고 고른 시안의 배경색만 회사 색으로 바꾸고 싶습니다.',
 why=dict(problem='“느낌이 좋은 것”으로 고르면 사람마다 달라 회의가 길어집니다.', limit='리믹스에서 여러 가지를 한꺼번에 바꾸면, 무엇 때문에 좋아지거나 나빠졌는지 알 수 없습니다.', solution='① 고르기 기준을 먼저 정합니다(주제가 분명한가 · 글자가 정확한가 · 시리즈와 어울리는가 · 이상한 곳(손가락 · 글자 깨짐)이 없는가). ② 리믹스는 <b>한 번에 한 가지</b>만 바꿉니다(배경색 → 그다음 표정).', easy='실험할 때 조건을 하나씩만 바꿔야 무엇이 효과를 냈는지 아는 것과 같습니다.'),
 talk=[('x2', 'hint', '네 시안에 기준 네 개로 점수를 매겨 볼게요. 합계로 고르면 다툼이 없어요.'),
       ('robo', 'happy', '리믹스할 때 배경, 표정, 포즈 한꺼번에 바꾸면 빠르잖아!'),
       ('fly', 'arms', '셋 다 바꿨는데 이상해지면 뭐 때문인지 몰라. 하나씩.'),
       ('doc', 'think', '그림 속 글자는 꼭 한 글자씩 확인하세요. 그림 AI가 가장 자주 틀리는 곳입니다.')],
 panel_title='직접 해 보기 — 네 시안 채점 (누를 때마다 ✓/✗) + 리믹스 한 가지씩',
 panel='<div id="dr"></div><div class="w-out" id="dro"></div><h4 style="margin:12px 0 4px">리믹스 — 바꿀 것 고르기</h4><div class="chipset" id="rm"></div><div class="w-out" id="rmo"></div>',
 explain='<p>교안(사전교육 4차)의 다듬기 4단계: ① 베리에이션 — 마음에 드는 시안을 골라 비슷한 대안 확보 ② 리믹스 — 색 · 조명 · 구도 등 세부 요소 조정 ③ 업스케일 — 해상도와 질감 보강 ④ 내보내기 — 내려받기 · 라이브러리 저장. 교안 과제의 가산점도 “리믹스 전후 비교”를 함께 내는 것입니다.</p><p>시안 고르기 기준(이 페이지 제안): 주제 분명 · 글자 정확 · 시리즈 어울림 · 이상한 곳 없음. 기준마다 1점, 4점 만점.</p>',
 interp='팀에서 그림을 고를 때 “기준 네 개 × 시안 네 장” 표를 화면에 띄우고 각자 체크한 뒤 합계로 정하세요. 5분이면 끝납니다.',
 limit='시안 그림 · 점수는 설명용 예시입니다. 실제 도구의 리믹스 기능 이름과 방식은 서비스마다 다릅니다.',
 quiz=[dict(q='리믹스에서 결과를 비교하기 좋은 방법은?', o=['여러 요소를 한꺼번에 바꾸기', '한 번에 한 가지만 바꾸기', '지시서를 처음부터 새로 쓰기'], a=1, why='한 가지씩 바꿔야 무엇이 효과를 냈는지 알 수 있습니다.'),
       dict(q='그림 AI 결과에서 특히 꼼꼼히 확인할 곳은?', o=['그림 속 글자 철자와 손가락 같은 세부', '그림 파일 이름', '배경의 밝기만'], a=0, why='글자 깨짐과 손 · 손가락 같은 세부가 자주 틀립니다.')]),
dict(id='s5', short='쓰기 전 점검', title='업무에 쓰기 전 점검 — 권리 · 로고 · 사람 · 사실 오해', concept='생성 이미지 사용 점검', en='checking generated images before use', tag='점검: 네 가지 + 표시',
 scenes=[('실습', '주판봇팀', 'X3'), ('토론', '두 팀', '')], sim='쓰기 전 점검기',
 situation='만든 그림 여섯 장을 교육 자료 · 사내 게시판 · 외부 홍보에 쓰려 합니다. 이대로 써도 될까요?',
 why=dict(problem='그림 AI는 실존 브랜드 로고 · 유명인 얼굴 · 실제 사고 현장 같은 그림도 그럴듯하게 만들 수 있습니다.', limit='“AI가 만들었으니 괜찮다”는 생각은 권리 · 신뢰 문제를 놓칩니다.', solution='쓰기 전 네 가지를 봅니다. ① 서비스 약관상 업무 · 상업 이용이 되는가 ② 실존 브랜드 로고 · 상표가 들어갔는가 ③ 실존 인물을 닮았거나 특정되는가 ④ 실사처럼 보여 사실로 오해받을 수 있는가(→ “AI 생성 이미지” 표시).', easy='남의 사진을 회사 홍보물에 쓸 때 출처 · 허락 · 초상권을 확인하는 것과 같은 절차입니다.'),
 talk=[('x3', 'hint', '여섯 장을 하나씩 판정해 볼게요! 마스코트는… 써도 되죠?'),
       ('robo', 'happy', '유명 음료 로고가 들어간 그림이 제일 멋있는데! 그걸로 하자!'),
       ('fly', 'arms', '남의 상표가 그대로 들어간 그림을 홍보물에? 안 돼.'),
       ('sia', 'firm', '실제 사고 현장처럼 보이는 그림은 교육용이라도 “AI 생성 이미지 — 실제 사고 아님”을 꼭 적어야 해요.'),
       ('doc', 'judge', '저작권 · 초상권은 챕터 14에서 더 자세히 봅니다. 오늘은 네 가지 질문만 습관으로.')],
 panel_title='직접 해 보기 — 그림 여섯 장 판정 (누를 때마다 사용 ↔ 보류 · 고치기)',
 panel='<div id="ck"></div><div class="w-out" id="cko"></div>',
 explain='<p>생성 그림의 상업적 이용 범위는 서비스 · 요금제마다 다르고 바뀔 수 있습니다(챕터 4의 음악과 같습니다). 사용 시점의 약관을 확인하고, 지시서 원문 · 생성 날짜 · 도구 이름을 함께 보관해 두면 나중에 문제가 생겨도 설명할 수 있습니다.</p><p>실사처럼 보이는 그림을 교육 · 보도 성격의 자료에 쓸 때는 “AI 생성 이미지”임을 그림 근처에 적습니다. 실제 사람 · 장소 · 사건으로 오해받지 않게 하는 최소한의 표시입니다.</p>',
 interp='팀 그림 폴더에 “그림 파일 + 지시서 원문 + 생성 날짜 · 도구 + 점검 4항목 체크” 네 가지를 함께 두는 규칙을 만드세요.',
 limit='이 점검은 법률 자문이 아닙니다. 외부 광고 · 판매용 그림은 회사 법무 · 홍보 담당과 확인하세요.',
 check=dict(title='스스로 점검', items=['잘 된 지시서를 여덟 부분으로 나눠 저장했나요?', '시리즈 그림에서 조명 · 배경 · 꼬리표를 고정했나요?', '시안을 기준표로 고르고, 리믹스는 한 가지씩 바꿨나요?', '쓰기 전에 약관 · 로고 · 인물 · 사실 오해 네 가지를 확인했나요?'], ask='아래 그림 지시서를 주제 · 질감 · 조명 · 동작 · 세부 · 배경 · 글자 · 스타일 꼬리표 여덟 부분으로 나눠 표로 보여 주고, 주제를 [새 주제]로 바꿀 때 함께 바꿔야 할 부분과 그대로 둘 부분을 표시해 줘.'),
 quiz=[dict(q='실제 사고 현장처럼 보이는 AI 그림을 안전 교육에 쓸 때 꼭 할 일은?', o=['아무 표시 없이 쓴다', '“AI 생성 이미지 — 실제 사고 아님”을 표시한다', '흑백으로 바꾼다'], a=1, why='실사처럼 보이는 그림은 사실로 오해받지 않도록 표시합니다.'),
       dict(q='외부 홍보물에 쓰면 안 되는 그림은?', o=['우리 회사 마스코트 볼트', '실존 음료 브랜드 로고가 그대로 들어간 그림', '단색 배경의 아이콘'], a=1, why='남의 상표가 들어간 그림은 권리 문제가 생길 수 있습니다.')]),
],
duel=dict(q='안전 교육 포스터 다섯 장, 장마다 새로 쓰기냐 원샷 뼈대에 주제만 바꾸기냐?', intro='포스터 다섯 장이 한 세트처럼 보이는 정도(시리즈 일치도, 100점 만점)를 비교합니다. 단계 2에서 맞게 붙인 부분 이름 수와 단계 3에서 고른 주제 수를 그대로 씁니다.',
 fly_pick='원샷 뼈대 + 변수만 바꾸기', fly_line='조명 · 배경 · 꼬리표가 같으면 다섯 장이 한 세트야.', robo_pick='장마다 새 지시서', robo_line='매번 새로 쓰면 매번 신선하지!',
 metric='시리즈 일치도(점)', step=3,
 run='var a=window.ANN?window.ANN():0,b=window.SBN?window.SBN():0;var fly=Math.min(95,40+a*5+b*5),robo=45;return {fly:fly,robo:robo,flyTxt:fly+"점",roboTxt:robo+"점"};',
 announce='return "원샷 뼈대 "+r.fly+"점, 장마다 새로 "+r.robo+"점(설명용 값).";',
 verdict='return res==="F"?"초파리팀 승. 뼈대를 고정하고 변수만 바꾸면 다섯 장이 한 세트처럼 보입니다.":res==="D"?"무승부. 단계 2 · 3을 더 진행해 보세요.":"주판봇팀 승. 단계 2의 해부가 아직 덜 됐네요.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 원리</td><td>잡음에서 시작해 조금씩 걷어 냄 → 매번 조금 다름</td><td>몇 번 다시 생성 → 그래도 안 되면 지시서 고치기</td></tr>'
 '<tr><td>2 원샷 해부</td><td>주제 · 질감 · 조명 · 동작 · 세부 · 배경 · 글자 · 꼬리표</td><td>잘 된 지시서에 부분 이름 붙여 저장</td></tr>'
 '<tr><td>3 주제 바꾸기</td><td>상수(조명 · 배경 · 꼬리표)는 두고 변수만</td><td>안전 수칙 포스터 시리즈</td></tr>'
 '<tr><td>4 시안 · 리믹스</td><td>기준표로 고르고, 리믹스는 한 가지씩</td><td>“기준 4 × 시안 4” 표로 5분 결정</td></tr>'
 '<tr><td>5 쓰기 전 점검</td><td>약관 · 로고 · 인물 · 사실 오해 + 표시</td><td>그림 + 지시서 + 날짜 · 도구 + 점검표 함께 보관</td></tr></tbody></table></div>'
 '<p class="recap"><b>오해를 뒤집는 한 문장 —</b> 좋은 그림 한 장보다 좋은 뼈대 하나가 오래 갑니다. 뼈대가 있으면 주제만 바꿔 시리즈를 만듭니다.</p>',
outro=[('doc', 'verdict', '오늘 만든 마스코트 뼈대는 챕터 11의 발표 자료와 챕터 12의 이어 붙이기에서 다시 씁니다.'),
       ('robo', 'blush', '음료 로고 포스터는… 지울게.'),
       ('fly', 'coffee', '대신 우리 볼트가 엄지 든 그림이 더 좋아.'),
       ('sia', 'proud', '여덟 부분 이름, 다 붙였어요.'),
       ('moa', 'cheer', '안전모 쓴 볼트, 우리 공장 마스코트로 추천할래요!'),
       ('asst', 'proud', '숫자 정리: 부분 8개, 상수 4 · 변수 4, 시안 4장, 점검 4가지!'),
       ('x1', 'hint', '잡음 다시 섞기, 신기했어요.'), ('x2', 'hint', '시안 점수 합계로 고르니 금방이었어요.'), ('x3', 'hint', '여섯 장 판정, 다 맞혔어요!')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch10_music_ai.html">챕터 10 음악 생성 AI 이해 및 실습</a>에서 같은 방식으로 음악 지시서를 뜯어봅니다.</p>',
gloss={'확산': ('확산', '용어', '잡음에서 시작해 지시서 뜻에 맞게 조금씩 걷어 내며 그림을 만드는 방식.', 'diffusion', 's1'),
       '원샷 지시서': ('원샷 지시서', '용어', '잘 된 예시 지시서 하나. 뼈대를 따라 주제만 바꿔 다시 쓴다.', 'one-shot-prompt', 's2'),
       '리믹스': ('리믹스', '용어', '마음에 드는 결과를 바탕으로 일부만 바꿔 다시 만드는 기능.', 'remix', 's4')},
facts=[('F1', '실습의 원샷 지시서는 오렌지 캐릭터를 영어 문장 여섯 개와 스타일 꼬리표 다섯 개로 묘사한다', '문헌 사실', 'n9', 's2', '예시 : one-shot prompt (오렌지)'),
       ('F2', '실습은 원샷 프롬프트를 적용해 바나나 캐릭터 그림을 만든다', '문헌 사실', 'n9', 's3', '[One Shot 프롬프트를 적용한 이미지] : 바나나'),
       ('F3', '이미지 다듬기 4단계: 베리에이션 · 리믹스 · 업스케일 · 내보내기', '문헌 사실', 'p4', 's4', '더 완벽한 이미지를 위한 4단계 심화 과정'),
       ('F4', '대항전 점수는 설명용 값이다', '문헌 사실', 'p4', 's3', '')],
refs=[dict(id='n9', title='공통과정 9회차 실습 자료 — 원샷 이미지 프롬프트(오렌지 · 바나나 캐릭터)', by='안상선'),
      dict(id='p4', title='사전교육 4차 교안 「다양한 생성형 AI 도구 및 프롬프트를 활용한 강의 콘텐트 만들기」(MODULE 02-01)', by='안상선')],
models=['잡음 걷어 내기 그림은 원리를 보여 주는 설명용 그림이며, 실제 그림 AI의 계산을 그대로 보여 주지 않습니다.', '시안 점수와 판정은 설명용 예시입니다.', '대항전 점수는 설명용 값입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
/* 단계 1 */
var seed=7;function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647;}
var NZ=[];function mkNoise(){NZ=[];for(var i=0;i<80*60;i++)NZ.push([rnd(),rnd(),rnd()]);}mkNoise();
function target(x,y){var bg=[200+55*y/60,225+30*y/60,255];var dx=x-40,dy=y-33,r=Math.sqrt(dx*dx+dy*dy);if(r<17){var s=1-r/40;return [250*s+5,140*s+20,30];}
 if(x>38&&x<50&&y>10&&y<17&&(x-38)<(y-8))return [70,160,70];if((x===34||x===46)&&y>=28&&y<=31)return [20,20,20];if(y>49&&y<57&&(x===35||x===45))return [140,80,20];return bg;}
function df(){var k=+$('#dfs').value,a=k/10,c=$('#df'),g=c.getContext('2d'),im=g.createImageData(80,60);
 for(var y=0;y<60;y++)for(var x=0;x<80;x++){var t=target(x,y),n=NZ[y*80+x],j=(y*80+x)*4;for(var q=0;q<3;q++)im.data[j+q]=Math.round(t[q]*a+n[q]*255*(1-a));im.data[j+3]=255;}
 var tmp=document.createElement('canvas');tmp.width=80;tmp.height=60;tmp.getContext('2d').putImageData(im,0,0);g.imageSmoothingEnabled=false;g.drawImage(tmp,0,0,320,240);
 $('#dfv').textContent=k;$('#dfo').innerHTML=k===0?'처음은 무작위 잡음뿐입니다.':k<5?'지시서 뜻(오렌지 캐릭터)의 방향으로 잡음을 조금씩 걷어 내는 중.':k<10?'윤곽 · 색이 드러났습니다. 남은 단계는 세부를 다듬습니다.':'<b>완성</b> — “다시 섞기”를 누르면 시작 잡음이 바뀝니다. 실제 도구에서는 이때 그림 자체도 조금 달라집니다.';}
$('#dfs').oninput=df;$('#dfr').onclick=function(){seed=Math.floor(Math.random()*1e6)+1;mkNoise();df();};df();
/* 단계 2 */
var PN=['주제','질감','조명','동작','세부','배경','글자','꼬리표'];
var AN=[['A hyper-realistic photograph captures a plump, vibrant orange character with human-like features.',0],['The textured orange peel shines …, giving it a glossy, lifelike appearance.',1],['… under soft studio lighting',2],['The orange stands upright on two small legs, with tiny arms gesturing outward as if mid-conversation.',3],['Two wide, curious eyes are set into its surface, and a single green leaf curls from its stem.',4],['The smooth gradient background fades from pale blue to soft white, highlighting the whimsical subject.',5],['The artist\'s initials "PJ" is signed at the bottom in small letters.',6],['photo, hyper-realistic, minimalism, vibrant, character design',7]],av=AN.map(function(){return -1;});
function an(){var ok=0;$('#an').innerHTML=AN.map(function(c,i){var st=av[i],good=st<0?null:st===c[1];if(good)ok++;return '<div class="w-row"><span style="flex:1;font-size:14px">'+c[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st<0?'이름 붙이기':PN[st])+'</button></div>';}).join('');
 $('#ano').innerHTML='맞게 붙인 부분 <b class="big">'+ok+'/8</b>'+(ok===8?' — 여덟 부분이 보이면 어디를 바꿀지 정할 수 있습니다.':'');
 $$('#an .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;av[i]=(av[i]+1)%8;an();};});}
window.ANN=function(){var k=0;av.forEach(function(v,i){if(v===AN[i][1])k++;});return k;};an();
/* 단계 3 */
var SB={'오렌지':['a plump, vibrant orange character','textured orange peel shines','two wide, curious eyes and a single green leaf curls from its stem','"PJ"'],
 '바나나':['a cheerful, curved banana character','smooth yellow banana skin with tiny brown freckles shines','two wide, curious eyes and a small brown stem on its head','"PJ"'],
 '안전모 쓴 볼트':['a sturdy steel bolt character wearing a yellow safety helmet','brushed metal thread gleams','two determined eyes, work gloves, giving a thumbs-up','"SAFETY FIRST"'],
 '보안 자물쇠':['a friendly padlock character','polished brass body reflects','two calm eyes and a small key hanging at its side','"LOCK YOUR SCREEN"']},sk='오렌지',used={};
$('#sb').innerHTML=Object.keys(SB).map(function(k){return '<button type="button" class="bt" data-k="'+k+'">'+k+'</button>';}).join('');
function v(t){return '<mark style="background:#fdf3e1;border-radius:4px;padding:0 3px">'+t+'</mark>';}
function sb(){var s=SB[sk];used[sk]=1;$('#sbp').innerHTML='A hyper-realistic photograph captures '+v(s[0])+' with human-like features. The '+v(s[1])+' under soft studio lighting, giving it a glossy, lifelike appearance. It stands upright on two small legs, with tiny arms gesturing outward. '+v(s[2])+'. The smooth gradient background fades from pale blue to soft white. '+v(s[3])+' is signed at the bottom in small letters., photo, hyper-realistic, minimalism, vibrant, character design';
 var n=Object.keys(used).length;$('#sbo').innerHTML='노란 부분(변수 4곳)만 바뀌고, 조명 · 배경 · 꼬리표(상수)는 그대로입니다. 고른 주제 <b class="big">'+n+'/4</b>'+(sk==='안전모 쓴 볼트'?' — 질감도 금속으로, 세부도 장갑 · 엄지로 함께 바꿨습니다.':'');
 $$('#sb .bt').forEach(function(b){b.classList.toggle('good',b.dataset.k===sk);});}
window.SBN=function(){return Object.keys(used).length;};
$$('#sb .bt').forEach(function(b){b.onclick=function(){sk=b.dataset.k;sb();};});sb();
/* 단계 4 */
var DC=['주제 분명','글자 정확','시리즈 어울림','이상한 곳 없음'];
var DR=[['시안 1','볼트가 또렷, 글자 “SAFETY FIRST”, 배경 같음, 손가락 여섯 개'],['시안 2','볼트가 작고 흐림, 글자 “SAFTEY FIRST”, 배경 같음'],['시안 3','볼트 또렷, 글자 정확, 배경이 회색 공장(시리즈와 다름)'],['시안 4','볼트 또렷, 글자 정확, 배경 같음, 이상한 곳 없음']],DA=[[1,1,1,0],[0,0,1,1],[1,1,0,1],[1,1,1,1]],dv=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]];
function dr(){$('#dr').innerHTML=DR.map(function(d,i){var s=dv[i].reduce(function(a,b){return a+b;},0);return '<div class="dpanel" style="margin:6px 0"><b>'+d[0]+'</b> <small style="color:#5b6874">'+d[1]+'</small> · 합계 <b>'+s+'</b><div class="chipset" style="margin-top:4px">'+DC.map(function(c,j){return '<button type="button" class="bt'+(dv[i][j]?(DA[i][j]?' good':' badc'):'')+'" data-i="'+i+'" data-j="'+j+'">'+(dv[i][j]?'✓ ':'')+c+'</button>';}).join('')+'</div></div>';}).join('');
 var ok=0;dv.forEach(function(r,i){r.forEach(function(x,j){if(x===DA[i][j])ok++;});});
 $('#dro').innerHTML='기준표와 같은 판정 <b class="big">'+ok+'/16</b>'+(ok===16?' — 시안 4만 4점 만점. 시안 2는 글자 철자(SAFTEY)가 틀렸습니다.':'');
 $$('#dr .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i,j=+b.dataset.j;dv[i][j]=dv[i][j]?0:1;dr();};});}
dr();
var RM=['배경색 → 회사 파랑','표정 → 웃는 얼굴','포즈 → 손 흔들기'],rs=[];
$('#rm').innerHTML=RM.map(function(r,i){return '<button type="button" class="bt" data-i="'+i+'">'+r+'</button>';}).join('')+'<button type="button" class="bt" id="rmx">한꺼번에 셋 다</button><button type="button" class="bt" id="rmr">처음으로</button>';
function rmr(msg){$('#rmo').innerHTML=msg;}
$$('#rm .bt[data-i]').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;if(rs.indexOf(i)<0)rs.push(i);rmr('리믹스 '+rs.length+'회째: <b>'+RM[i]+'</b>만 바꿈 → 결과가 '+(i===2?'<b>나빠짐</b>(팔 모양이 어색) — 무엇 때문인지 바로 압니다. 포즈만 되돌리세요.':'<b>좋아짐</b> — 이 변경은 유지.'));};});
$('#rmx').onclick=function(){rmr('셋을 한꺼번에 바꿈 → 결과가 <b>나빠짐</b>. 배경 · 표정 · 포즈 중 무엇 때문인지 알 수 없습니다. 처음부터 하나씩 다시 해야 합니다.');};
$('#rmr').onclick=function(){rs=[];rmr('처음 시안으로 돌아왔습니다. 하나씩 바꿔 보세요.');};rmr('바꿀 것을 하나 고르세요.');
/* 단계 5 */
var CK=[['우리 회사 마스코트 “안전모 쓴 볼트” (교육 자료)',0,''],['실존 음료 브랜드 로고가 크게 들어간 휴게실 포스터 (외부 홍보)',1,'남의 상표'],['유명 배우를 꼭 닮은 얼굴의 안내원 그림',1,'실존 인물'],['실제 사고처럼 보이는 지게차 전도 사진풍 그림 (표시 없음)',1,'사실 오해 — 표시 필요'],['단색 배경 아이콘 다섯 개 (사내 게시판)',0,''],['약관 확인 전 무료 계정으로 만든 판매용 굿즈 도안',1,'약관 확인']],cs=CK.map(function(){return 0;});
function ck(){var ok=0;$('#ck').innerHTML=CK.map(function(c,i){var st=cs[i],good=st===0?null:(st===2)===(c[1]===1);if(good)ok++;return '<div class="w-row"><span style="flex:1">'+c[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st===0?'판정하기':st===1?'사용':'✋ 보류 · 고치기')+'</button>'+(st&&good&&c[2]?'<span class="tag">'+c[2]+'</span>':'')+'</div>';}).join('');
 $('#cko').innerHTML='맞게 판정 <b class="big">'+ok+'/6</b>'+(ok===6?' — 보류 넷: 남의 상표 · 실존 인물 · 사실 오해 · 약관 미확인.':'');
 $$('#ck .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;cs[i]=cs[i]===1?2:1;ck();};});}
ck();
'''
)
