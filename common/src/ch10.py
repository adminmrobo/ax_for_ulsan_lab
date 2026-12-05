# 챕터 10 · 음악 생성 AI 이해 및 실습 — 사전교육 4차 교안(Suno 4단계 · Simple/Custom 모드 · 최적화 가이드 · 저장 4단계) + 10회차 실습 예시 프롬프트
PAGE = dict(
num='10', slug='music_ai', short='음악 생성', scene='slot',
title='음악 생성 AI 이해 및 실습', title_en='Music generation AI', subtitle='분위기 · 장르 · 빠르기 · 악기를 낱말로 적으면, 15~30초 배경음악이 나온다',
kicker='챕터 10 · 도구 실습 · 실습',
question='“‘잔잔한 하드록으로 신나게’라고 쓰면 AI는 어떤 노래를 만들까?”',
desc='공통과정 챕터 10 해설 — 빠르기(BPM)와 길이로 곡의 크기 재기, 분위기 · 장르 · 악기 · 빠르기 · 목소리로 음악 지시서 조립하기, 간단 모드와 가사 직접 쓰기 모드 고르기, 막연한 낱말을 구체적인 낱말로 바꾸기, 파일 형식 · 반복 길이 · 이용 범위 확인 후 발표 자료에 넣기.',
cover_alt='흰 바닥의 3D 작업대. 도구 실습 단계 챕터 10 장면으로 스피커와 악보대가 놓여 있다.',
hud='<b>챕터 10</b> · 음악 생성 — 끌어서 둘러보기',
intro='<p>챕터 9에서 그림 지시서를 뜯어봤다면, 오늘은 <b>귀로 듣는 결과물</b>입니다. 교안의 도구는 Suno이고, 실습 예시 지시서는 <b>“Indie electronic at 100 BPM in a minor key, …”</b>처럼 장르 · 빠르기 · 조성을 짧은 낱말로 나열합니다. 음악을 몰라도 됩니다. <b>분위기 · 장르 · 악기 · 빠르기 · 목소리</b> 다섯 가지만 정하면 지시서가 됩니다.</p>',
kpis=[('5요소', '분위기 · 장르 · 악기 · 빠르기 · 목소리'), ('2모드', '간단 모드 / 가사 직접 쓰기'), ('15~30초', '실습 목표 길이(테마 음악)'), ('2곡', '한 번 만들 때 나오는 후보 수')],
hero_talk=[('doc', 'front', '오늘은 작곡이 아니라 주문입니다. 무엇을 원하는지 낱말로 또렷하게 말하는 연습이에요.'),
           ('robo', 'happy', '“신나고 잔잔하고 웅장한 노래” 하나 부탁해!'),
           ('fly', 'arms', '셋이 서로 부딪혀. AI가 헷갈리면 어느 쪽도 아닌 노래가 나와.')],
first3=('음악 AI에 분위기 · 장르 · 악기 · 빠르기(BPM) · 목소리를 낱말로 적어 주면 짧은 곡을 만들어 줍니다. 가사를 직접 쓰면 구성까지 정할 수 있습니다.',
        '발표 · 교육 영상 · 행사에 맞는 배경음악을 찾느라 쓰던 시간을 줄이고, 우리 회사만의 테마 음악을 가질 수 있습니다.',
        '안전 교육 영상 배경음, 회의 시작 대기 음악, 사내 캠페인 노래를 만들고, 쓰기 전에 이용 범위를 확인합니다.'),
abbr=[('BPM', 'Beats Per Minute — 1분에 박자가 몇 번 오는지. 빠르기'), ('Verse · Chorus', '노래의 부분 이름. 절(이야기) · 후렴(반복되는 핵심)'), ('MP3 · WAV · MP4', '음악 파일 형식. 가벼움 · 원음 그대로 · 영상 포함')],
recap='챕터 4에서 음악 지시서를 처음 써 봤고, 챕터 9에서 “뼈대는 두고 하나씩 바꾸기”를 익혔습니다. 오늘은 그 방법을 소리에 씁니다.',
crew={'asst': '단계 1 발표', 'x1': '단계 1 질문', 'moa': '단계 2 발표', 'sia': '단계 3 발표', 'x2': '단계 4 질문', 'x3': '단계 5 먼저 눌러 보기'},
why=[('배경음악 찾기에 드는 시간', '맞는 분위기 · 길이의 음악을 찾고 이용 범위를 확인하는 데 시간이 많이 듭니다.'),
     ('낱말이 곧 결과', '음악은 말로 설명하기 어렵다고 느끼지만, 다섯 가지 낱말이면 원하는 쪽으로 꽤 가깝게 갑니다.'),
     ('귀로 하는 비교', '두 후보를 같은 기준으로 들어 보고 고르는 습관이 그림 · 글 비교와 똑같이 필요합니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 4(음악 지시서 첫 경험) + 챕터 9(하나씩 바꾸기) → <b>챕터 10(음악 지시서 조립 · 모드 · 다듬기)</b> → 챕터 11(발표 자료에 배경음 넣기) → 챕터 12(그림 · 문서 · 소리 잇기) → 챕터 14(저작권 · 윤리)</p>',
why_say=('moa', 'sparkle', '안전 구호를 후렴에 넣은 노래라니, 아침 조회가 기다려지겠어요!'),
steps=[
dict(id='s1', short='빠르기와 길이', title='곡의 크기 재기 — 빠르기(BPM)와 길이로 박 · 마디 세기', concept='템포와 곡 길이', en='tempo and track length', tag='교안: 템포 범위 제시(BPM 90-100)',
 scenes=[('조별발표', '주판봇팀', '하루'), ('질문', '초파리팀', 'X1')], sim='BPM · 길이 슬라이더와 박자 듣기',
 situation='안전 교육 영상의 첫 장면 20초에 깔 음악이 필요합니다. 지시서에 “빠르게”라고만 쓸까요, 숫자로 쓸까요? 20초 동안 박자는 몇 번 칠까요?',
 why=dict(problem='“빠르게 · 느리게”는 사람마다 기준이 다릅니다. AI도 마찬가지라 결과가 들쭉날쭉합니다.', limit='음악 용어를 몰라서 숫자로 말하기를 피하면, 원하는 빠르기를 맞추기 어렵습니다.', solution='빠르기는 <b>BPM(1분에 박자 수)</b> 하나로 말할 수 있습니다. 교안도 “BPM(90-100)을 직접 명시”하라고 합니다. 길이 × BPM ÷ 60 = 박 개수, 박 4개 = 1마디로 곡의 크기를 셉니다.', easy='걷는 속도를 “빨리”가 아니라 “1분에 100걸음”으로 말하는 것과 같습니다.'),
 talk=[('asst', 'board', '슬라이더로 BPM과 길이를 정하면 박 개수와 마디 수가 나와요. “박자 듣기”로 실제 빠르기도 들어 보세요.'),
       ('x1', 'hint', '100 BPM이면 1초에 박자가 몇 번이에요?'),
       ('robo', 'calc', '100 ÷ 60 = 1.67번! 20초면 33.3박!'),
       ('fly', 'point', '마디로 세면 33.3 ÷ 4 = 8.3마디. 영상 길이에 딱 맞추려면 나중에 잘라 쓰면 돼.')],
 panel_title='직접 해 보기 — 빠르기와 길이 정하기 (소리는 버튼을 눌렀을 때만 납니다)',
 panel='<div class="w-row"><span class="sl">BPM</span><input type="range" id="bpm" min="60" max="160" step="5" value="100"><b id="bpmv">100</b></div><div class="w-row"><span class="sl">길이(초)</span><input type="range" id="sec" min="10" max="30" step="1" value="20"><b id="secv">20</b></div><div id="bpd" style="display:flex;flex-wrap:wrap;gap:4px;margin:8px 0" aria-label="박 표시"></div><div class="w-row"><button type="button" class="bt" id="bpp">▶ 박자 듣기 (4마디)</button></div><div class="w-out" id="bpo"></div>',
 explain='<p>계산은 한 줄입니다. <b>박 개수 = 길이(초) × BPM ÷ 60</b>, <b>마디 수 = 박 개수 ÷ 4</b>(4박 노래 기준). 20초 × 100 ÷ 60 = 33.3박 = 8.3마디입니다. 30초 × 120 ÷ 60 = 60박 = 15마디입니다.</p><p>업무용으로는 대략 이렇게 고릅니다(설명용 기준): 70~90은 차분한 설명 영상, 90~110은 발표 배경, 110 이상은 행사 · 홍보 영상. 교안의 “BPM 90-100”처럼 범위로 써도 됩니다.</p>',
 interp='지시서에 “Upbeat” 같은 느낌 낱말과 “100 BPM” 같은 숫자를 함께 쓰세요. 느낌은 분위기를, 숫자는 빠르기를 잡아 줍니다.',
 limit='AI가 정확히 그 BPM으로 만든다는 보장은 없습니다. 결과를 들어 보고 박자가 너무 빠르거나 느리면 숫자를 10 정도 바꿔 다시 만듭니다.',
 quiz=[dict(q='30초 길이, 120 BPM 곡의 박 개수는?', o=['40박', '60박', '120박'], a=1, why='30 × 120 ÷ 60 = 60박입니다.'),
       dict(q='“빠르게” 대신 지시서에 쓰면 좋은 것은?', o=['“아주아주 빠르게”', '“Upbeat, 120 BPM”처럼 느낌 낱말 + 숫자', '아무것도 안 쓴다'], a=1, why='느낌 낱말과 BPM 숫자를 함께 쓰면 빠르기가 또렷해집니다.')]),
dict(id='s2', short='지시서 조립', title='음악 지시서 조립 — 다섯 요소를 하나씩, 서로 부딪히지 않게', concept='음악 프롬프트 구성', en='building a music prompt', tag='교안: 분위기 · 장르 · 길이와 구조 · 생성과 선택 4단계',
 scenes=[('조별발표', '초파리팀', '모아'), ('반론', '주판봇팀', '주판봇')], sim='다섯 요소 고르기 + 충돌 검사',
 situation='모아가 신제품 홍보 영상 배경음 지시서를 만들려 합니다. 분위기 · 장르 · 악기 · 빠르기 · 목소리를 하나씩 고르는데, 주판봇이 “잔잔한(Calm)”과 “하드록(Hard rock)”을 같이 넣자고 합니다.',
 why=dict(problem='원하는 것을 다 넣으면 낱말끼리 부딪힙니다. 교안도 “‘잔잔한’과 ‘하드록’처럼 서로 모순되는 키워드는 AI에게 혼란을 준다”고 경고합니다.', limit='부딪히는 지시서는 어느 쪽도 아닌 애매한 곡을 만들고, 무엇을 고쳐야 할지도 알기 어렵습니다.', solution='요소마다 <b>하나만</b> 고르고, 고른 것끼리 어울리는지 확인합니다. 교안의 4단계(분위기 → 장르와 악기 → 빠르기와 구조 → 생성과 선택) 순서대로 채우면 빠지는 것이 없습니다.', easy='식당 주문서에 “매운맛 · 순한맛” 둘 다 체크하면 주방이 곤란한 것과 같습니다.'),
 talk=[('moa', 'guide', '요소마다 하나씩 눌러 보세요. 아래에 영어 지시서가 만들어지고, 부딪히는 짝이 있으면 빨갛게 알려 줘요.'),
       ('robo', 'happy', 'Calm에 Hard rock, 120 BPM까지! 다 넣으면 다 되겠지?'),
       ('fly', 'magnify', '충돌 두 개. 잔잔한데 하드록이고, 잔잔한데 120 BPM이야.'),
       ('doc', 'judge', '요소 다섯이 다 차고 충돌이 0이면, 그 지시서는 일단 합격입니다.')],
 panel_title='직접 해 보기 — 요소마다 하나씩 고르기',
 panel='<div id="mb"></div><div class="promptbox" id="mbp" style="margin-top:8px"></div><div class="w-out" id="mbo"></div>',
 explain='<p>교안의 4단계와 오늘의 다섯 요소를 맞춰 보면 이렇습니다.</p><div class="tbl"><table><thead><tr><th>교안 단계</th><th>오늘 고르는 요소</th><th>예</th></tr></thead><tbody><tr><td>① 분위기 및 감정(Mood)</td><td>분위기</td><td>Uplifting, Calm, Energetic</td></tr><tr><td>② 장르 및 악기(Genre)</td><td>장르 · 악기</td><td>Indie electronic, Soft piano</td></tr><tr><td>③ 길이 및 구조(Structure)</td><td>빠르기 · 목소리</td><td>100 BPM, Female vocals</td></tr><tr><td>④ 생성 및 선택(Select)</td><td>두 후보 비교</td><td>단계 4</td></tr></tbody></table></div><p>실습 예시 지시서 “Indie electronic at 100 BPM in a minor key, …”도 장르 · 빠르기 · 조성(minor key, 단조 — 조금 어두운 느낌)을 쉼표로 나열한 같은 모양입니다.</p>',
 interp='팀 지시서 틀을 “[분위기], [장르], [악기], [BPM], [목소리]”로 정해 두세요. 빈 곳만 채우면 누구나 같은 품질의 지시서를 씁니다.',
 limit='충돌 규칙은 대표적인 예만 담았습니다. 어울림은 결국 들어 보고 판단합니다.',
 quiz=[dict(q='교안이 “AI에게 혼란을 준다”고 한 예는?', o=['Uplifting + Acoustic pop', '잔잔한(Calm) + 하드록(Hard rock)', 'Soft piano + 80 BPM'], a=1, why='서로 모순되는 분위기 낱말은 AI를 헷갈리게 합니다.'),
       dict(q='음악 지시서의 다섯 요소가 아닌 것은?', o=['분위기', '빠르기(BPM)', '파일 크기'], a=2, why='다섯 요소는 분위기 · 장르 · 악기 · 빠르기 · 목소리입니다.')]),
dict(id='s3', short='두 가지 모드', title='간단 모드냐 가사 직접 쓰기냐 — 상황에 맞게 고르기', concept='Simple 모드와 Custom 모드', en='simple mode vs custom mode', tag='교안: Suno AI 음악 생성 방식 비교',
 scenes=[('조별발표', '초파리팀', '시아'), ('질문', '주판봇팀', 'X2')], sim='상황 여섯 개 분류 + 가사 구성 꼬리표',
 situation='회의 대기 음악, 안전 구호 노래, 창립 기념 노래… 만들 곡이 여섯 개입니다. 어떤 것은 분위기만 정하면 되고, 어떤 것은 가사를 직접 써야 합니다.',
 why=dict(problem='모든 곡에 가사를 직접 쓰면 시간이 오래 걸리고, 반대로 꼭 들어가야 할 구호가 있는데 간단 모드로 만들면 구호가 빠집니다.', limit='모드를 잘못 고르면 다시 만드는 횟수가 늘어납니다.', solution='교안의 구분대로 고릅니다. <b>간단 모드(Simple)</b>는 장르 · 빠르기 · 악기 같은 느낌만 적고 가사는 AI에게 맡기거나 연주곡으로 만듭니다. <b>직접 쓰기 모드(Custom)</b>는 내가 쓴 가사에 <b>[Verse] [Chorus]</b> 같은 구성 꼬리표를 붙여 구성을 정합니다.', easy='간단 모드는 “알아서 맛있게”, 직접 쓰기 모드는 “이 재료로 이 순서대로”입니다.'),
 talk=[('sia', 'explain', '상황마다 “간단”이나 “직접 쓰기”를 눌러 보세요. 꼭 들어가야 하는 말이 있으면 직접 쓰기예요.'),
       ('x2', 'hint', '구성 꼬리표는 한국어 가사에도 쓸 수 있어요?'),
       ('sia', 'smile', '네, 꼬리표는 대괄호 안 영어로, 가사는 한국어로 써도 돼요. 교안 예시도 “[Verse] 봄바람 같은…”이에요.'),
       ('robo', 'meh', '다 간단 모드로 하면 편할 텐데…'),
       ('fly', 'clip', '안전 구호가 빠진 안전 노래는 그냥 노래야.')],
 panel_title='직접 해 보기 — 상황 분류와 가사 구성',
 panel='<div id="md"></div><div class="w-out" id="mdo"></div><h4 style="margin:12px 0 4px">직접 쓰기 모드 예 — 안전 구호 노래(설명용 가사)</h4><div class="chipset" id="ly"></div><div class="promptbox" id="lyp" style="margin-top:6px;white-space:pre-line"></div>',
 explain='<p>교안의 비교를 한 줄씩 옮기면: 간단 모드는 “스타일 및 분위기 중심 · 가사 자동 생성 · 빠른 아이디어 스케치”, 직접 쓰기 모드는 “가사 및 구조 직접 지정 · 보컬 멜로디 매칭 · 디테일한 통제”입니다.</p><p>구성 꼬리표는 노래의 뼈대입니다. [Intro] 시작 → [Verse] 이야기 → [Chorus] 반복되는 핵심 → [Outro] 마무리. 꼭 남기고 싶은 말은 <b>[Chorus]</b>에 넣고 두 번 반복하세요. 사람도 AI도 반복되는 곳을 가장 또렷하게 기억합니다.</p>',
 interp='아이디어 단계에서는 간단 모드로 장르를 빠르게 들어 보고, 방향이 정해지면 직접 쓰기 모드로 가사와 구성을 고정하는 순서가 시간을 아낍니다.',
 limit='AI 보컬은 한국어 발음이 어색할 때가 있습니다. 중요한 구호는 짧고 또박또박한 낱말로 쓰고, 결과를 꼭 들어 확인하세요.',
 quiz=[dict(q='“안전 구호를 후렴에 넣은 캠페인 노래”에 알맞은 모드는?', o=['간단 모드', '직접 쓰기 모드(가사 + 구성 꼬리표)', '아무 모드나 같다'], a=1, why='꼭 들어가야 할 말이 있으면 가사를 직접 씁니다.'),
       dict(q='꼭 기억시키고 싶은 문장은 어디에 넣는 것이 좋을까?', o=['[Intro]에 한 번', '[Chorus]에 넣고 반복', '[Outro]에만'], a=1, why='후렴은 반복되므로 가장 또렷하게 남습니다.')]),
dict(id='s4', short='낱말 다듬기', title='막연한 낱말을 구체적인 낱말로 — 그리고 두 후보 비교', concept='음악 프롬프트 최적화', en='refining a music prompt', tag='교안: Suno AI 프롬프트 최적화 가이드',
 scenes=[('조별발표', '주판봇팀', '주판봇'), ('질문', '초파리팀', 'X2')], sim='막연한 낱말 → 구체 낱말 바꾸기 + 두 후보 듣기 기준',
 situation='첫 결과가 “그냥 그런” 곡입니다. 지시서를 보니 “Guitar, fast, nice song”뿐입니다. 어디부터 고칠까요?',
 why=dict(problem='“Guitar” “nice” 같은 넓은 낱말은 AI가 고를 수 있는 범위가 너무 넓어서 평범한 결과가 나옵니다.', limit='막연한 지시서를 그대로 둔 채 “다시 생성”만 누르면 비슷하게 평범한 곡만 반복됩니다.', solution='교안의 최적화 가이드대로 <b>악기는 연주법까지</b>(Guitar → Acoustic guitar arpeggio), <b>빠르기는 숫자로</b>(fast → 120 BPM), <b>분위기는 한 방향으로</b> 씁니다. 그리고 한 번 만들 때 나오는 <b>두 후보</b>를 같은 기준으로 들어 비교합니다.', easy='“밥 주세요”보다 “김치찌개, 덜 맵게, 공깃밥 하나”가 원하는 상이 나옵니다.'),
 talk=[('robo', 'chart', '막연한 낱말 네 개를 눌러 구체적으로 바꿔 볼게. 바꿀 때마다 구체성 점수가 올라가!'),
       ('x2', 'hint', '두 후보는 무엇을 기준으로 골라요?'),
       ('asst', 'ledger', '네 가지예요. 분위기가 맞나 · 길이가 맞나 · 가사가 또렷한가 · 끝이 자연스러운가.'),
       ('fly', 'point', '끝이 뚝 끊기는 곡은 발표 배경으로 쓰기 어려워. 끝맺음을 꼭 들어 봐.')],
 panel_title='직접 해 보기 — 낱말 바꾸기와 두 후보 고르기',
 panel='<div id="sp"></div><div class="promptbox" id="spp" style="margin-top:8px"></div><div class="w-out" id="spo"></div><h4 style="margin:12px 0 4px">두 후보 듣기 기준 (설명용)</h4><div id="tk"></div><div class="w-out" id="tko"></div>',
 explain='<p>교안의 최적화 가이드 네 가지: ① 상충하는 스타일 피하기 ② 원하는 분위기의 참고 스타일 1~2개 언급 ③ 악기 · 리듬 구체화(“Acoustic Guitar Arpeggio”) ④ 템포 범위 제시(BPM 90-100).</p><p>②의 참고 스타일은 특정 가수 이름보다 <b>“1980s city pop”, “cinematic orchestral”처럼 장르 · 시대 · 쓰임새 낱말</b>로 쓰는 편이 안전합니다. 서비스에 따라 실존 가수 이름을 지시서에서 막기도 하고, 특정인의 목소리를 흉내 낸 결과는 권리 문제가 생길 수 있습니다(챕터 14).</p>',
 interp='다시 만들 때는 챕터 9의 리믹스처럼 <b>한 번에 한 낱말만</b> 바꾸세요. 무엇 때문에 좋아졌는지 알아야 팀 지시서 틀에 반영할 수 있습니다.',
 limit='후보 점수는 설명용 예시입니다. 실제로는 팀원 두세 명이 같은 기준으로 듣고 다수결로 고르면 한 사람의 취향에 덜 치우칩니다.',
 quiz=[dict(q='“Guitar”를 구체적으로 바꾼 것은?', o=['Nice guitar', 'Acoustic guitar arpeggio', 'Guitar guitar'], a=1, why='교안은 악기 연주법까지 묘사하라고 합니다.'),
       dict(q='발표 배경음 후보를 고를 때 꼭 들어 볼 곳은?', o=['처음 3초만', '끝맺음(뚝 끊기는지)', '중간 아무 곳'], a=1, why='배경음은 끝이 자연스러워야 발표 흐름이 끊기지 않습니다.')]),
dict(id='s5', short='저장 · 적용', title='저장하고 넣기 — 파일 형식 · 반복 길이 · 이용 범위', concept='생성 음악의 실무 적용', en='exporting and using generated music', tag='교안: 미리듣기 · 파일 형식 · 배경음악 삽입 · 라이선스 4단계',
 scenes=[('조별발표', '초파리팀', '초파리'), ('질문', '주판봇팀', 'X3')], sim='용도별 파일 형식 + 반복 횟수 계산 + 이용 범위 점검',
 situation='고른 곡(30초)을 10장짜리 발표 자료 배경음으로 넣으려 합니다. 장마다 20초씩 넘긴다면 곡을 몇 번 반복해야 할까요? 파일은 무엇으로 받을까요?',
 why=dict(problem='형식을 잘못 받으면 발표 도구에 안 들어가거나 음질이 떨어지고, 길이를 안 맞추면 발표 중간에 음악이 끊깁니다.', limit='무엇보다 이용 범위(상업적 이용 가능 여부)를 확인하지 않으면 외부 행사 · 홍보에 쓴 뒤 문제가 됩니다.', solution='교안의 4단계대로 <b>미리듣기 · 선택 → 파일 형식 → 배경음악 넣기 → 라이선스 확인</b>. 길이는 “발표 전체 길이 ÷ 곡 길이”를 올림해서 반복 횟수를 정합니다.', easy='이사할 때 짐 상자 크기(형식), 몇 번 나를지(반복), 주차 허가(이용 범위)를 미리 확인하는 것과 같습니다.'),
 talk=[('fly', 'clip', '용도마다 형식을 골라 봐. 발표엔 가벼운 MP3, 영상 편집엔 원음 그대로인 WAV, 바로 올릴 영상엔 MP4.'),
       ('x3', 'hint', '10장 × 20초 = 200초인데 곡이 30초면요?'),
       ('robo', 'calc', '200 ÷ 30 = 6.67… 올림해서 7번 반복!'),
       ('doc', 'scale', '마지막 반복은 중간에 끝나니, 페이드아웃(점점 작게)을 넣으세요. 그리고 이용 범위는 쓰는 날의 약관으로 확인합니다.')],
 panel_title='직접 해 보기 — 형식 고르기, 반복 계산, 이용 범위 점검',
 panel='<div id="fm"></div><div class="w-out" id="fmo"></div><h4 style="margin:12px 0 4px">반복 횟수 계산</h4><div class="w-row"><span class="sl">슬라이드 수</span><input type="range" id="lpn" min="3" max="30" step="1" value="10"><b id="lpnv">10</b>장</div><div class="w-row"><span class="sl">장당 초</span><input type="range" id="lps" min="5" max="60" step="5" value="20"><b id="lpsv">20</b>초</div><div class="w-row"><span class="sl">곡 길이</span><input type="range" id="lpt" min="15" max="60" step="5" value="30"><b id="lptv">30</b>초</div><div class="w-out" id="lpo"></div><h4 style="margin:12px 0 4px">쓰기 전 점검</h4><div id="lc"></div><div class="w-out" id="lco"></div>',
 explain='<p>교안의 파일 형식 안내: “오디오 전용(MP3, WAV) 또는 영상 포함(MP4) 중 용도에 맞는 파일 형식을 선택해 다운로드.” 받은 파일은 PPT · Gamma · 영상 편집 도구에 불러와 배경음악으로 넣습니다(챕터 11).</p><p>이용 범위는 서비스 · 요금제(무료/유료)에 따라 다르고 바뀔 수 있습니다. 교안도 “사용 중인 플랜에 따른 상업적 이용 가능 범위를 확인”하라고 합니다. 그래서 <b>곡 파일 + 지시서 원문 + 만든 날짜 · 도구 · 요금제</b>를 함께 보관합니다(챕터 9의 그림 보관 규칙과 같습니다).</p>',
 interp='팀 음악 폴더 규칙: 파일 이름에 용도와 길이를 넣고(예: 안전교육_배경_30초.mp3), 옆에 지시서와 약관 확인 날짜를 적은 메모를 둡니다.',
 limit='이 점검은 법률 자문이 아닙니다. 외부 광고 · 판매용으로 쓸 곡은 회사 법무 · 홍보 담당과 확인하세요.',
 check=dict(title='스스로 점검', items=['지시서에 분위기 · 장르 · 악기 · 빠르기(BPM) · 목소리 다섯 요소가 있나요?', '서로 부딪히는 낱말(잔잔한 + 하드록 등)을 뺐나요?', '꼭 들어갈 말이 있으면 직접 쓰기 모드로 [Chorus]에 넣었나요?', '두 후보를 같은 기준(분위기 · 길이 · 가사 · 끝맺음)으로 비교했나요?', '용도에 맞는 형식으로 받고, 이용 범위와 만든 날짜를 기록했나요?'], ask='아래 상황에 맞는 음악 생성 지시서를 분위기 · 장르 · 악기 · 빠르기(BPM) · 목소리 다섯 요소로 나눠 영어로 써 주고, 서로 부딪히는 낱말이 없는지 확인해 줘. 상황: [용도 · 길이 · 듣는 사람]'),
 quiz=[dict(q='10장 × 20초 발표에 30초 곡을 깔면 몇 번 반복해야 끊기지 않을까?', o=['6번', '7번', '10번'], a=1, why='200 ÷ 30 = 6.67이므로 올림해서 7번입니다.'),
       dict(q='영상 편집 도구에서 음질을 그대로 살리고 싶을 때 받을 형식은?', o=['WAV', 'MP4', '형식은 상관없다'], a=0, why='WAV는 압축하지 않은 원음 형식입니다.')]),
],
duel=dict(q='장르 비교 실험 — 가사는 그대로 두고 장르만 바꾸기냐, 한꺼번에 다 바꾸기냐?', intro='교안의 보너스 과제(“동일한 가사나 프롬프트를 유지한 채 장르만 변경하여 2가지 버전 비교”)를 두 팀이 다른 방식으로 해 봅니다. 결과를 비교해서 무엇을 배웠는지 말할 수 있는 정도(비교 가능도, 100점 만점)를 잽니다. 단계 2의 지시서 점수와 단계 3의 분류 점수를 그대로 씁니다.',
 fly_pick='가사 · 빠르기 고정, 장르만 바꾸기', fly_line='Jazz냐 EDM이냐만 다르면, 차이는 장르 때문이야.', robo_pick='가사 · 빠르기 · 장르 다 바꾸기', robo_line='다 바꿔야 확 다른 두 곡이 나오지!',
 metric='비교 가능도(점)', step=3,
 run='var a=window.MBN?window.MBN():0,b=window.MDN?window.MDN():0;var fly=Math.min(95,40+a*6+b*4),robo=35;return {fly:fly,robo:robo,flyTxt:fly+"점",roboTxt:robo+"점"};',
 announce='return "장르만 바꾸기 "+r.fly+"점, 다 바꾸기 "+r.robo+"점(설명용 값).";',
 verdict='return res==="F"?"초파리팀 승. 하나만 바꾸면 두 곡의 차이를 그 하나로 설명할 수 있습니다.":res==="D"?"무승부. 단계 2 · 3을 더 진행해 보세요.":"주판봇팀 승. 단계 2의 지시서 조립이 아직 덜 됐네요.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 빠르기와 길이</td><td>박 = 초 × BPM ÷ 60, 마디 = 박 ÷ 4</td><td>“Upbeat, 100 BPM”처럼 느낌 + 숫자</td></tr>'
 '<tr><td>2 지시서 조립</td><td>분위기 · 장르 · 악기 · 빠르기 · 목소리, 하나씩, 충돌 0</td><td>팀 지시서 틀 다섯 자리</td></tr>'
 '<tr><td>3 두 가지 모드</td><td>느낌만 → 간단 / 꼭 들어갈 말 → 직접 쓰기 + [Chorus]</td><td>스케치는 간단, 확정은 직접 쓰기</td></tr>'
 '<tr><td>4 낱말 다듬기</td><td>연주법 · 숫자 · 한 방향, 두 후보는 같은 기준으로</td><td>분위기 · 길이 · 가사 · 끝맺음</td></tr>'
 '<tr><td>5 저장 · 적용</td><td>형식 → 반복(올림) → 페이드아웃 → 이용 범위</td><td>곡 + 지시서 + 날짜 · 도구 · 요금제 함께 보관</td></tr></tbody></table></div>'
 '<p class="recap"><b>오해를 뒤집는 한 문장 —</b> 음악을 몰라도 음악 AI를 쓸 수 있습니다. 필요한 것은 악보가 아니라 또렷한 낱말 다섯 개입니다.</p>',
outro=[('doc', 'verdict', '오늘 만든 테마 음악은 챕터 11의 발표 자료 배경음으로, 챕터 12에서는 그림 · 문서와 이어 붙입니다.'),
       ('robo', 'blush', '잔잔한 하드록은… 다음 생에 만들게.'),
       ('fly', 'coffee', '대신 Calm lo-fi, 80 BPM이면 회의 대기 음악으로 딱이야.'),
       ('sia', 'proud', '안전 구호, 후렴에 두 번 넣었어요.'),
       ('moa', 'cheer', '아침 조회 음악으로 틀어 볼래요!'),
       ('asst', 'proud', '숫자 정리: 요소 5개, 모드 2개, 후보 2곡, 반복은 올림!'),
       ('x1', 'hint', '100 BPM, 손뼉으로 따라 쳐 봤어요.'), ('x2', 'hint', '끝맺음 기준이 제일 유용했어요.'), ('x3', 'hint', '7번 반복에 페이드아웃, 기억할게요.')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch11_slides_ai.html">챕터 11 프리젠테이션 자동화와 AI</a>에서 오늘 만든 그림과 음악을 발표 자료에 넣습니다.</p>',
gloss={'BPM': ('BPM', '용어', '1분에 박자가 몇 번 오는지. 곡의 빠르기를 숫자로 말하는 방법.', 'bpm', 's1'),
       '구성 꼬리표': ('구성 꼬리표', '용어', '[Verse] [Chorus]처럼 가사 앞에 붙여 노래의 부분을 정하는 표시.', 'structure-tag', 's3'),
       '페이드아웃': ('페이드아웃', '용어', '소리를 점점 작게 해서 자연스럽게 끝내는 것.', 'fade-out', 's5')},
facts=[('F1', '교안은 음악 지시 4단계를 분위기 및 감정 · 장르 및 악기 · 길이 및 구조 · 생성 및 선택으로 제시한다', '문헌 사실', 'p4', 's2', 'AI에게 원하는 곡을 지시하는 4단계 프로세스'),
       ('F2', '교안은 ‘잔잔한’과 ‘하드록’처럼 모순되는 키워드가 AI에게 혼란을 준다고 경고한다', '문헌 사실', 'p4', 's2', '상충하는 스타일 피하기'),
       ('F3', '교안은 간단 모드(스타일 중심)와 직접 쓰기 모드(가사 및 구조 지정)를 비교한다', '문헌 사실', 'p4', 's3', 'Suno AI 음악 생성 방식 비교'),
       ('F4', '교안은 템포를 BPM(90-100)처럼 직접 명시하라고 한다', '문헌 사실', 'p4', 's1', '템포 범위 제시'),
       ('F5', '실습 예시 지시서는 “Indie electronic at 100 BPM in a minor key”로 시작한다', '문헌 사실', 'n10', 's2', ''),
       ('F6', '대항전 점수와 후보 점수는 설명용 값이다', '문헌 사실', 'p4', 's4', '')],
refs=[dict(id='n10', title='공통과정 10회차 실습 자료 — 음악 생성 예시 지시서', by='안상선'),
      dict(id='p4', title='사전교육 4차 교안 「다양한 생성형 AI 도구 및 프롬프트를 활용한 강의 콘텐트 만들기」(MODULE 02-01)', by='안상선')],
models=['박자 듣기는 브라우저에서 만든 단순한 박 소리이며, 음악 AI의 결과가 아닙니다.', '빠르기별 용도 기준과 충돌 규칙은 설명용 예시입니다.', '후보 점수와 대항전 점수는 설명용 값입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
/* 단계 1 */
var AC=null,tm=null,bi=0;
function bp(){var b=+$('#bpm').value,s=+$('#sec').value,beats=s*b/60,bars=beats/4;$('#bpmv').textContent=b;$('#secv').textContent=s;
 var n=Math.min(64,Math.round(beats));$('#bpd').innerHTML=Array.apply(null,Array(n)).map(function(_,i){return '<span data-b="'+i+'" style="width:14px;height:14px;border-radius:50%;background:'+(i%4===0?'#0f766e':'#cfd8df')+';display:inline-block"></span>';}).join('');
 $('#bpo').innerHTML=s+'초 × '+b+' ÷ 60 = <b class="big">'+beats.toFixed(1)+'</b>박 → 4박 마디 <b>'+bars.toFixed(1)+'</b>개. '+(b<90?'느림: 차분한 설명 영상':b<=110?'보통: 발표 배경':'빠름: 행사 · 홍보 영상')+' (설명용 기준)';}
function stop(){if(tm){clearInterval(tm);tm=null;}$('#bpp').textContent='▶ 박자 듣기 (4마디)';$$('#bpd span').forEach(function(d){d.style.outline='';});}
function tick(){var b=+$('#bpm').value;var d=$$('#bpd span');d.forEach(function(x){x.style.outline='';});if(d[bi%d.length])d[bi%d.length].style.outline='3px solid #f59e0b';
 if(AC){var o=AC.createOscillator(),g=AC.createGain();o.frequency.value=bi%4===0?880:600;g.gain.setValueAtTime(0.2,AC.currentTime);g.gain.exponentialRampToValueAtTime(0.001,AC.currentTime+0.08);o.connect(g);g.connect(AC.destination);o.start();o.stop(AC.currentTime+0.09);}
 bi++;if(bi>=16)stop();}
$('#bpp').onclick=function(){if(tm){stop();return;}try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();}catch(e){AC=null;}bi=0;$('#bpp').textContent='■ 멈추기';tick();tm=setInterval(tick,60000/(+$('#bpm').value));};
$('#bpm').oninput=function(){stop();bp();};$('#sec').oninput=function(){stop();bp();};bp();
/* 단계 2 */
var MB=[['분위기',['Uplifting','Calm','Energetic','Melancholic']],['장르',['Indie electronic','Acoustic pop','Lo-fi','Hard rock','Orchestral']],['악기',['Acoustic guitar arpeggio','Soft piano','Bright synths','Strong bass']],['빠르기',['70 BPM','100 BPM','120 BPM']],['목소리',['Instrumental','Female vocals','Male vocals']]],ms=[-1,-1,-1,-1,-1];
function mv(i){return ms[i]<0?'':MB[i][1][ms[i]];}
function conflicts(){var c=[],m=mv(0),g=mv(1),t=mv(3),k=mv(2);
 if(m==='Calm'&&g==='Hard rock')c.push('Calm + Hard rock');if(m==='Calm'&&t==='120 BPM')c.push('Calm + 120 BPM');if(m==='Energetic'&&t==='70 BPM')c.push('Energetic + 70 BPM');if(g==='Lo-fi'&&t==='120 BPM')c.push('Lo-fi + 120 BPM');if(g==='Hard rock'&&k==='Soft piano')c.push('Hard rock + Soft piano');return c;}
function mb(){$('#mb').innerHTML=MB.map(function(r,i){return '<div class="w-row" style="flex-wrap:wrap"><span class="sl">'+r[0]+'</span>'+r[1].map(function(o,j){return '<button type="button" class="bt'+(ms[i]===j?' good':'')+'" data-i="'+i+'" data-j="'+j+'">'+o+'</button>';}).join('')+'</div>';}).join('');
 var c=conflicts(),parts=MB.map(function(_,i){return mv(i);}).filter(Boolean),n=parts.length;
 $('#mbp').innerHTML=n?parts.join(', '):'(요소를 고르면 지시서가 여기 만들어집니다)';
 $('#mbo').innerHTML='채운 요소 <b class="big">'+n+'/5</b> · 충돌 '+(c.length?'<b style="color:#b42318">'+c.length+'개 — '+c.join(', ')+'</b>':'<b>0</b>')+(n===5&&!c.length?' — 합격 지시서입니다.':'');
 $$('#mb .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i,j=+b.dataset.j;ms[i]=ms[i]===j?-1:j;mb();};});}
window.MBN=function(){var n=ms.filter(function(x){return x>=0;}).length;return Math.max(0,n-conflicts().length*2);};mb();
/* 단계 3 */
var MD=[['회의 시작 전 대기 음악, 분위기만 차분하면 됨',0],['안전 구호 “멈추고, 확인하고, 알리자”를 후렴에 넣은 캠페인 노래',1],['신제품 홍보 영상 배경, 가사 없이 밝게',0],['창립 기념 행사에서 직원들이 쓴 가사로 부를 노래',1],['어떤 장르가 어울릴지 빠르게 들어 보는 아이디어 단계',0],['후렴을 두 번 반복하고 마지막에 회사 이름을 또렷하게',1]],mdv=MD.map(function(){return -1;});
function md(){var ok=0;$('#md').innerHTML=MD.map(function(m,i){var st=mdv[i],good=st<0?null:st===m[1];if(good)ok++;return '<div class="w-row"><span style="flex:1">'+m[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st<0?'모드 고르기':st===0?'간단':'직접 쓰기')+'</button></div>';}).join('');
 $('#mdo').innerHTML='맞게 고른 상황 <b class="big">'+ok+'/6</b>'+(ok===6?' — 꼭 들어갈 말이 있으면 직접 쓰기, 느낌만 있으면 간단입니다.':'');
 $$('#md .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;mdv[i]=mdv[i]===0?1:0;md();};});}
window.MDN=function(){var k=0;mdv.forEach(function(v,i){if(v===MD[i][1])k++;});return k;};md();
var LY={'[Intro]':'(드럼 네 번, 기타가 들어온다)','[Verse]':'아침 작업장 문을 열면\n장갑 끼고 안전모 쓰고','[Chorus]':'멈추고, 확인하고, 알리자\n오늘도 다 같이 무사히','[Outro]':'멈추고, 확인하고, 알리자 (점점 작게)'},lo=[];
$('#ly').innerHTML=Object.keys(LY).map(function(k){return '<button type="button" class="bt" data-k="'+k+'">'+k+' 넣기</button>';}).join('')+'<button type="button" class="bt" id="lyc">[Chorus] 한 번 더</button><button type="button" class="bt" id="lyr">처음으로</button>';
function ly(){$('#lyp').textContent=lo.length?lo.map(function(k){return k+'\n'+LY[k];}).join('\n\n'):'꼬리표를 순서대로 눌러 노래 뼈대를 만들어 보세요.';
 $$('#ly .bt[data-k]').forEach(function(b){b.classList.toggle('good',lo.indexOf(b.dataset.k)>=0);});}
$$('#ly .bt[data-k]').forEach(function(b){b.onclick=function(){lo.push(b.dataset.k);ly();};});
$('#lyc').onclick=function(){lo.push('[Chorus]');ly();};$('#lyr').onclick=function(){lo=[];ly();};ly();
/* 단계 4 */
var SP=[['Guitar','Acoustic guitar arpeggio'],['fast','Upbeat, 120 BPM'],['nice song','Uplifting indie pop'],['calm and hard rock','Calm lo-fi, soft piano (충돌 하나 지우기)']],spv=SP.map(function(){return 0;});
function sp(){$('#sp').innerHTML='<div class="chipset">'+SP.map(function(s,i){return '<button type="button" class="bt'+(spv[i]?' good':'')+'" data-i="'+i+'">'+(spv[i]?'✓ '+s[1]:s[0])+'</button>';}).join('')+'</div>';
 $('#spp').textContent=SP.map(function(s,i){return spv[i]?s[1]:s[0];}).join(', ');var n=spv.reduce(function(a,b){return a+b;},0);
 $('#spo').innerHTML='구체성 <b class="big">'+(25*n)+'점</b> (설명용)'+(n===4?' — 연주법 · 숫자 · 한 방향 분위기가 모두 들어갔습니다.':' — 막연한 낱말을 눌러 바꾸세요.');
 $$('#sp .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;spv[i]=spv[i]?0:1;sp();};});}sp();
var TC=['분위기 맞음','길이 맞음','가사 또렷','끝맺음 자연스러움'],TK=[['후보 A','밝고 길이 맞음, 구호 발음 또렷, 끝이 뚝 끊김',[1,1,1,0]],['후보 B','밝고 길이 맞음, 구호 조금 뭉개짐, 끝이 점점 작아짐',[1,1,0,1]]],tv=[[0,0,0,0],[0,0,0,0]];
function tk(){$('#tk').innerHTML=TK.map(function(t,i){var s=tv[i].reduce(function(a,b){return a+b;},0);return '<div class="dpanel" style="margin:6px 0"><b>'+t[0]+'</b> <small style="color:#5b6874">'+t[1]+'</small> · 합계 <b>'+s+'</b><div class="chipset" style="margin-top:4px">'+TC.map(function(c,j){return '<button type="button" class="bt'+(tv[i][j]?(t[2][j]?' good':' badc'):'')+'" data-i="'+i+'" data-j="'+j+'">'+(tv[i][j]?'✓ ':'')+c+'</button>';}).join('')+'</div></div>';}).join('');
 var ok=0;tv.forEach(function(r,i){r.forEach(function(x,j){if(x===TK[i][2][j])ok++;});});
 $('#tko').innerHTML='기준표와 같은 판정 <b class="big">'+ok+'/8</b>'+(ok===8?' — 둘 다 3점. 안전 노래라면 구호가 또렷한 A를 고르고 끝에 페이드아웃을 넣거나, B를 직접 쓰기 모드로 구호만 또박또박 다시 만듭니다.':'');
 $$('#tk .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i,j=+b.dataset.j;tv[i][j]=tv[i][j]?0:1;tk();};});}tk();
/* 단계 5 */
var FM=[['파워포인트 발표 배경음 (가볍게)',0],['영상 편집 도구에 넣고 음질 그대로 유지',1],['사내 게시판에 바로 올릴 짧은 영상',2],['Gamma 발표 자료 배경음',0]],FN=['MP3','WAV','MP4'],fv=FM.map(function(){return -1;});
function fm(){var ok=0;$('#fm').innerHTML=FM.map(function(f,i){var st=fv[i],good=st<0?null:st===f[1];if(good)ok++;return '<div class="w-row"><span style="flex:1">'+f[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st<0?'형식 고르기':FN[st])+'</button></div>';}).join('');
 $('#fmo').innerHTML='맞게 고른 용도 <b class="big">'+ok+'/4</b>'+(ok===4?' — 가벼운 MP3, 원음 WAV, 영상 포함 MP4.':'');
 $$('#fm .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;fv[i]=(fv[i]+1)%3;fm();};});}fm();
function lp(){var n=+$('#lpn').value,s=+$('#lps').value,t=+$('#lpt').value,tot=n*s,r=tot/t,k=Math.ceil(r-1e-9);$('#lpnv').textContent=n;$('#lpsv').textContent=s;$('#lptv').textContent=t;
 $('#lpo').innerHTML=n+'장 × '+s+'초 = '+tot+'초 ÷ 곡 '+t+'초 = '+r.toFixed(2)+' → 올림 <b class="big">'+k+'번</b> 반복'+(Math.abs(r-Math.round(r))>1e-9?' · 마지막 반복은 중간에 끝나므로 페이드아웃을 넣으세요.':' · 딱 맞아떨어집니다.');}
['#lpn','#lps','#lpt'].forEach(function(id){$(id).oninput=lp;});lp();
var LC=[['사내 교육 영상 배경음, 약관 확인 · 날짜 기록함',0,''],['무료 요금제로 만든 곡을 외부 유료 행사 홍보 영상에 사용 (약관 미확인)',1,'약관 확인'],['유명 가수 목소리를 흉내 내도록 만든 노래를 사내 행사에서 공개',1,'실존 인물 목소리'],['직원들이 직접 쓴 가사로 만든 창립 기념 노래, 지시서 · 날짜 보관',0,''],['다른 회사 광고 노래 가사를 그대로 넣어 만든 캠페인송',1,'남의 가사']],lcv=LC.map(function(){return 0;});
function lc(){var ok=0;$('#lc').innerHTML=LC.map(function(c,i){var st=lcv[i],good=st===0?null:(st===2)===(c[1]===1);if(good)ok++;return '<div class="w-row"><span style="flex:1">'+c[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st===0?'판정하기':st===1?'사용':'✋ 보류 · 고치기')+'</button>'+(st&&good&&c[2]?'<span class="tag">'+c[2]+'</span>':'')+'</div>';}).join('');
 $('#lco').innerHTML='맞게 판정 <b class="big">'+ok+'/5</b>'+(ok===5?' — 보류 셋: 약관 미확인 · 실존 인물 목소리 · 남의 가사.':'');
 $$('#lc .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;lcv[i]=lcv[i]===1?2:1;lc();};});}lc();
'''
)
