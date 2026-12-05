# 챕터 2 · 대규모 언어 모델(LLM)의 이해 — 사전교육 2차 교안(MODULE 01-02 「NLP 기초」)
PAGE = dict(
num='02', slug='llm', short='LLM의 이해', scene='slot',
title='대규모 언어 모델(LLM)의 이해', title_en='Understanding large language models through NLP basics', subtitle='글자가 숫자가 되고, 숫자가 뜻이 되기까지',
kicker='챕터 2 · 기초 이론 · 이론',
question='“‘요약해’, ‘요약 부탁’, ‘핵심만 알려 줘’ — 말은 다른데 AI는 어떻게 같은 뜻으로 알아들을까?”',
desc='공통과정 챕터 2 해설 — 토큰화(공백 · 형태소), Bag of Words의 한계, 단어 임베딩과 코사인 유사도, 맥락과 어텐션, 감성 분석. 사전교육 2차 교안 「NLP 기초」 기반.',
cover_alt='흰 바닥의 3D 작업대. 기초 이론 단계 챕터 2 장면으로 패널과 상자가 놓여 있고 박사 · 주판봇 · X3가 서 있다.',
hud='<b>챕터 2</b> · LLM의 이해 — 끌어서 둘러보기',
intro='<p>챕터 1에서 “AI는 다음 조각을 확률로 고른다”를 봤습니다. 이번에는 그 앞단계, <b>사람의 말이 어떻게 숫자가 되고, 숫자가 어떻게 뜻을 갖는지</b>를 다섯 단계로 엽니다. 이걸 알면 “왜 같은 말을 다르게 해도 알아듣는지”, “왜 가끔 엉뚱하게 알아듣는지”가 보입니다.</p>',
kpis=[('10조각', '“인공지능은 사람의 말을 이해합니다.” 형태소 토큰'), ('0.92', '“요약해” ↔ “요약 부탁” 코사인 유사도(교안)'), ('0.8', '“그것” → “강아지” 연관도(교안)'), ('3갈래', '감성 — 긍정 · 부정 · 중립')],
kpi_note='벡터 값과 연관도는 교안의 설명용 예시입니다. 실제 모델은 수백~수천 차원을 씁니다.',
hero_talk=[('doc', 'front', '오늘은 AI의 귀와 눈, 그러니까 말을 받아들이는 쪽을 봅니다. 코드는 몰라도 됩니다.'),
           ('robo', 'wow', '컴퓨터는 한글을 그냥 읽는 거 아냐?'),
           ('fly', 'magnify', '컴퓨터는 숫자밖에 몰라. 한글을 숫자로 바꾸는 번역기가 먼저 있어야 해.')],
first3=('문장을 조각(토큰)으로 쪼개고, 조각을 숫자(벡터)로 바꾸고, 주변 말로 뜻을 정하는 과정을 봅니다.',
        '이 과정을 알면 AI가 잘 알아듣는 지시문과 헷갈려 하는 지시문의 차이가 보입니다.',
        '고객 문의 분류, 리뷰 감정 파악, 사내 문서 검색 같은 일이 모두 이 원리 위에서 돌아갑니다.'),
abbr=[('NLP', 'Natural Language Processing — 자연어 처리. 사람의 말을 컴퓨터가 다루는 기술'), ('BoW', 'Bag of Words — 단어 등장 횟수만 세는 방식'), ('Word2Vec', '단어를 숫자 묶음(벡터)으로 바꾸는 대표 방법'), ('Attention', '어텐션 — 문장 안에서 어떤 단어에 주목할지 정하는 계산')],
recap='챕터 1에서 AI는 “다음 조각을 확률로 고른다”고 했습니다. 그 조각이 무엇이고, 어떻게 숫자가 되는지가 오늘 이야기입니다.',
links=[('노션 2회차 — 대규모 언어 모델(LLM)의 이해', 'https://app.notion.com/p/34017a4520ed816c93c1c1634d9cf474', '강의자료(사전교육 2차 PDF) · 생성형 AI 설치 준비 · 인공지능 모델 · 자연어')],
why=[('AI의 오해는 입구에서 생긴다', '“사과해 줘”를 과일로 알아듣는 실수는 토큰화와 맥락 단계에서 생깁니다.'),
     ('같은 뜻, 다른 표현', '팀원마다 지시하는 말투가 달라도 AI가 같은 의도로 알아듣는 이유가 임베딩입니다.'),
     ('업무 자동화의 바닥 원리', '문의 분류 · 리뷰 분석 · 검색이 모두 “글 → 숫자 → 비교”로 돌아갑니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 1(개요) → <b>챕터 2(말이 숫자가 되기까지)</b> → 챕터 3~5(그 숫자를 잘 움직이는 지시문) → 챕터 6~12(도구 실습)</p>',
why_say=('asst', 'smile', '먼저 문장을 가위로 자르는 것부터래요!'),
steps=[
dict(id='s1', short='토큰화', title='토큰화 — 문장을 조각으로 자르기', concept='토큰화', en='tokenization', tag='비교: 공백 기준 vs 형태소 기준',
 scenes=[('실습', '초파리팀', '시아')], sim='토큰 가위',
 situation='“인공지능은 사람의 말을 이해합니다.” 컴퓨터는 이 문장을 통째로 이해하지 못합니다. 어디를 잘라야 할까요?',
 why=dict(problem='컴퓨터가 문장을 다루려면 먼저 작은 단위로 나눠 번호를 붙여야 합니다.', limit='띄어쓰기로만 자르면 “인공지능은”, “인공지능이”, “인공지능을”이 모두 다른 조각이 되어, 같은 말을 따로따로 배워야 합니다.', solution='한국어는 조사와 어미가 붙으므로 뜻을 가진 가장 작은 단위(형태소)나 부분 단어로 자릅니다. “인공 / 지능 / 은”.', easy='레고 블록처럼, 큰 덩어리보다 작은 블록 몇 종류로 나누면 적은 종류로 많은 문장을 만들 수 있습니다.'),
 talk=[('doc', 'think', '시아 씨, 아래 문장을 두 가위로 잘라 볼까요? 조각 수가 어떻게 달라지는지 보세요.'),
       ('robo', 'happy', '띄어쓰기로 자르면 끝! 간단하잖아!'),
       ('fly', 'point', '그럼 “인공지능은”과 “인공지능을”이 남남이 돼. 한국어는 조사를 떼어야 해.')],
 panel_title='직접 해 보기 — 같은 문장, 두 가지 가위 (교안 실습 1)',
 panel='<div class="chipset" id="tks"></div><div class="chipset" id="tkm" style="margin-top:6px"><button type="button" class="bt" data-m="0" aria-pressed="true">공백 기준 split()</button><button type="button" class="bt" data-m="1" aria-pressed="false">형태소 기준 morphs()</button></div><div class="fishrow" id="tkout" style="margin-top:8px"></div><div class="w-out" id="tkn"></div>',
 explain='<p>교안 실습 1은 같은 문장을 두 방법으로 자릅니다. 공백 기준(text.split())은 “인공지능은 / 사람의 / 말을 / 이해합니다.” 4조각, 형태소 기준(okt.morphs())은 “인공 / 지능 / 은 / 사람 / 의 / 말 / 을 / 이해 / 합니다 / .” 10조각입니다. 띄어쓰기와 마침표 같은 문장부호도 뜻을 가진 하나의 토큰으로 다룹니다.</p><p>잘린 조각마다 고유 번호(ID)가 붙습니다. 교안 예: “맛있는 사과” → [4821, 902, 331]. 영어는 “I love cats → [I, love, cats]”처럼 공백으로도 꽤 잘 나뉘지만, 한국어는 형태소 분석이 필요합니다.</p>',
 interp='AI 도구의 사용량은 보통 토큰 수로 셉니다. 같은 내용이라도 한국어는 영어보다 토큰이 많이 나오는 편이라, 긴 문서를 넣을 때 한도에 더 빨리 닿습니다.',
 limit='토큰은 번호일 뿐 아직 뜻이 없습니다. “사과”와 “배”가 비슷한 과일이라는 사실은 다음 단계의 숫자 표현이 있어야 압니다.',
 code=[('text.split()', '띄어쓰기 기준으로 자르기'), ('okt = Okt()', '한국어 형태소 분석기 준비 (KoNLPy)'), ('okt.morphs(text)', '형태소 단위로 자르기')],
 code_title='교안 실습 코드 (몰라도 됩니다)',
 quiz=[dict(q='한국어에서 형태소 기준 토큰화가 유리한 이유는?', o=['글자 수가 줄어서', '조사 · 어미를 떼어 같은 말을 한 조각으로 묶을 수 있어서', '띄어쓰기가 없어서'], a=1, why='“인공지능은 · 을 · 이”가 “인공지능 + 조사”로 나뉘어 같은 말로 다룰 수 있습니다.'),
       dict(q='마침표(.)는?', o=['버린다', '하나의 토큰으로 다룬다', '앞 단어에 붙인다'], a=1, why='교안: 띄어쓰기 · 마침표 · 쉼표도 뜻을 가진 토큰으로 문장 구조를 만듭니다.')]),
dict(id='s2', short='숫자 세기의 한계', title='Bag of Words — 단어 개수만 세면 생기는 일', concept='Bag of Words', en='bag of words', tag='비교: 두 문장의 단어 주머니',
 scenes=[('토론', '두 팀', '')], sim='단어 주머니 비교기',
 situation='“영화가 정말 재미있다”와 “영화가 정말 지루하다”. 단어만 세면 두 문장은 얼마나 비슷해 보일까요?',
 why=dict(problem='토큰을 숫자로 바꾸는 가장 쉬운 방법은 단어가 몇 번 나왔는지 세는 것입니다.', limit='단어 주머니(Bag of Words)는 순서와 뜻을 버립니다. “재미있다”와 “지루하다”가 정반대라는 사실도, “기쁘다”와 “행복하다”가 비슷하다는 사실도 모릅니다.', solution='단어마다 뜻을 담은 좌표(임베딩)를 붙여, 비슷한 말은 가깝게, 반대말은 멀게 놓습니다(다음 단계).', easy='장바구니에 든 물건 개수만 보고 “오늘 저녁 메뉴”를 맞히려는 것과 같습니다. 같은 재료로 전혀 다른 요리가 나올 수 있습니다.'),
 math=dict(q='두 주머니가 얼마나 겹치는지는 어떻게 재요?', school='비율 — 겹친 개수 ÷ 전체 종류', eq='겹침 = 두 문장에 함께 나온 단어 수 ÷ 두 문장의 단어 종류 수',
  rows=[('함께 나온 단어', '두 주머니에 모두 있는 단어'), ('단어 종류', '둘 중 어디라도 나온 단어의 가짓수')],
  calc='“영화가 정말 재미있다” / “영화가 정말 지루하다”<br>함께: 영화가 · 정말 = 2 · 종류: 영화가 · 정말 · 재미있다 · 지루하다 = 4<br>겹침 = 2 ÷ 4 = <b>0.5</b> — 뜻은 정반대인데 절반이 겹칩니다',
  comment='반대로 “기쁘다”와 “행복하다”는 하나도 안 겹치니 0이겠네요. 숫자만 보면 거꾸로 판단하게 돼요.'),
 talk=[('doc', 'think', '아래 문장 짝을 바꿔 가며 주머니 겹침 점수를 보세요.'),
       ('robo', 'chart', '겹침 0.5면 반쯤 같은 말이네!'),
       ('fly', 'arms', '재미있다랑 지루하다가 반쯤 같다고? 주머니는 뜻을 몰라.')],
 panel_title='직접 해 보기 — 문장 짝의 단어 주머니 겹침',
 panel='<div class="chipset" id="bwp"></div><div class="two"><div class="dpanel"><h4>문장 A 주머니</h4><div id="bwa" class="promptbox"></div></div><div class="dpanel"><h4>문장 B 주머니</h4><div id="bwb" class="promptbox"></div></div></div><div class="w-out" id="bwo"></div>',
 explain='<p>교안의 가장 간단한 예: “안녕하세요 반갑습니다” → {안녕하세요: 1, 반갑습니다: 1}. 등장 횟수만으로 문장을 숫자로 바꿉니다. 스팸 메일 분류처럼 특정 단어가 나오는지만 보면 되는 일에는 지금도 쓰입니다.</p><p>교안의 정리: ChatGPT는 단순히 출현 횟수가 아니라, 단어 사이의 의미 관계와 맥락을 이해하는 쪽으로 발전했습니다. “영화가 재미있다”와 “영화가 지루하다”는 비슷한 단어를 쓰지만 정반대의 뜻입니다.</p>',
 interp='키워드 검색으로 사내 문서를 찾다가 “같은 뜻 다른 말”을 놓친 경험이 있다면, 그게 Bag of Words식 검색의 한계입니다.',
 limit='주머니 방식은 단어 순서도 버립니다. “개가 사람을 물었다”와 “사람이 개를 물었다”를 구분하지 못합니다.',
 quiz=[dict(q='Bag of Words가 놓치는 것은?', o=['단어 등장 횟수', '단어의 뜻과 순서', '문장의 길이'], a=1, why='횟수만 세므로 뜻(반대말 · 비슷한 말)과 순서를 모릅니다.'),
       dict(q='“기쁘다”와 “행복하다”의 주머니 겹침은?', o=['1에 가깝다', '0이다', '0.5다'], a=1, why='서로 다른 단어라 겹치는 단어가 없습니다. 뜻은 비슷한데 숫자로는 남남입니다.')]),
dict(id='s3', short='의미 지도', title='임베딩 — 뜻이 비슷하면 가까이 놓는 의미 지도', concept='단어 임베딩과 코사인 유사도', en='word embedding and cosine similarity', tag='방법: 의미 좌표와 방향 비교',
 scenes=[('조별발표', '주판봇팀', '하루')], sim='의미 지도 거리 재기',
 situation='“요약해”, “요약 부탁”, “핵심만 알려 줘”, “정리해 줘”. 팀원마다 말이 다른데 AI는 같은 일로 알아듣습니다. 어떻게요?',
 why=dict(problem='뜻이 비슷한 말을 숫자로도 비슷하게 만들어야 합니다.', limit='단어 번호(ID)나 주머니 개수는 뜻과 상관없이 붙은 숫자라 비교할 수 없습니다.', solution='단어마다 여러 개의 숫자 묶음(벡터)을 붙여 “의미 지도” 위의 좌표로 만듭니다. 많은 글을 읽으며 비슷한 자리에 쓰이는 말끼리 가까워지게 배웁니다(Word2Vec).', easy='지도에서 같은 동네 가게끼리 가까이 있듯, 과일은 과일끼리, 동물은 동물끼리 모입니다.'),
 math=dict(q='“가깝다”를 숫자로 어떻게 재요?', school='삼각비 — 두 화살표 사이의 각도(코사인)', eq='코사인 유사도 = (A · B) ÷ (|A| × |B|)',
  rows=[('A · B', '같은 자리 숫자끼리 곱해 더한 값'), ('|A|', '화살표 A의 길이 √(a₁² + a₂² + …)'), ('결과', '1에 가까울수록 같은 방향(비슷한 뜻), 0이면 무관, −1이면 반대')],
  calc='교안 벡터: 행복 [0.2, 0.8] · 기쁨 [0.3, 0.7]<br>A · B = 0.2×0.3 + 0.8×0.7 = 0.62 · |A| = √0.68 ≈ 0.825 · |B| = √0.58 ≈ 0.762<br>코사인 = 0.62 ÷ (0.825 × 0.762) ≈ <b>0.99</b> → 거의 같은 방향<br>행복 [0.2, 0.8] · 슬픔 [−0.2, −0.6] → −0.52 ÷ (0.825 × 0.632) ≈ <b>−1.00</b> → 정반대',
  comment='거리 대신 방향을 보니까, 화살표 길이가 달라도 뜻이 같은 쪽이면 1에 가깝게 나오네요.'),
 talk=[('doc', 'think', '하루 씨, 아래 지도에서 단어 두 개를 골라 코사인 유사도를 재 볼까요?'),
       ('robo', 'happy', '사과랑 컴퓨터! 둘 다 “애플”이니까 가깝겠지!'),
       ('fly', 'magnify', '교안 벡터로는 사과랑 오렌지가 가깝고 컴퓨터는 멀어. 회사 이름 애플은 맥락이 정해 줘야 해.')],
 panel_title='직접 해 보기 — 의미 지도에서 두 단어 고르기 (교안 벡터, 2차원으로 표시)',
 panel='<div class="chipset" id="emw"></div><canvas class="dch" id="emc" style="width:100%;height:260px;display:block"></canvas><div class="w-out" id="emo"></div>',
 explain='<p>교안 예시 벡터: 행복 [0.2, 0.8] · 기쁨 [0.3, 0.7] · 슬픔 [−0.2, −0.6], 그리고 3차원으로 사과 [0.2, 0.8, 0.1] · 오렌지 [0.3, 0.7, 0.2] · 컴퓨터 [−0.5, −0.1, 0.8]. 실제 모델은 수백 차원을 쓰지만 이해를 돕기 위해 2~3차원으로 그립니다.</p><p>임베딩 덕분에 가능한 일: “왕 − 남자 + 여자 = 여왕” 같은 관계 계산, 유의어 · 관련어 찾기(날씨 ↔ 기온 · 비 · 맑음), 그리고 여러 표현을 하나의 의도로 묶기. 교안은 “요약해”와 “요약 부탁”의 코사인 유사도를 <b>0.92</b>로 예시합니다.</p>',
 interp='사내 검색이나 챗봇이 “연차”로 물어도 “휴가 규정”을 찾아 주는 것이 임베딩 덕분입니다. 반대로 사내에서만 쓰는 약어는 지도에 자리가 없어 엉뚱한 곳에 놓일 수 있습니다.',
 limit='단어 하나에 좌표 하나를 주면, “배(과일)”와 “배(신체)”가 같은 자리에 놓입니다. 이 문제는 다음 단계의 맥락(어텐션)이 풉니다.',
 quiz=[dict(q='코사인 유사도가 1에 가깝다는 뜻은?', o=['두 단어가 반대 뜻', '두 단어가 같은 방향(비슷한 뜻)', '두 단어의 글자 수가 같다'], a=1, why='두 벡터의 방향이 같을수록 1에 가깝고, 비슷한 뜻으로 봅니다.'),
       dict(q='“요약해”와 “요약 부탁”을 AI가 같은 의도로 보는 이유는?', o=['글자가 같아서', '의미 벡터가 가까워서(교안 0.92)', '사람이 미리 목록을 적어 둬서'], a=1, why='두 표현의 의미 벡터가 가까워 같은 행동 의도로 묶입니다.')]),
dict(id='s4', short='맥락 · 어텐션', title='맥락과 어텐션 — 주변 말을 보고 뜻을 정하기', concept='맥락과 어텐션', en='context and attention', tag='예시: “배”와 “그것”',
 scenes=[('실습', '주판봇팀', 'X3')], sim='어텐션 연결선',
 situation='“나는 맛있는 배를 먹었다.” “나는 배가 아파서 병원에 갔다.” 같은 “배”인데 사람은 바로 구분합니다. AI는요?',
 why=dict(problem='같은 단어라도 문장마다 뜻이 다릅니다. “그것”, “그는” 같은 말은 앞의 무엇을 가리키는지 알아야 합니다.', limit='단어마다 고정된 좌표 하나만 주면 문맥에 따른 뜻 차이를 표현할 수 없습니다.', solution='문장 안의 모든 단어가 서로를 얼마나 참고할지 점수를 매기고(어텐션), 그 점수로 각 단어의 뜻을 문맥에 맞게 고칩니다. 이것이 Transformer의 핵심입니다.', easy='회의에서 “그거 어떻게 됐어요?”라는 말을 들으면, 방금 나온 안건들 중 어느 것을 가리키는지 사람은 주변 말로 짐작합니다. AI도 점수로 같은 일을 합니다.'),
 talk=[('doc', 'think', 'X3 씨, 아래 문장에서 단어를 눌러 보세요. 그 단어가 어느 말에 주목하는지 선의 굵기로 나옵니다.'),
       ('robo', 'coin', '“그것”은 바로 앞 단어를 가리키는 거지! 공원!'),
       ('fly', 'point', '공원이 귀여웠다고? 귀여운 건 강아지지. 가까운 말이 아니라 맞는 말을 찾아야 해.')],
 panel_title='직접 해 보기 — 단어를 눌러 어텐션 보기 (점수는 교안 예시를 바탕으로 한 설명용 값)',
 panel='<div class="chipset" id="ats"></div><div class="chipset" id="atw" style="margin-top:8px"></div><div id="atbars" style="margin-top:8px"></div><div class="w-out" id="ato"></div>',
 explain='<p>교안은 맥락 이해를 4단계로 그립니다: ① 단어 인식(각 토큰의 기본 뜻) ② 관계 분석(주변 단어와의 연관성 계산 = 어텐션) ③ 의미 조정(문맥에 맞게 뜻을 구체화) ④ 전체 통합(문장 전체의 의도와 뉘앙스 확정). 그래서 같은 “배”라도 “먹었다”와 함께면 과일, “아파서”와 함께면 신체로 서로 다른 숫자가 됩니다.</p><p>교안 예: “그는 공원에서 강아지를 산책시켰다. 그것은 매우 귀여웠다.” → 강아지 ↔ 그것 연관도 0.8. 대화에서도 “한국의 수도는?” 다음 “인구는?”이라고 하면, “인구”가 “서울”을 가리킨다는 걸 앞 대화로 압니다.</p>',
 interp='지시문에 “그거”, “아까 그 표”처럼 가리키는 말을 쓰면 AI가 엉뚱한 것을 집을 수 있습니다. 중요한 지시에는 대상을 이름으로 적으세요.',
 limit='어텐션은 주어진 글 안에서만 주목합니다. 대화가 아주 길어지면 앞쪽 내용을 덜 참고하게 되어, 처음 준 규칙을 잊는 일이 생깁니다.',
 aicheck='<p>“그것 좀 가져다 줄래?”라고만 했더니 AI가 <b>“어떤 것을 가져다 드릴까요? 조금 더 구체적으로 말씀해 주시겠어요?”</b>라고 되물었습니다. 잘한 걸까요?</p><ol><li>교안의 예시 그대로입니다. “그것”이 가리킬 대상이 문맥에 없으면, 짐작하지 않고 되묻는 것이 맞습니다.</li><li>반대로 AI가 되묻지 않고 아무거나 골라 답했다면, 그쪽이 더 위험합니다.</li><li>업무 지시문에 “모호하면 먼저 질문하라”를 넣어 두면 이런 되묻기를 끌어낼 수 있습니다.</li></ol>' + say('doc', 'judge', '모르면 묻는 AI가, 아는 척하는 AI보다 일 잘하는 동료입니다.'),
 quiz=[dict(q='어텐션이 하는 일은?', o=['문장을 조각으로 자른다', '단어들이 서로를 얼마나 참고할지 점수를 매긴다', '단어 수를 센다'], a=1, why='문장 안 단어 사이의 연관 점수를 계산해 뜻을 문맥에 맞게 고칩니다.'),
       dict(q='“나는 배가 아파서 병원에 갔다”의 “배”의 뜻을 정하는 데 가장 큰 단서는?', o=['나는', '아파서 · 병원', '갔다'], a=1, why='“아파서 · 병원”이 신체 쪽 뜻을 가리킵니다.')]),
dict(id='s5', short='감성 분석', title='감성 분석 — 문장에서 기분을 읽기', concept='감성 분석', en='sentiment analysis', tag='세 갈래: 긍정 · 부정 · 중립',
 scenes=[('쪽지시험', '전체', '')], sim='감성 점수기',
 situation='고객 문의 수백 건 중 화가 난 고객부터 먼저 답하고 싶습니다. 사람이 다 읽지 않고 기분을 가려낼 수 있을까요?',
 why=dict(problem='많은 글에서 긍정 · 부정 · 중립을 빠르게 나눠야 합니다.', limit='“좋다”, “싫다” 같은 단어 목록으로 점수를 매기면 “좋기는 뭐가 좋아”나 반어법에서 거꾸로 판정합니다.', solution='토큰화 → 감정 값 계산 → 맥락 · 이전 대화 참고 → 감정에 맞는 응답, 교안의 4단계를 따릅니다. 단어만이 아니라 문맥을 함께 봅니다.', easy='단어 하나만 듣고 기분을 짐작하는 사람과, 말투와 앞뒤 상황까지 보는 사람의 차이입니다.'),
 talk=[('doc', 'think', '아래 문장 여섯 개를 “단어 목록 점수기”가 어떻게 판정하는지 보고, 틀린 것을 찾아보세요.'),
       ('robo', 'happy', '“좋다”가 들어 있으면 무조건 긍정이지!'),
       ('fly', 'arms', '“좋기는 뭐가 좋아”에도 “좋”이 들어 있어.')],
 panel_title='직접 해 보기 — 단어 목록 점수기 vs 사람의 판정',
 panel='<div id="snt"></div><div class="w-out" id="snto"></div>',
 explain='<p>교안은 감성 분석을 “대화 속 감정을 파악하는 핵심 기술”로 소개합니다. 예: “발표 망쳤어요” → 부정 감지 → “속상하셨겠네요” 같은 위로 응답, “어려운 상황에서 잘 대처했어요” → 긍정 감지 → 축하 응답. 간단한 코드로는 결과가 {label: POSITIVE, score: 0.99}처럼 나옵니다.</p><p>쓰이는 곳: 영화 리뷰 분석, 고객 만족도 자동 측정, 소셜미디어 브랜드 이미지 추적, 고객센터 불만 자동 탐지.</p>',
 interp='고객 문의를 감성으로 먼저 나누면 “부정 + 긴급” 건을 앞으로 당길 수 있습니다. 다만 자동 판정 결과를 그대로 고객 응대에 쓰기 전에 사람이 표본을 확인하세요.',
 limit='반어법 · 사투리 · 업계 은어 · 이모티콘은 판정을 쉽게 뒤집습니다. 점수 0.99도 “모델의 확신”이지 정답 보증이 아닙니다.',
 check=dict(title='스스로 점검', items=['토큰화와 형태소 분석의 차이를 한 문장으로 말할 수 있나요?', '코사인 유사도가 1, 0, −1일 때 뜻을 말할 수 있나요?', '“그것”을 쓰지 않고 지시문을 다시 쓸 수 있나요?'], ask='토큰화 → 임베딩 → 어텐션 → 감성 분석 순서를 우리 팀 고객 문의 예시로 설명해 줘.'),
 quiz=[dict(q='“좋기는 뭐가 좋아”를 단어 목록 점수기가 긍정으로 판정했다. 이유는?', o=['“좋”이라는 단어만 보고 문맥을 안 봐서', '문장이 짧아서', '마침표가 없어서'], a=0, why='단어 목록 방식은 반어법의 맥락을 보지 못합니다.'),
       dict(q='감성 분석 결과 score 0.99의 뜻은?', o=['99% 정답이 보장된다', '모델이 그 판정에 매우 확신한다', '문장의 99%가 긍정 단어다'], a=1, why='확신 정도일 뿐, 맞았다는 보증은 아닙니다.')]),
],
duel=dict(q='여섯 문장 짝이 같은 뜻인지, 단어 주머니로 볼까 의미 벡터로 볼까?', intro='같은 뜻 짝(요약해 ↔ 핵심만 알려 줘 등)과 다른 뜻 짝(재미있다 ↔ 지루하다 등)을 섞은 여섯 짝입니다. 겹침 · 유사도 0.5 이상이면 “같은 뜻”으로 판정합니다.',
 fly_pick='의미 벡터(임베딩) 유사도', fly_line='말이 달라도 뜻이 가까우면 같다고 봐야지.', robo_pick='단어 주머니 겹침', robo_line='같은 단어가 많으면 같은 뜻이지! 세기만 하면 돼!',
 metric='여섯 짝 중 맞힌 수', step=2,
 run='var P=[[0.2,0.92,1],[0.0,0.88,1],[0.5,0.18,0],[0.6,0.25,0],[0.0,0.81,1],[0.33,0.71,1]];var f=0,r=0;P.forEach(function(p){if((p[1]>=.5?1:0)===p[2])f++;if((p[0]>=.5?1:0)===p[2])r++;});return {fly:f,robo:r,flyTxt:f+"/6",roboTxt:r+"/6"};',
 announce='return "의미 벡터 "+r.fly+"짝, 단어 주머니 "+r.robo+"짝 맞힘이에요.";',
 verdict='return res==="F"?"초파리팀 승. 표현이 달라도 뜻이 가까운 짝을 의미 벡터가 잡아냈습니다. 단어 주머니는 “재미있다 ↔ 지루하다”를 같은 뜻으로, “요약해 ↔ 핵심만 알려 줘”를 다른 뜻으로 봤습니다.":res==="D"?"무승부.":"주판봇팀 승.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 토큰화</td><td>한국어는 형태소 · 부분 단어로 자른다</td><td>사용량 · 길이 한도는 토큰으로 센다</td></tr>'
 '<tr><td>2 Bag of Words</td><td>개수만 세면 뜻과 순서를 잃는다</td><td>키워드 검색이 놓치는 이유</td></tr>'
 '<tr><td>3 임베딩</td><td>뜻이 비슷하면 가까운 좌표, 코사인으로 비교</td><td>“같은 뜻 다른 말”을 묶는 검색 · 분류</td></tr>'
 '<tr><td>4 어텐션</td><td>주변 말을 보고 뜻을 정한다</td><td>지시문에 “그거” 대신 이름을 쓰기</td></tr>'
 '<tr><td>5 감성 분석</td><td>긍정 · 부정 · 중립, 맥락이 판정을 바꾼다</td><td>부정 문의를 먼저, 표본은 사람이 확인</td></tr></tbody></table></div>'
 '<p class="recap"><b>오해를 뒤집는 한 문장 —</b> AI는 글자를 읽지 않고 숫자의 거리와 방향을 계산합니다. 그래서 뜻이 가까운 말은 알아듣고, 지도에 없는 말과 모호한 말에서 헷갈립니다.</p>',
outro=[('doc', 'verdict', '말 → 조각 → 숫자 → 문맥에 맞춘 숫자. 이 순서를 알면 AI가 왜 알아듣고 왜 헷갈리는지 설명할 수 있습니다.'),
       ('robo', 'blush', '사과랑 컴퓨터가 멀다니… 애플은 어디 간 거야.'),
       ('fly', 'coffee', '“애플 주식”처럼 맥락을 주면 그때 회사가 돼.'),
       ('asst', 'proud', '저는 코사인으로 행복 ↔ 슬픔이 −1 나온 게 신기했어요.')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch03_prompt_basic.html">챕터 3 프롬프트 엔지니어링 기초</a>에서 이 숫자들을 원하는 쪽으로 움직이는 지시문 구조를 배웁니다.</p>',
gloss={'형태소': ('형태소', '용어', '뜻을 가진 가장 작은 말의 단위. “인공지능은” → 인공 · 지능 · 은.', 'morpheme', 's1'),
       '임베딩': ('임베딩', '용어', '단어를 뜻이 담긴 숫자 묶음(벡터)으로 바꾸는 일. 비슷한 뜻은 가까운 좌표.', 'embedding', 's3'),
       '코사인 유사도': ('코사인 유사도', '용어', '두 벡터의 방향이 얼마나 같은지. 1 같음 · 0 무관 · −1 반대.', 'cosine-similarity', 's3'),
       '어텐션': ('어텐션', '용어', '문장 안 단어들이 서로를 얼마나 참고할지 점수를 매기는 계산.', 'attention', 's4')},
facts=[('F1', '“인공지능은 사람의 말을 이해합니다.”는 공백 기준 4조각, 형태소 기준 10조각으로 나뉜다', '문헌 사실', 'p2', 's1', '실습 1 토큰화'),
       ('F2', 'Bag of Words는 단어 등장 횟수만 세어 텍스트를 숫자로 표현한다', '문헌 사실', 'p2', 's2', '실습 2 Bag of Words'),
       ('F3', '“요약해”와 “요약 부탁”의 코사인 유사도는 0.92로 매우 유사하다(교안 예시)', '문헌 사실', 'p2', 's3', '명령어 이해 과정'),
       ('F4', '“그것”과 “강아지”의 연관도는 0.8(교안 예시)', '문헌 사실', 'p2', 's4', '대화 맥락 이해 과정'),
       ('F5', '대항전 여섯 짝의 유사도 값은 설명용 예시다', '문헌 사실', 'notion', 's5', '')],
refs=[dict(id='p2', title='사전교육 2차 교안 「NLP 기초 — 인공지능이 언어를 이해하는 방법」(MODULE 01-02)', by='안상선'),
      dict(id='notion', title='디지털전환(DX)과 생성형 AI의 이해 (노션 강좌 안내)', by='안상선', URL='https://app.notion.com/p/mrobo2016/DX-AI-34017a4520ed80ddb8f4ee73dc6566c2')],
models=['의미 지도의 좌표는 교안 예시 벡터(2~3차원)를 그대로 쓴 설명용 값입니다.', '어텐션 점수는 교안의 “연관도 0.8” 예시를 바탕으로 만든 설명용 값입니다.', '단어 목록 점수기는 설명용 단순 모형입니다.', '대항전의 유사도 값은 설명용 예시입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
/* 단계 1: 토큰화 */
var TS=[['인공지능은 사람의 말을 이해합니다.',['인공지능은','사람의','말을','이해합니다.'],['인공','지능','은','사람','의','말','을','이해','합니다','.']],
 ['오늘 날씨가 좋네요! 산책 어때요?',['오늘','날씨가','좋네요!','산책','어때요?'],['오늘','날씨','가','좋','네요','!','산책','어때요','?']],
 ['나 배고픈데 근처 맛집 추천해줘?',['나','배고픈데','근처','맛집','추천해줘?'],['나','배고픈데','근처','맛집','추천해줘','?']]],ti=0,tm=0;
$('#tks').innerHTML=TS.map(function(t,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="'+(i===0)+'">'+t[0]+'</button>';}).join('');
function tk(){var t=TS[ti][tm+1];$('#tkout').innerHTML=t.map(function(x){return '<span class="ok">'+x+'</span>';}).join('');
 $('#tkn').innerHTML=(tm?'형태소 기준':'공백 기준')+' <b class="big">'+t.length+'</b>조각 · 다른 가위로는 '+TS[ti][2-tm].length+'조각'+(tm?' — 조사(은 · 의 · 을)와 문장부호가 따로 떨어졌습니다.':' — 조사가 단어에 붙어 있습니다.');
 $$('#tks .bt').forEach(function(b,i){b.setAttribute('aria-pressed',i===ti);});$$('#tkm .bt').forEach(function(b,i){b.setAttribute('aria-pressed',i===tm);});}
$$('#tks .bt').forEach(function(b){b.onclick=function(){ti=+b.dataset.i;tk();};});$$('#tkm .bt').forEach(function(b){b.onclick=function(){tm=+b.dataset.m;tk();};});tk();
/* 단계 2: Bag of Words */
var BP=[['영화가 정말 재미있다','영화가 정말 지루하다','반대 뜻'],['오늘 기분이 기쁘다','오늘 기분이 행복하다','비슷한 뜻'],['보고서를 요약해 줘','핵심만 알려 줘','같은 의도'],['개가 사람을 물었다','사람이 개를 물었다','다른 사건']],bi=0;
$('#bwp').innerHTML=BP.map(function(p,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="'+(i===0)+'">'+p[2]+'</button>';}).join('');
function bag(s){var o={};s.split(' ').forEach(function(w){o[w]=(o[w]||0)+1;});return o;}
function bow(){var p=BP[bi],a=bag(p[0]),b=bag(p[1]),ks={};Object.keys(a).concat(Object.keys(b)).forEach(function(k){ks[k]=1;});var all=Object.keys(ks),both=all.filter(function(k){return a[k]&&b[k];});
 $('#bwa').textContent='“'+p[0]+'”\n'+JSON.stringify(a).replace(/[{}"]/g,'').replace(/,/g,' · ');$('#bwb').textContent='“'+p[1]+'”\n'+JSON.stringify(b).replace(/[{}"]/g,'').replace(/,/g,' · ');
 var j=both.length/all.length;$('#bwo').innerHTML='함께 나온 단어 '+both.length+' ÷ 단어 종류 '+all.length+' = 겹침 <b class="big">'+j.toFixed(2)+'</b> · 실제 관계: <b>'+p[2]+'</b>'+(p[2]==='반대 뜻'&&j>=.5?' — 반대 뜻인데 절반 넘게 겹칩니다.':j===0&&p[2]!=='다른 사건'?' — 뜻은 가까운데 숫자로는 남남입니다.':p[2]==='다른 사건'?' — 순서를 버려 두 사건이 똑같아 보입니다.':'');
 $$('#bwp .bt').forEach(function(x,i){x.setAttribute('aria-pressed',i===bi);});}
$$('#bwp .bt').forEach(function(x){x.onclick=function(){bi=+x.dataset.i;bow();};});bow();
/* 단계 3: 의미 지도 */
var EW={'행복':[.2,.8],'기쁨':[.3,.7],'슬픔':[-.2,-.6],'사과':[.2,.8,.1],'오렌지':[.3,.7,.2],'컴퓨터':[-.5,-.1,.8]},sel=['행복','기쁨'];
$('#emw').innerHTML=Object.keys(EW).map(function(w){return '<button type="button" class="bt" data-w="'+w+'">'+w+'</button>';}).join('');
function cos(a,b){var n=Math.max(a.length,b.length),d=0,x=0,y=0;for(var i=0;i<n;i++){var p=a[i]||0,q=b[i]||0;d+=p*q;x+=p*p;y+=q*q;}return d/Math.sqrt(x*y);}
function emb(){var c=$('#emc'),r=c.getBoundingClientRect(),W=c.width=Math.max(280,r.width),H=c.height=260,g=c.getContext('2d'),cx=W/2,cy=H/2,s=Math.min(W,H)*.42;
 g.clearRect(0,0,W,H);g.strokeStyle='#d5dbe2';g.beginPath();g.moveTo(0,cy);g.lineTo(W,cy);g.moveTo(cx,0);g.lineTo(cx,H);g.stroke();g.font='13px sans-serif';
 Object.keys(EW).forEach(function(w){var v=EW[w],on=sel.indexOf(w)>=0,x=cx+v[0]*s,y=cy-v[1]*s;g.strokeStyle=on?'#0b7a86':'#c9d3da';g.lineWidth=on?3:1.5;g.beginPath();g.moveTo(cx,cy);g.lineTo(x,y);g.stroke();g.fillStyle=on?'#0b7a86':'#5b6874';g.beginPath();g.arc(x,y,5,0,7);g.fill();g.fillText(w+(v.length>2?' (3차원)':''),x+7,y-6);});
 var c2=cos(EW[sel[0]],EW[sel[1]]);$('#emo').innerHTML='“'+sel[0]+'” ↔ “'+sel[1]+'” 코사인 유사도 <b class="big">'+c2.toFixed(2)+'</b> · '+(c2>.8?'거의 같은 방향 — 비슷한 뜻':c2>.2?'조금 가까움':c2>-.2?'거의 무관':'반대 방향 — 반대 뜻');
 $$('#emw .bt').forEach(function(b){b.setAttribute('aria-pressed',sel.indexOf(b.dataset.w)>=0);});}
$$('#emw .bt').forEach(function(b){b.onclick=function(){var w=b.dataset.w;if(sel.indexOf(w)>=0)return;sel=[sel[1],w];emb();};});emb();window.addEventListener('resize',emb);
/* 단계 4: 어텐션 */
var AT=[{s:'그는 공원에서 강아지를 산책시켰다. 그것은 매우 귀여웠다.',w:['그는','공원에서','강아지를','산책시켰다','그것은','매우','귀여웠다'],q:{'그것은':[.03,.07,.8,.04,0,.02,.04],'귀여웠다':[.02,.04,.62,.05,.22,.05,0]}},
 {s:'나는 맛있는 배를 먹었다.',w:['나는','맛있는','배를','먹었다'],q:{'배를':[.08,.42,0,.5]}},
 {s:'나는 배가 아파서 병원에 갔다.',w:['나는','배가','아파서','병원에','갔다'],q:{'배가':[.1,0,.48,.34,.08]}}],ai=0,aw=null;
$('#ats').innerHTML=AT.map(function(a,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="'+(i===0)+'">'+a.s+'</button>';}).join('');
function att(){var a=AT[ai];if(!aw||!a.q[aw])aw=Object.keys(a.q)[0];
 $('#atw').innerHTML=a.w.map(function(w){var can=!!a.q[w];return '<button type="button" class="bt'+(w===aw?' primary':'')+'" data-w="'+w+'"'+(can?'':' disabled')+'>'+w+'</button>';}).join('');
 var q=a.q[aw],best=0;q.forEach(function(v,i){if(v>q[best])best=i;});
 $('#atbars').innerHTML=a.w.map(function(w,i){return w===aw?'':'<div class="w-row"><span style="min-width:90px">'+w+'</span><div style="flex:1;background:#eef2f6;border-radius:6px;height:14px"><i style="display:block;height:14px;border-radius:6px;background:'+(i===best?'#a35c00':'#9aa7b4')+';width:'+(q[i]*100)+'%"></i></div><b style="min-width:40px;text-align:right">'+q[i].toFixed(2)+'</b></div>';}).join('');
 var mean={'배를':'과일','배가':'신체'}[aw];$('#ato').innerHTML='“'+aw+'”가 가장 주목한 말: <b class="big">'+a.w[best]+'</b>'+(mean?' → 이 문장의 “배”는 <b>'+mean+'</b>':'');
 $$('#atw .bt').forEach(function(b){if(!b.disabled)b.onclick=function(){aw=b.dataset.w;att();};});$$('#ats .bt').forEach(function(b,i){b.setAttribute('aria-pressed',i===ai);});}
$$('#ats .bt').forEach(function(b){b.onclick=function(){ai=+b.dataset.i;aw=null;att();};});att();
/* 단계 5: 감성 */
var POS=['좋','재미','기쁘','행복','잘','축하','최고'],NEG=['싫','지루','망쳤','힘든','화','최악','별로'];
var SN=[['발표를 망쳤어요.','부정'],['어려운 상황에서도 잘 대처했어요!','긍정'],['오늘 정말 힘든 하루였어...','부정'],['좋기는 뭐가 좋아, 또 고장이야.','부정'],['배송은 3일 걸렸습니다.','중립'],['별로 기대 안 했는데 최고였어요!','긍정']],sv=SN.map(function(){return '';});
function lex(s){var p=0,n=0;POS.forEach(function(w){if(s.indexOf(w)>=0)p++;});NEG.forEach(function(w){if(s.indexOf(w)>=0)n++;});return p>n?'긍정':n>p?'부정':'중립';}
function snt(){var ok=0,hit=0;$('#snt').innerHTML=SN.map(function(s,i){var L=lex(s[0]);if(L===s[1])ok++;return '<div class="w-row"><span style="flex:1">'+s[0]+'</span><span class="tag">점수기: '+L+'</span><button type="button" class="bt" data-i="'+i+'">'+(sv[i]?'사람: '+s[1]+(L===s[1]?' ✓':' ✗ 점수기 틀림'):'사람 판정 보기')+'</button></div>';}).join('');
 sv.forEach(function(v,i){if(v)hit++;});$('#snto').innerHTML='단어 목록 점수기 정답 <b class="big">'+ok+'/6</b>'+(hit===6?' — 반어법(“좋기는 뭐가”)과 뒤집기(“별로 … 최고”)에서 틀렸습니다. 문맥을 봐야 하는 이유입니다.':' · 버튼을 눌러 사람 판정과 비교해 보세요.');
 $$('#snt .bt').forEach(function(b){b.onclick=function(){sv[+b.dataset.i]=1;snt();};});}
snt();
'''
)
