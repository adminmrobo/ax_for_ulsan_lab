# 울산 AX 연구소

현장형 AX 전문강사 양성 과정의 해설 연구실 세 곳을 한 저장소에 모았습니다. 형식은 [제조 AX 연구실](https://adminmrobo.github.io/ax_for_product_lab/)([저장소](https://github.com/adminmrobo/ax_for_product_lab))과 같고, 작업 기준은 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)입니다.

- 사이트: https://adminmrobo.github.io/ax_for_ulsan_lab/
- 언어: 한국어

| 폴더 | 연구실 | 원자료(노션) | 상태 |
|---|---|---|---|
| [`common/`](common/) | 공통과정 — 디지털전환(DX)과 생성형 AI의 이해 | [강좌 안내](https://app.notion.com/p/mrobo2016/DX-AI-34017a4520ed80ddb8f4ee73dc6566c2) | 15챕터 계획표 반영, 챕터 해설 작성 중 |
| [`management/`](management/) | 경영지원 | 노션 링크 받는 중 | 자리 페이지 |
| [`manufacturing/`](manufacturing/) | 제조업 | 노션 링크 받는 중 | 자리 페이지 |

## 구조

| 경로 | 내용 |
|---|---|
| `index.html` | 맨 위 화면 — 세 연구실 바로가기 (`engine/hub.py`가 만듦) |
| `engine/` | 공통 빌드 엔진 — 제조 AX 연구실의 `build/`를 사이트 폴더별로 쓰게 고친 판 (CSS · JS · 캐릭터 스프라이트 · 3D 무대 원본) |
| `<사이트>/src/site.py` | 사이트 이름 · 노션 주소 · 단계 이름과 시간 |
| `<사이트>/src/plan.py` | 노션 회차표를 옮긴 챕터 계획 |
| `<사이트>/src/index.py` | 첫 화면 원고 |
| `<사이트>/src/chNN.py` | 챕터 원고 (있으면 해설 페이지, 없으면 계획 페이지) |
| `<사이트>/src/fx_data.py`, `practice.py` | 움직이는 화면 · 실전 연습장 (선택) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 빌드 결과물 |

## 다시 만들기

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

빌드는 금지어 검사를 통과해야 끝납니다.

## 배포

GitHub Pages: 저장소 Settings → Pages → Branch `main` / `/ (root)`. 폴더 이름은 영문(common · management · manufacturing)이고 화면에는 한글 이름을 씁니다.

## 라이선스

글 · 안상선 ((주)M-Robo 대표) · CC BY-NC 4.0. 캐릭터 그림은 연구실 캐릭터 팩(저작권자 허락 없이 재사용 불가). three.js는 MIT 라이선스.
