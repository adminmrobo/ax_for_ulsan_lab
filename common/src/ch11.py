# 챕터 11 · 프리젠테이션 자동화와 AI — 사전교육 4차 교안(Gamma 4단계 준비 · 워크플로우 · Before/After · 블록 · 협업과 배포 · 5~8장 실습)
PAGE = dict(
num='11', slug='slides_ai', short='발표 자동화', scene='slot',
title='프리젠테이션 자동화와 AI', title_en='AI-assisted presentations', subtitle='개요를 먼저 쓰고, AI가 만든 초안을 한 장 한 메시지로 다듬는다',
kicker='챕터 11 · 도구 실습 · 실습',
question='“주제 한 줄만 넣으면 AI가 발표 자료를 다 만들어 준다는데, 그대로 들고 가도 될까?”',
desc='공통과정 챕터 11 해설 — 발표 이야기 순서(표지 · 문제 · 해결 · 결과 · 다음 계획) 세우기, 개요 지시서로 초안 만들기, 글 덩어리를 표 · 목록 · 강조 상자로 바꾸기, 회사 색과 글자 대비(명암비) 맞추기, 공유 권한 · 내보내기 · 발표 시간 확인.',
cover_alt='흰 바닥의 3D 작업대. 도구 실습 단계 챕터 11 장면으로 화면과 발표대가 놓여 있다.',
hud='<b>챕터 11</b> · 발표 자동화 — 끌어서 둘러보기',
intro='<p>교안의 도구는 <b>Gamma</b>입니다. “단순한 메모나 문서, 주제어만 입력하면 AI가 구조를 잡고 디자인을 입혀 완성된 슬라이드를 생성”합니다. 빠른 것은 맞습니다. 그런데 <b>무엇을 말할지</b>는 여전히 사람이 정해야 합니다. 오늘은 실습 과제(5~8장 요약 발표)를 따라 <b>개요 → 초안 → 다듬기 → 공유</b> 순서로 갑니다. 챕터 9의 그림, 챕터 10의 음악도 여기에 들어갑니다.</p>',
kpis=[('5~8장', '실습 발표 분량'), ('5요소', '표지 · 문제 · 해결 · 결과 · 다음 계획'), ('4.5 : 1', '본문 글자 대비 최소 기준(명암비)'), ('3권한', '보기 · 댓글 · 편집')],
hero_talk=[('doc', 'front', 'AI는 초안을 10초에 만듭니다. 그 초안이 우리 이야기가 되게 하는 데 나머지 시간을 씁니다.'),
           ('robo', 'wow', '주제 한 줄로 여덟 장! 오늘 숙제 끝났다!'),
           ('fly', 'magnify', '여덟 장 중에 우리 공장 숫자가 몇 개 들어 있는지 세어 봐. 아마 0개일걸.')],
first3=('발표 AI는 주제나 개요를 받아 슬라이드 초안(글 · 그림 · 배치)을 만듭니다. 사람은 이야기 순서와 숫자 · 사실을 책임집니다.',
        '빈 화면에서 시작하는 시간을 줄이고, 그 시간을 내용 확인과 연습에 씁니다.',
        '주간 보고, 교육 자료, 개선 제안 발표를 개요 → 초안 → 다듬기 → 공유 순서로 만듭니다.'),
abbr=[('Outline', '개요 — 장마다 할 말을 한 줄씩 적은 목록'), ('Callout', '강조 상자 — 꼭 기억할 한 문장을 눈에 띄게 담는 상자'), ('명암비', '글자색과 배경색의 밝기 차이. 4.5 : 1 이상이면 본문을 읽기 편하다')],
recap='챕터 3 · 5에서 지시서에 역할 · 형식 · 단계를 넣는 법을, 챕터 9 · 10에서 그림과 음악 만들기를 익혔습니다. 오늘은 그것들을 발표 자료 한 벌로 묶습니다.',
crew={'asst': '단계 1 발표', 'x1': '단계 1 질문', 'sia': '단계 2 발표', 'moa': '단계 3 발표', 'x2': '단계 4 질문', 'x3': '단계 5 먼저 눌러 보기'},
why=[('빈 화면이 제일 오래 걸린다', '첫 장을 무엇으로 채울지 고민하는 시간을 AI 초안이 줄여 줍니다.'),
     ('그럴듯함의 함정', 'AI 초안은 보기 좋지만, 우리 현장의 숫자와 사실은 들어 있지 않거나 지어낸 것일 수 있습니다.'),
     ('읽히는 슬라이드', '글이 많고 대비가 낮은 슬라이드는 뒷자리에서 읽히지 않습니다. 다듬기가 전달력을 정합니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 3 · 5(지시서) + 챕터 9 · 10(그림 · 음악) → <b>챕터 11(발표 자료로 묶기)</b> → 챕터 12(도구 잇기 실습) → 챕터 15(최종 결과 발표)</p>',
why_say=('moa', 'sparkle', '주간 보고 자료 만드는 시간이 반으로 줄면, 남는 시간에 현장을 한 번 더 볼 수 있겠어요!'),
steps=[
dict(id='s1', short='이야기 순서', title='이야기 순서 먼저 — 표지 · 문제 · 해결 · 결과 · 다음 계획', concept='발표 구조 설계', en='presentation storyline', tag='실습 과제: 5~8장, 필수 구성 요소',
 scenes=[('조별발표', '주판봇팀', '하루'), ('질문', '초파리팀', 'X1')], sim='장 순서 맞추기 + 장수 배분',
 situation='실습 과제는 “표지, 문제 정의, 해결 방법, 결과물 제시, 향후 계획 및 발전 방향이 포함된 5~8장”입니다. 카드가 뒤섞여 있습니다. 어떤 순서로 놓아야 듣는 사람이 따라올까요?',
 why=dict(problem='순서 없이 만든 초안은 결과가 문제보다 먼저 나오거나, 해결 방법이 두 번 나옵니다.', limit='AI는 주제에 그럴듯한 순서를 붙이지만, 우리 발표의 목적(설득 · 보고 · 교육)은 모릅니다.', solution='사람이 먼저 <b>이야기 뼈대</b>를 세웁니다. 기본형은 표지 → 문제 → 해결 → 결과 → 다음 계획. 장수가 늘면 가장 중요한 부분(보통 결과)에 더 줍니다.', easy='여행 계획을 짤 때 “어디 갈지” 순서를 먼저 정하고, 숙소 · 식당은 나중에 채우는 것과 같습니다.'),
 talk=[('asst', 'board', '카드를 위에서부터 순서대로 눌러 보세요. 맞으면 초록, 틀리면 빨강이에요.'),
       ('x1', 'hint', '여덟 장이면 결과에 몇 장을 줘요?'),
       ('robo', 'calc', '다섯 부분에 똑같이 나누면 1.6장씩!'),
       ('fly', 'point', '표지는 1장이면 충분해. 남는 장은 결과에 몰아줘. 듣는 사람이 궁금한 건 결과야.')],
 panel_title='직접 해 보기 — 장 순서 맞추기와 장수 나누기',
 panel='<div class="chipset" id="ol"></div><div class="promptbox" id="olp" style="margin-top:8px"></div><div class="w-out" id="olo"></div><h4 style="margin:12px 0 4px">장수 나누기</h4><div class="w-row"><span class="sl">전체 장수</span><input type="range" id="sn" min="5" max="8" step="1" value="6"><b id="snv">6</b>장</div><div id="sbar" style="display:flex;gap:3px;margin:6px 0"></div><div class="w-out" id="sno"></div>',
 explain='<p>실습의 다섯 요소를 기본 순서로 놓으면 “왜(문제) → 어떻게(해결) → 그래서(결과) → 앞으로(다음 계획)”가 됩니다. 보고 · 제안 발표 대부분이 이 모양입니다.</p><p>장수 나누기 기준(설명용): 표지 1장 고정, 문제 · 해결 · 다음 계획 각 1장, 남는 장은 결과에. 5장이면 결과 1장, 8장이면 결과 4장입니다.</p>',
 interp='발표 준비의 첫 5분은 도구를 열지 말고, 종이에 다섯 줄(장마다 한 줄)을 쓰세요. 그 다섯 줄이 다음 단계의 개요 지시서가 됩니다.',
 limit='교육 · 설명 발표는 “개념 → 예 → 연습” 순서가 더 맞을 수 있습니다. 목적에 맞게 뼈대를 바꾸세요.',
 quiz=[dict(q='보고 · 제안 발표의 기본 순서로 알맞은 것은?', o=['결과 → 표지 → 문제 → 해결', '표지 → 문제 → 해결 → 결과 → 다음 계획', '다음 계획 → 결과 → 문제'], a=1, why='왜 → 어떻게 → 그래서 → 앞으로 순서가 듣는 사람이 따라오기 쉽습니다.'),
       dict(q='8장 발표에서 남는 장을 주로 어디에 줄까?', o=['표지', '결과', '모든 부분에 똑같이'], a=1, why='듣는 사람이 가장 궁금한 결과에 장을 더 줍니다(설명용 기준).')]),
dict(id='s2', short='개요 지시서', title='주제 한 줄 대신 개요 지시서 — 초안의 품질은 입력이 정한다', concept='개요 기반 슬라이드 생성', en='outline-driven generation', tag='교안: 주제 입력 → 초안 생성 → 구조 조정 → 배포',
 scenes=[('조별발표', '초파리팀', '시아'), ('반론', '주판봇팀', '주판봇')], sim='개요 지시서 조립기',
 situation='시아는 “설비 고장 줄이기”라는 주제로 발표 초안을 만들려 합니다. 주판봇은 주제 한 줄만 넣자고 하고, 초파리는 개요를 먼저 쓰자고 합니다.',
 why=dict(problem='주제 한 줄만 넣으면 AI는 일반론(“예방 정비의 중요성” 등)으로 장을 채웁니다. 우리 공장 이야기가 아닙니다.', limit='일반론 초안을 고치는 시간이 처음부터 쓰는 시간과 비슷해집니다.', solution='교안의 워크플로우 첫 단계가 “주제나 간단한 개요(Outline)를 텍스트로 입력”입니다. <b>듣는 사람 · 목적 · 장수 · 말투 · 장마다 한 줄 · 꼭 넣을 숫자</b>를 담은 개요를 넣으면 초안이 우리 이야기로 나옵니다.', easy='“맛있는 거 해 줘”보다 장보기 목록을 건네면 원하는 저녁이 나오는 것과 같습니다.'),
 talk=[('sia', 'explain', '항목을 하나씩 켜 보세요. 켤 때마다 아래 지시서가 길어지고, 초안이 “우리 이야기”가 되는 정도가 올라가요.'),
       ('robo', 'meh', '길게 쓰면 귀찮은데…'),
       ('fly', 'clip', '꼭 넣을 숫자 하나가 일반론 열 장보다 나아.'),
       ('doc', 'judge', '숫자는 우리가 준 것만 쓰라고 지시서에 적으세요. AI가 그럴듯한 숫자를 지어낼 수 있습니다(챕터 6).')],
 panel_title='직접 해 보기 — 개요 지시서 조립',
 panel='<div class="chipset" id="op"></div><div class="promptbox" id="opp" style="margin-top:8px;white-space:pre-line"></div><div class="w-out" id="opo"></div>',
 explain='<p>교안의 4단계 준비(접속 및 가입 → 새 문서 생성 → 주제 입력 → 블록 편집)에서 품질을 가르는 곳은 셋째, <b>주제 입력</b>입니다. 개요 입력란이 따로 없는 도구라도 지시서 안에 개요를 적으면 됩니다.</p><p>Gamma가 없어도 같은 방법이 됩니다. Claude · ChatGPT에 같은 개요 지시서를 주고 “장마다 제목 · 핵심 문장 · 보조 3줄 · 그림 아이디어”를 표로 받은 뒤, 그 표를 파워포인트에 옮겨도 됩니다(챕터 8의 도구 고르기).</p>',
 interp='팀 개요 틀을 만들어 두세요: “듣는 사람 / 목적 / 장수 / 말투 / 장별 한 줄 / 꼭 넣을 숫자(출처) / 숫자는 준 것만”. 다음 발표부터는 빈 곳만 채웁니다.',
 limit='우리 이야기 정도 점수는 설명용입니다. 실제 품질은 초안을 읽고 확인해야 압니다.',
 quiz=[dict(q='초안이 일반론으로 나오는 가장 흔한 이유는?', o=['도구가 느려서', '주제 한 줄만 넣고 개요 · 숫자를 주지 않아서', '장수가 많아서'], a=1, why='입력에 우리 정보가 없으면 AI는 일반론으로 채웁니다.'),
       dict(q='개요 지시서에 꼭 넣을 문장은?', o=['“숫자는 내가 준 것만 쓰고, 없으면 [확인 필요]로 둘 것”', '“최대한 화려하게”', '“아무 숫자나 넣어도 됨”'], a=0, why='AI가 숫자를 지어내지 않게 막습니다.')]),
dict(id='s3', short='한 장 한 메시지', title='글 덩어리를 블록으로 — 표 · 목록 · 강조 상자 · 흐름', concept='슬라이드 블록 변환', en='turning text into blocks', tag='교안: 다양한 블록 유형 전환',
 scenes=[('조별발표', '주판봇팀', '모아'), ('질문', '초파리팀', 'X2')], sim='내용별 블록 고르기 + 읽는 시간 계산',
 situation='AI 초안 3장에 글이 빽빽합니다. 세 공정 비교 숫자, 준비물 네 가지, 꼭 지킬 규칙 한 가지, 작업 흐름 다섯 단계가 모두 문단으로 들어 있습니다.',
 why=dict(problem='문단으로 된 슬라이드는 듣는 사람이 읽느라 발표자의 말을 놓칩니다.', limit='글자를 줄이기만 하면 정보가 빠집니다. 모양을 바꿔야 합니다.', solution='교안대로 “텍스트를 표, 목록, 콜아웃 박스 등으로 변환”합니다. 비교는 <b>표</b>, 나열은 <b>목록</b>, 꼭 기억할 한 문장은 <b>강조 상자</b>, 순서는 <b>흐름(단계)</b>으로. 그리고 장마다 <b>한 메시지</b>만 남깁니다.', easy='짐을 한 봉지에 다 담지 않고, 냉장 · 냉동 · 실온으로 나눠 담으면 꺼내기 쉬운 것과 같습니다.'),
 talk=[('moa', 'guide', '내용마다 어울리는 블록을 골라 보세요. 맞으면 초록이에요.'),
       ('x2', 'hint', '슬라이드 한 장에 글자는 얼마나가 적당해요?'),
       ('asst', 'ledger', '아래 계산기에 글자 수를 넣어 보면 읽는 데 걸리는 시간이 나와요. 발표자가 말하는 동안 다 읽힐 정도가 좋아요.'),
       ('fly', 'point', '읽는 데 30초 걸리는 장이면, 듣는 사람은 30초 동안 발표자를 안 봐.')],
 panel_title='직접 해 보기 — 블록 고르기와 읽는 시간',
 panel='<div id="bk"></div><div class="w-out" id="bko"></div><h4 style="margin:12px 0 4px">한 장의 글자 수 → 읽는 시간 (설명용)</h4><div class="w-row"><span class="sl">글자 수</span><input type="range" id="ch" min="20" max="400" step="10" value="250"><b id="chv">250</b>자</div><div class="w-out" id="cho"></div>',
 explain='<p>교안이 소개하는 블록 기능: 드래그 앤 드롭으로 이동 · 복제 · 삭제, 텍스트를 표 · 목록 · 콜아웃 박스 · 코드 블록으로 전환, 다른 카드로 가는 링크, 이미지 업로드, 동영상 · GIF 임베드, 아이콘 · 이모지. 실습의 보너스 과제도 “카드형 레이아웃, 이미지 갤러리, 임베드 등 2가지 이상의 특수 블록 활용”입니다.</p><p>읽는 시간 계산은 “글자 수 ÷ 1분에 읽는 글자 수(설명용 500자) × 60”입니다. 250자면 30초입니다. 한 장을 1분 안팎으로 말한다면, 글은 그 절반 안에 읽히도록 줄이는 편이 좋습니다.</p>',
 interp='초안을 받으면 장마다 “이 장의 한 메시지는?”을 한 문장으로 써 보세요. 한 문장으로 안 써지면 두 장으로 나누거나, 한 메시지만 남기고 나머지는 발표자 노트로 옮깁니다.',
 limit='1분에 500자는 설명용 기준입니다. 사람 · 글 난이도에 따라 다릅니다.',
 quiz=[dict(q='세 공정의 불량률 비교 숫자에 어울리는 블록은?', o=['강조 상자', '표', '동영상'], a=1, why='여러 항목을 같은 기준으로 비교할 때는 표가 읽기 쉽습니다.'),
       dict(q='한 장에 메시지가 셋이면?', o=['글자를 작게 해서 다 넣는다', '한 메시지만 남기고 나머지는 나누거나 노트로 옮긴다', '그대로 둔다'], a=1, why='장마다 한 메시지만 남겨야 듣는 사람이 따라옵니다.')]),
dict(id='s4', short='회사 색 · 대비', title='기본 테마에서 회사 색으로 — 그리고 글자 대비 4.5 : 1', concept='브랜드 적용과 가독성', en='branding and contrast', tag='교안: Before vs After (기본 테마 → 브랜드 적용)',
 scenes=[('조별발표', '초파리팀', '초파리'), ('질문', '주판봇팀', 'X2')], sim='미리보기 + 명암비 계산',
 situation='초안을 회사 색으로 바꿨더니 연한 하늘색 바탕에 흰 글자가 됐습니다. 회의실 화면에 띄우니 뒷자리에서 안 보인다고 합니다.',
 why=dict(problem='교안의 Before 목록: 일반적인 폰트, 낮은 시각적 대비, 단조로운 구성. 기본 테마는 무난하지만 우리 것 같지 않고, 색만 바꾸면 대비가 깨지기 쉽습니다.', limit='“보기 좋은 색”은 사람마다 다르지만 “읽히는가”는 숫자로 잴 수 있습니다.', solution='After 목록대로 <b>브랜드 색 · 일관된 글자 체계 · 명확한 머리글과 강조</b>를 넣고, 글자색과 배경색의 <b>명암비</b>를 계산해 본문은 <b>4.5 : 1 이상</b>(웹 접근성 기준 WCAG AA)을 지킵니다.', easy='간판 색을 예쁘게 바꿔도 밤에 안 보이면 소용없는 것과 같습니다.'),
 talk=[('fly', 'magnify', '바탕색과 글자색을 바꿔 보면 명암비가 바로 계산돼. 4.5 아래면 빨간불.'),
       ('x2', 'hint', '회사 색이 연한 하늘색이면 못 쓰는 거예요?'),
       ('fly', 'arms', '바탕을 흰색으로 두고 하늘색은 제목 줄 · 강조선에만 써. 회사 색은 살리고 글자는 읽히게.'),
       ('robo', 'chart', '노랑 바탕에 흰 글씨는… 1.3 : 1. 거의 안 보이는구나.')],
 panel_title='직접 해 보기 — 색 고르기와 명암비',
 panel='<div class="w-row" style="flex-wrap:wrap"><span class="sl">바탕</span><span class="chipset" id="bgc"></span></div><div class="w-row" style="flex-wrap:wrap"><span class="sl">글자</span><span class="chipset" id="fgc"></span></div><div class="w-row"><label><input type="checkbox" id="hd" checked> 머리글 · 강조선</label></div><div id="pv" style="border:1px solid #d5dbe2;border-radius:10px;padding:14px;margin:8px 0;max-width:460px"></div><div class="w-out" id="pvo"></div>',
 explain='<p>명암비는 두 색의 밝기(상대 휘도) L1 · L2로 <b>(L1 + 0.05) ÷ (L2 + 0.05)</b>를 계산합니다(밝은 쪽이 L1). 흰색과 검정은 21 : 1, 같은 색끼리는 1 : 1입니다. 웹 접근성 기준(WCAG 2.x AA)은 본문 4.5 : 1, 큰 제목 3 : 1 이상입니다.</p><p>회의실 프로젝터는 모니터보다 대비가 떨어지므로, 화면에서 4.5 : 1을 겨우 넘는 조합은 실제로 더 흐리게 보입니다. 여유 있게 7 : 1 근처를 노리면 안전합니다.</p>',
 interp='팀 테마를 한 번 정해 두세요: 바탕 흰색 또는 짙은 남색, 본문 글자 검정 또는 흰색, 회사 색은 제목 줄 · 강조 · 그래프에만. 테마를 정할 때 명암비를 한 번 재 두면 매번 고민할 필요가 없습니다.',
 limit='명암비는 읽힘의 최소 조건입니다. 글자 크기 · 굵기 · 화면 밝기도 함께 영향을 줍니다.',
 quiz=[dict(q='본문 글자의 명암비 최소 기준(WCAG AA)은?', o=['1.5 : 1', '3 : 1', '4.5 : 1'], a=2, why='본문은 4.5 : 1 이상, 큰 제목은 3 : 1 이상입니다.'),
       dict(q='회사 색이 연한 하늘색일 때 가장 좋은 쓰임은?', o=['본문 글자색', '흰 바탕 위 제목 줄 · 강조선', '흰 글자의 바탕색'], a=1, why='연한 색은 글자 대비가 낮으니 장식 · 강조에 씁니다.')]),
dict(id='s5', short='공유 · 발표', title='공유 권한 · 내보내기 · 발표 시간 — 나가기 전 마지막 확인', concept='협업과 배포', en='sharing and delivery', tag='교안: 실시간 협업과 배포 워크플로우',
 scenes=[('조별발표', '초파리팀', '박사'), ('질문', '주판봇팀', 'X3')], sim='권한 고르기 + 발표 시간 + 나가기 전 점검',
 situation='완성한 발표 자료를 팀장에게는 검토를, 다른 부서에는 열람을, 같은 팀원에게는 같이 고치기를 부탁하려 합니다. 링크 하나로 다 보내도 될까요?',
 why=dict(problem='편집 권한 링크가 엉뚱한 사람에게 가면 자료가 바뀌거나, 내부 숫자가 밖으로 퍼질 수 있습니다.', limit='링크 공유는 편하지만(교안: “URL 하나로 즉시 공유, 언제나 최신 버전”), 받는 사람이 다시 전달하면 범위를 통제하기 어렵습니다.', solution='교안의 “세밀한 권한 설정(보기 전용 · 댓글 작성 · 편집)”을 받는 사람마다 따로 줍니다. 회사 밖으로 나가는 자료는 PDF로 내보내고, AI가 쓴 숫자 · 사실은 나가기 전에 확인합니다.', easy='집 열쇠를 가족 · 이웃 · 택배 기사에게 다르게 주는 것과 같습니다.'),
 talk=[('doc', 'scale', '받는 사람마다 권한을 골라 보세요. 필요한 만큼만 주는 것이 원칙입니다.'),
       ('x3', 'hint', '8장을 장당 1분 30초로 말하면 몇 분이에요?'),
       ('robo', 'calc', '8 × 1.5 = 12분! 질의응답 3분 더하면 15분.'),
       ('fly', 'clip', '그리고 나가기 전 점검표. AI가 넣은 숫자 하나라도 확인 안 됐으면 보류야.')],
 panel_title='직접 해 보기 — 권한, 발표 시간, 나가기 전 점검',
 panel='<div id="pm"></div><div class="w-out" id="pmo"></div><h4 style="margin:12px 0 4px">발표 시간 계산</h4><div class="w-row"><span class="sl">장수</span><input type="range" id="tn" min="5" max="12" step="1" value="8"><b id="tnv">8</b>장</div><div class="w-row"><span class="sl">장당 초</span><input type="range" id="ts" min="30" max="150" step="15" value="90"><b id="tsv">90</b>초</div><div class="w-row"><span class="sl">질의응답</span><input type="range" id="tq" min="0" max="10" step="1" value="3"><b id="tqv">3</b>분</div><div class="w-out" id="tso"></div><h4 style="margin:12px 0 4px">나가기 전 점검</h4><div id="go"></div><div class="w-out" id="goo"></div>',
 explain='<p>교안의 협업 · 배포 기능: 링크 공유(항상 최신 버전), 권한 설정(보기 · 댓글 · 편집), 특정 부분에 댓글로 실시간 피드백, 다운로드 없이 브라우저에서 바로 발표 모드. 실습 제출물은 <b>공유 링크와 PDF 변환 파일 둘 다</b>입니다.</p><p>링크는 “계속 고치는 자료”, PDF는 “그 시점에 확정한 자료”라고 생각하면 고르기 쉽습니다. 외부 · 결재용은 PDF, 팀 안에서 다듬는 중이면 링크입니다.</p>',
 interp='발표 전날 체크: ① 받는 사람별 권한 ② 외부용 PDF ③ 숫자 · 고유명사 확인 ④ 그림 · 음악 이용 범위(챕터 9 · 10) ⑤ 발표 시간 리허설.',
 limit='회사마다 외부 공유 도구 사용 규정이 다릅니다. 내부 자료를 외부 서비스에 올려도 되는지 먼저 확인하세요(챕터 14).',
 check=dict(title='스스로 점검', items=['표지 · 문제 · 해결 · 결과 · 다음 계획 순서로 다섯 줄 개요를 먼저 썼나요?', '개요 지시서에 듣는 사람 · 목적 · 장수 · 말투 · 꼭 넣을 숫자를 담았나요?', '장마다 한 메시지만 남기고, 비교는 표 · 나열은 목록으로 바꿨나요?', '본문 글자 명암비가 4.5 : 1 이상인가요?', '받는 사람마다 권한을 따로 주고, 외부용은 PDF로 내보냈나요?'], ask='아래 개요로 발표 자료 초안을 만들어 줘. 장마다 제목 · 핵심 한 문장 · 보조 3줄 · 어울리는 블록(표/목록/강조 상자/흐름) · 그림 아이디어를 표로 보여 주고, 숫자는 내가 준 것만 쓰고 없으면 [확인 필요]로 둬. 개요: [듣는 사람 / 목적 / 장수 / 말투 / 장별 한 줄 / 숫자와 출처]'),
 quiz=[dict(q='다른 부서에 참고용으로 보여 줄 때 알맞은 권한은?', o=['편집', '보기 전용', '소유권 넘기기'], a=1, why='필요한 만큼만, 열람이면 보기 전용입니다.'),
       dict(q='8장 × 장당 90초 + 질의응답 3분의 발표 시간은?', o=['11분', '15분', '20분'], a=1, why='8 × 90초 = 12분, 더하기 3분 = 15분입니다.')]),
],
duel=dict(q='주간 보고 발표, 주제 한 줄로 바로 만들기냐 개요부터 쓰기냐?', intro='초안을 받은 뒤 다듬는 데 드는 시간까지 합친 “완성까지 걸린 시간 절약”(100점 만점)을 비교합니다. 단계 1의 순서 맞추기와 단계 2의 개요 항목 수를 그대로 씁니다.',
 fly_pick='개요 다섯 줄 + 숫자 먼저', fly_line='입력 5분이 고치기 30분을 아껴.', robo_pick='주제 한 줄로 바로 생성', robo_line='10초 만에 여덟 장이잖아!',
 metric='시간 절약(점)', step=3,
 run='var a=window.OLN?window.OLN():0,b=window.OPN?window.OPN():0;var fly=Math.min(95,35+a*6+b*5),robo=40;return {fly:fly,robo:robo,flyTxt:fly+"점",roboTxt:robo+"점"};',
 announce='return "개요 먼저 "+r.fly+"점, 주제 한 줄 "+r.robo+"점(설명용 값).";',
 verdict='return res==="F"?"초파리팀 승. 처음 입력에 우리 정보가 있으면 고치는 시간이 크게 줄어듭니다.":res==="D"?"무승부. 단계 1 · 2를 더 진행해 보세요.":"주판봇팀 승. 개요가 아직 덜 채워졌네요.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 이야기 순서</td><td>표지 · 문제 · 해결 · 결과 · 다음 계획, 남는 장은 결과에</td><td>도구 열기 전 종이에 다섯 줄</td></tr>'
 '<tr><td>2 개요 지시서</td><td>듣는 사람 · 목적 · 장수 · 말투 · 장별 한 줄 · 숫자</td><td>“숫자는 준 것만, 없으면 [확인 필요]”</td></tr>'
 '<tr><td>3 한 장 한 메시지</td><td>비교 → 표, 나열 → 목록, 핵심 → 강조 상자, 순서 → 흐름</td><td>읽는 시간이 말하는 시간의 절반 이하</td></tr>'
 '<tr><td>4 회사 색 · 대비</td><td>본문 명암비 4.5 : 1 이상, 회사 색은 강조에</td><td>팀 테마 한 번 정해 두기</td></tr>'
 '<tr><td>5 공유 · 발표</td><td>권한은 필요한 만큼, 외부는 PDF, 숫자 확인</td><td>발표 전날 다섯 가지 체크</td></tr></tbody></table></div>'
 '<p class="recap"><b>오해를 뒤집는 한 문장 —</b> AI가 만든 것은 발표 자료가 아니라 초안입니다. 이야기 순서와 숫자는 사람이 책임집니다.</p>',
outro=[('doc', 'verdict', '챕터 12에서는 오늘 만든 개요에 챕터 9의 그림, 챕터 10의 음악을 이어 붙여 한 벌을 완성합니다.'),
       ('robo', 'blush', '주제 한 줄 여덟 장은… 일반론 여덟 장이었어.'),
       ('fly', 'coffee', '그래도 빈 화면보다는 낫지. 개요를 주면 훨씬 낫고.'),
       ('sia', 'proud', '개요 틀, 팀 폴더에 올렸어요.'),
       ('moa', 'cheer', '주간 보고, 이번 주부터 이 순서로 해 볼래요!'),
       ('asst', 'proud', '숫자 정리: 5~8장, 다섯 요소, 명암비 4.5, 권한 셋!'),
       ('x1', 'hint', '남는 장은 결과에, 기억할게요.'), ('x2', 'hint', '하늘색은 강조선에만!'), ('x3', 'hint', '15분 발표, 리허설해 볼게요.')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch12_genai_lab.html">챕터 12 생성형 AI 실습</a>에서 여러 도구를 이어 하나의 결과물을 만듭니다.</p>',
gloss={'개요': ('개요', '용어', '장마다 할 말을 한 줄씩 적은 목록. 발표 초안의 입력.', 'outline', 's2'),
       '강조 상자': ('강조 상자', '용어', '꼭 기억할 한 문장을 눈에 띄게 담는 블록(Callout).', 'callout', 's3'),
       '명암비': ('명암비', '용어', '글자색과 배경색의 밝기 비율. 본문 4.5 : 1 이상 권장(WCAG AA).', 'contrast-ratio', 's4')},
facts=[('F1', '실습 과제는 표지 · 문제 정의 · 해결 방법 · 결과물 · 향후 계획을 담은 5~8장 발표 자료다', '문헌 사실', 'p4', 's1', '5~8장 분량의 요약 발표 슬라이드'),
       ('F2', '교안의 워크플로우는 주제 입력 · 초안 생성 · 구조 조정 · 배포 및 공유 4단계다', '문헌 사실', 'p4', 's2', '단 몇 번의 클릭으로 완성하는 프레젠테이션 워크플로우'),
       ('F3', '교안은 텍스트를 표 · 목록 · 콜아웃 박스 등으로 전환하는 블록 기능을 소개한다', '문헌 사실', 'p4', 's3', '다양한 블록 유형 전환'),
       ('F4', '교안의 Before/After는 일반 폰트 · 낮은 대비 · 단조로운 구성을 브랜드 색 · 일관된 폰트 · 명확한 머리글로 바꾼다', '문헌 사실', 'p4', 's4', 'Before vs After Comparison'),
       ('F5', 'WCAG 2.x AA 기준 본문 명암비는 4.5 : 1 이상이다', '문헌 사실', 'wcag', 's4', 'contrast ratio of at least 4.5:1'),
       ('F6', '읽기 속도 · 장수 배분 · 대항전 점수는 설명용 값이다', '문헌 사실', 'p4', 's3', '')],
refs=[dict(id='p4', title='사전교육 4차 교안 「다양한 생성형 AI 도구 및 프롬프트를 활용한 강의 콘텐트 만들기」(MODULE 02-01)', by='안상선'),
      dict(id='wcag', title='Web Content Accessibility Guidelines (WCAG) 2.2 — 1.4.3 Contrast (Minimum)', by='W3C', URL='https://www.w3.org/TR/WCAG22/#contrast-minimum')],
models=['장수 배분 기준, 1분 500자 읽기 속도는 설명용 기준입니다.', '명암비는 WCAG의 상대 휘도 공식으로 실제 계산합니다.', '우리 이야기 정도 점수와 대항전 점수는 설명용 값입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
/* 단계 1 */
var OL=['표지','문제 정의','해결 방법','결과물 제시','향후 계획 · 발전 방향'],SH=[3,0,4,1,2],picked=[],wrong=-1;
function ol(){$('#ol').innerHTML=SH.map(function(k){var d=picked.indexOf(k)>=0;return '<button type="button" class="bt'+(d?' good':k===wrong?' badc':'')+'" data-k="'+k+'"'+(d?' disabled':'')+'>'+OL[k]+'</button>';}).join('')+'<button type="button" class="bt" id="olr">다시</button>';
 $('#olp').innerHTML=picked.length?picked.map(function(k,i){return (i+1)+'. '+OL[k];}).join('<br>'):'첫 장부터 순서대로 누르세요.';
 $('#olo').innerHTML='맞게 놓은 장 <b class="big">'+picked.length+'/5</b>'+(picked.length===5?' — 왜 → 어떻게 → 그래서 → 앞으로.':wrong>=0?' · 그 카드는 아직 차례가 아닙니다.':'');
 $$('#ol .bt[data-k]').forEach(function(b){b.onclick=function(){var k=+b.dataset.k;if(k===picked.length){picked.push(k);wrong=-1;}else wrong=k;ol();};});$('#olr').onclick=function(){picked=[];wrong=-1;ol();};}
window.OLN=function(){return picked.length;};ol();
function sn(){var n=+$('#sn').value,a=[1,1,1,n-4,1],cl=['#94a3b8','#c2410c','#0f766e','#1d4ed8','#7c3aed'];$('#snv').textContent=n;
 $('#sbar').innerHTML=a.map(function(x,i){return '<div style="flex:'+x+';background:'+cl[i]+';color:#fff;border-radius:6px;padding:6px 4px;font-size:12px;text-align:center">'+OL[i].split(' ')[0]+' '+x+'</div>';}).join('');
 $('#sno').innerHTML=n+'장 = 표지 1 + 문제 1 + 해결 1 + <b>결과 '+(n-4)+'</b> + 다음 계획 1 (설명용 배분)';}
$('#sn').oninput=sn;sn();
/* 단계 2 */
var OP=[['듣는 사람','듣는 사람: 생산팀 팀장 · 반장 6명'],['목적','목적: 설비 예방 점검 주기를 바꾸자고 제안'],['장수 · 말투','6장, 짧고 단정한 보고 말투'],['장별 한 줄','장별 한 줄: ① 표지 ② 문제 — 3호기 멈춤이 잦다 ③ 해결 — 점검 주기 2주 → 1주 ④ 결과 — 시범 4주 비교 ⑤ 결과 — 비용 ⑥ 다음 계획'],['꼭 넣을 숫자','숫자: 시범 전 4주 멈춤 9회, 시범 4주 멈춤 3회(우리 현장 기록, 예시값)'],['숫자 규칙','숫자는 위에 준 것만 쓰고, 없으면 [확인 필요]로 둘 것']],ov=OP.map(function(){return 0;});
function op(){$('#op').innerHTML=OP.map(function(o,i){return '<button type="button" class="bt'+(ov[i]?' good':'')+'" data-i="'+i+'">'+(ov[i]?'✓ ':'')+o[0]+'</button>';}).join('');
 var n=ov.reduce(function(a,b){return a+b;},0);$('#opp').textContent='발표 자료 초안을 만들어 줘. 주제: 설비 고장 줄이기'+(n?'\n'+OP.filter(function(_,i){return ov[i];}).map(function(o){return '- '+o[1];}).join('\n'):'');
 $('#opo').innerHTML='켠 항목 <b class="big">'+n+'/6</b> · 우리 이야기 정도 <b>'+Math.round(15+n*14)+'점</b> (설명용)'+(n===0?' — 지금은 일반론 초안이 나옵니다.':n===6?' — 우리 공장 이야기 초안이 나옵니다.':'');
 $$('#op .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;ov[i]=ov[i]?0:1;op();};});}
window.OPN=function(){return ov.reduce(function(a,b){return a+b;},0);};op();
/* 단계 3 */
var BN=['표','목록','강조 상자','흐름(단계)'],BK=[['1 · 2 · 3공정의 불량률과 처리 시간 비교',0],['현장 점검 준비물 네 가지',1],['“이상하면 멈추고 알린다” 한 문장',2],['접수 → 확인 → 조치 → 보고 → 기록 다섯 단계',3]],bv=BK.map(function(){return -1;});
function bk(){var ok=0;$('#bk').innerHTML=BK.map(function(c,i){var st=bv[i],good=st<0?null:st===c[1];if(good)ok++;return '<div class="w-row"><span style="flex:1">'+c[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st<0?'블록 고르기':BN[st])+'</button></div>';}).join('');
 $('#bko').innerHTML='맞게 고른 블록 <b class="big">'+ok+'/4</b>'+(ok===4?' — 비교 · 나열 · 핵심 · 순서.':'');
 $$('#bk .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;bv[i]=(bv[i]+1)%4;bk();};});}bk();
function chf(){var c=+$('#ch').value,s=c/500*60;$('#chv').textContent=c;$('#cho').innerHTML=c+'자 ÷ 1분 500자 × 60 = <b class="big">'+s.toFixed(0)+'초</b> 동안 듣는 사람이 화면을 읽습니다. '+(s<=20?'좋아요 — 말하는 동안 금방 읽힙니다.':s<=35?'조금 많아요 — 한 메시지만 남겨 보세요.':'많아요 — 두 장으로 나누거나 노트로 옮기세요.');}
$('#ch').oninput=chf;chf();
/* 단계 4 */
var CL=[['흰색','#ffffff'],['연한 하늘','#9fd3f0'],['회사 파랑','#0b4f8a'],['짙은 남색','#13233a'],['노랑','#ffe14d'],['검정','#111111']],bgi=1,fgi=0;
function lum(h){var r=[1,3,5].map(function(i){var c=parseInt(h.substr(i,2),16)/255;return c<=0.04045?c/12.92:Math.pow((c+0.055)/1.055,2.4);});return 0.2126*r[0]+0.7152*r[1]+0.0722*r[2];}
function cr(a,b){var x=lum(a),y=lum(b);return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05);}
function pv(){['#bgc','#fgc'].forEach(function(id,w){$(id).innerHTML=CL.map(function(c,i){var on=(w?fgi:bgi)===i;return '<button type="button" class="bt'+(on?' good':'')+'" data-i="'+i+'"><span style="display:inline-block;width:12px;height:12px;border:1px solid #888;background:'+c[1]+';vertical-align:-1px"></span> '+c[0]+'</button>';}).join('');});
 var bg=CL[bgi][1],fg=CL[fgi][1],r=cr(bg,fg),hd=$('#hd').checked;
 $('#pv').style.background=bg;$('#pv').innerHTML='<div style="color:'+fg+';font-size:20px;font-weight:700;'+(hd?'border-left:6px solid #0b4f8a;padding-left:8px;':'')+'">3호기 멈춤, 4주 9회 → 3회</div><div style="color:'+fg+';font-size:14px;margin-top:8px">점검 주기를 2주에서 1주로 줄인 시범 결과입니다. (예시값)</div>';
 $('#pvo').innerHTML='명암비 <b class="big">'+r.toFixed(1)+' : 1</b> — '+(r>=7?'<b>아주 좋음</b> (프로젝터에서도 여유)':r>=4.5?'<b>통과</b> (본문 기준 4.5 이상)':r>=3?'<b style="color:#b42318">본문 미달</b> (큰 제목만 가능, 3 이상)':'<b style="color:#b42318">미달</b> — 읽기 어렵습니다');
 $$('#bgc .bt').forEach(function(b){b.onclick=function(){bgi=+b.dataset.i;pv();};});$$('#fgc .bt').forEach(function(b){b.onclick=function(){fgi=+b.dataset.i;pv();};});}
$('#hd').onchange=pv;pv();
/* 단계 5 */
var PN=['보기 전용','댓글 작성','편집'],PM=[['팀장 — 검토하고 의견 주기',1],['다른 부서 — 참고로 열람',0],['같은 팀원 — 함께 고치기',2],['협력사 담당자 — 결과만 확인 (외부)',0]],pmv=PM.map(function(){return -1;});
function pm(){var ok=0;$('#pm').innerHTML=PM.map(function(c,i){var st=pmv[i],good=st<0?null:st===c[1];if(good)ok++;return '<div class="w-row"><span style="flex:1">'+c[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st<0?'권한 고르기':PN[st])+'</button></div>';}).join('');
 $('#pmo').innerHTML='맞게 준 권한 <b class="big">'+ok+'/4</b>'+(ok===4?' — 외부 협력사는 보기 전용이거나, 아예 PDF로 보내는 편이 안전합니다.':'');
 $$('#pm .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;pmv[i]=(pmv[i]+1)%3;pm();};});}pm();
function ts(){var n=+$('#tn').value,s=+$('#ts').value,q=+$('#tq').value,m=n*s/60;$('#tnv').textContent=n;$('#tsv').textContent=s;$('#tqv').textContent=q;
 $('#tso').innerHTML=n+'장 × '+s+'초 = '+(m%1?m.toFixed(1):m)+'분 + 질의응답 '+q+'분 = <b class="big">'+((m+q)%1?(m+q).toFixed(1):(m+q))+'분</b>';}
['#tn','#ts','#tq'].forEach(function(id){$(id).oninput=ts;});ts();
var GO=[['결과 장의 “멈춤 9회 → 3회”는 현장 기록과 대조함',0,''],['AI가 넣은 “업계 평균 고장률 12%” — 출처 없음',1,'출처 확인'],['챕터 9에서 만든 볼트 마스코트, 지시서 · 날짜 보관',0,''],['배경음악 — 무료 요금제, 외부 행사용, 약관 미확인',1,'이용 범위'],['편집 권한 링크를 전사 메신저 방에 올림',1,'권한 과다']],gov=GO.map(function(){return 0;});
function go(){var ok=0;$('#go').innerHTML=GO.map(function(c,i){var st=gov[i],good=st===0?null:(st===2)===(c[1]===1);if(good)ok++;return '<div class="w-row"><span style="flex:1">'+c[0]+'</span><button type="button" class="bt'+(good===true?' good':good===false?' badc':'')+'" data-i="'+i+'">'+(st===0?'판정하기':st===1?'통과':'✋ 보류 · 고치기')+'</button>'+(st&&good&&c[2]?'<span class="tag">'+c[2]+'</span>':'')+'</div>';}).join('');
 $('#goo').innerHTML='맞게 판정 <b class="big">'+ok+'/5</b>'+(ok===5?' — 보류 셋: 출처 없는 숫자 · 이용 범위 미확인 · 권한 과다.':'');
 $$('#go .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;gov[i]=gov[i]===1?2:1;go();};});}go();
'''
)
