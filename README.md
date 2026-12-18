**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 울산 AX 연구소

현장형 AX 전문강사 양성 과정의 해설 연구실 세 곳을 한 저장소에 모았습니다. 형식은 [제조 AX 연구실](https://adminmrobo.github.io/ax_for_product_lab/)([저장소](https://github.com/adminmrobo/ax_for_product_lab))과 같고, 작업 기준은 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)입니다.

- 사이트: https://adminmrobo.github.io/ax_for_ulsan_lab/
- 언어: 한국어

| 폴더 | 연구실 | 분량 | 상태 |
|---|---|---|---|
| [`common/`](common/) | 공통과정 — 디지털전환(DX)과 생성형 AI의 이해 | 15회차 | 15챕터 해설 · 실습 · 대시보드 완료 |
| [`management/`](management/) | AI 활용 스마트 경영지원 전문강사 양성과정 | 40일 (공통 · 심화 · 실습, 09:00~13:00) | 40챕터 해설 · 실습 · 대시보드 완료 |
| [`manufacturing/`](manufacturing/) | AI 활용 제조현장 DX 실무 전문강사 양성과정 | 41일 (공통 · 특화 · 실습, 14:00~18:00) | 41챕터 해설 · 실습 · 대시보드 완료 |

모든 챕터는 연구실 식구 아홉 명(박사 · 하루 · 초파리 · 시아 · X1 · X2 · 주판봇 · 모아 · X3)이 함께 등장하고, 강의 · 실습 · 움직이는 대시보드를 페이지 안에 담습니다. 노션 원자료 바로가기는 나중에 붙입니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="ja"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="uz"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="en"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="ja"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="uz"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="en"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="ja"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="uz"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="en"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="ja"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="uz"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="en"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="ja"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="uz"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="en"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="ja"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="uz"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.

---

<a id="en"></a>

# Ulsan AX Institute

This repository brings together three commentary labs for the on-site AX practitioner instructor training courses. The format follows the [Manufacturing AX Lab](https://adminmrobo.github.io/ax_for_product_lab/) ([repository](https://github.com/adminmrobo/ax_for_product_lab)), and the working standard is [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Site: https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html
- Language: Korean

| Folder | Lab | Scope | Status |
|---|---|---|---|
| [`common/`](common/) | Common Course — Digital Transformation (DX) and Understanding Generative AI | Session 15 | 15 chapters of commentary · practice · dashboard complete |
| [`management/`](management/) | AI-Based Smart Business Support Practitioner Instructor Training Course | 40 days (Common · Advanced · Practice, 09:00–13:00) | 40 chapters of commentary · practice · dashboard complete |
| [`manufacturing/`](manufacturing/) | AI-Based Manufacturing Field DX Practitioner Instructor Training Course | 41 days (Common · Specialization · Practice, 14:00–18:00) | 41 chapters of commentary · practice · dashboard complete |

Every chapter features the nine members of the lab (the Doctor, Haru, the Fruit Fly, Sia, X1, X2, AbaBot, Moa, and X3) appearing together, and packs lectures, practice, and a moving dashboard into the page. Links to the original Notion material will be added later.

## Language

This series is available in the Korean original and six foreign-language editions.

- To choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to a Korean page, if your browser language is a supported one, you are moved to that language edition. If you open a translated address, it opens as is.
- Append `?lang=en` to the end of the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File names | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Top screen — shortcuts to the three labs (generated by `engine/hub.py`) |
| `engine/` | Shared build engine — a version of the Manufacturing AX Lab's `build/` adapted for per-site folders (CSS · JS · character sprites · original 3D stage) |
| `<사이트>/src/site.py` | Site name · Notion address · stage names and hours |
| `<사이트>/src/plan.py` | Chapter plan transcribed from the Notion session table |
| `<사이트>/src/index.py` | Landing page copy |
| `<사이트>/src/chNN.py` | Chapter copy (commentary page if present, otherwise plan page) |
| `<사이트>/src/fx_data.py`, `practice.py` | Moving screens · hands-on practice area (optional) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Build output |

## Regenerate

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

The build only finishes once it passes the banned-word check.

## Deployment

GitHub Pages: repository Settings → Pages → Branch `main` / `/ (root)`. Folder names are in English (common · management · manufacturing), while the screen shows the Korean names.

## License

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character artwork is from the lab's character pack (may not be reused without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 蔚山AX研究所

将面向现场型 AX 专职讲师培养课程的三个解说研究室汇集于同一仓库。格式与[制造 AX 研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[仓库](https://github.com/adminmrobo/ax_for_product_lab)）相同，制作依据见 [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)。

- 站点：https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html
- 语言：韩语

| 文件夹 | 研究室 | 篇幅 | 状态 |
|---|---|---|---|
| [`common/`](common/) | 通用课程 — 数字化转型（DX）与生成式 AI 入门 | 第 15 期 | 15 章解说 · 实习 · 仪表板 已完成 |
| [`management/`](management/) | AI 活用智能经营支持专职讲师培养课程 | 40 天（通用 · 进阶 · 实习，09:00~13:00） | 40 章解说 · 实习 · 仪表板 已完成 |
| [`manufacturing/`](manufacturing/) | AI 活用制造现场 DX 实务专职讲师培养课程 | 41 天（通用 · 专项 · 实习，14:00~18:00） | 41 章解说 · 实习 · 仪表板 已完成 |

每一章都由研究室的九位成员（博士 · 夏鲁 · 果蝇 · 西娅 · X1 · X2 · 算盘宝 · 茉雅 · X3）共同登场，并将讲授、实习与会动的仪表板都放在页面之中。原始资料的 Notion 链接以后再补。

## 语言

本系列可以韩语原版及六种外语版阅读。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会记在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为受支持的语言，则会转到该语言版本。若直接以译本地址进入，则原样打开。
- 在网址末尾加上 `?lang=en` 等，即可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 结构

| 路径 | 内容 |
|---|---|
| `index.html` | 最上层页面 — 三个研究室的快捷入口（由 `engine/hub.py` 生成） |
| `engine/` | 通用构建引擎 — 将制造 AX 研究室的 `build/` 改为按站点文件夹使用的版本（CSS · JS · 角色精灵 · 3D 舞台原始文件） |
| `<사이트>/src/site.py` | 站点名称 · Notion 地址 · 阶段名称与时长 |
| `<사이트>/src/plan.py` | 从 Notion 课程表整理出的章节计划 |
| `<사이트>/src/index.py` | 首页文案 |
| `<사이트>/src/chNN.py` | 章节文案（有则生成解说页，无则生成计划页） |
| `<사이트>/src/fx_data.py`, `practice.py` | 动态画面 · 实战练习场（可选） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | 构建产物 |

## 重新生成

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

构建须通过禁用词检查才会完成。

## 部署

GitHub Pages：仓库 Settings → Pages → Branch `main` / `/ (root)`。文件夹名称使用英文（common · management · manufacturing），页面上显示中文名称。

## 许可

撰文 · 安相善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插画须经版权人许可方可再用。three.js 为 MIT 许可。

---

<a id="ja"></a>

# 蔚山AX研究所

現場型AX専門講師養成課程の解説研究室3つを一つのリポジトリにまとめました。形式は[製造AX研究室](https://adminmrobo.github.io/ax_for_product_lab/)（[リポジトリ](https://github.com/adminmrobo/ax_for_product_lab)）と同じで、作業基準は[`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md)です。

- サイト: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html
- 言語: 韓国語

| フォルダ | 研究室 | 分量 | 状態 |
|---|---|---|---|
| [`common/`](common/) | 共通課程 — デジタル転換（DX）と生成AIの理解 | 15回次 | 15チャプターの解説 · 実習 · ダッシュボード完了 |
| [`management/`](management/) | AI活用スマート経営支援専門講師養成課程 | 40日（共通 · 深化 · 実習、09:00〜13:00） | 40チャプターの解説 · 実習 · ダッシュボード完了 |
| [`manufacturing/`](manufacturing/) | AI活用・製造現場DX実務専門講師養成課程 | 41日（共通 · 専門 · 実習、14:00〜18:00） | 41チャプターの解説 · 実習 · ダッシュボード完了 |

すべてのチャプターには研究室の仲間9人（博士 · ハル · ショウジョウバエ · シア · X1 · X2 · アバボット · モア · X3）が一緒に登場し、講義 · 実習 · 動くダッシュボードをページ内に収めています。ノートの原資料へのリンクは後から追加します。

## 言語

このシリーズは韓国語の原本と外国語版6種で見られます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移動します。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版ファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構造

| パス | 内容 |
|---|---|
| `index.html` | トップ画面 — 研究室3つへのショートカット（`engine/hub.py`が作成） |
| `engine/` | 共通ビルドエンジン — 製造AX研究室の`build/`を、サイトのフォルダごとに使えるよう改造した版（CSS · JS · キャラクタースプライト · 3D舞台の原本） |
| `<사이트>/src/site.py` | サイト名 · ノートのアドレス · 段階の名前と時間 |
| `<사이트>/src/plan.py` | ノートの回次表から移したチャプター計画 |
| `<사이트>/src/index.py` | 最初の画面の原稿 |
| `<사이트>/src/chNN.py` | チャプターの原稿（あれば解説ページ、なければ計画ページ） |
| `<사이트>/src/fx_data.py`, `practice.py` | 動く画面 · 実践練習場（任意） |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | ビルドの成果物 |

## 作り直す

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

ビルドは禁止語チェックを通過しないと完了しません。

## 公開

GitHub Pages: リポジトリ Settings → Pages → Branch `main` / `/ (root)`。フォルダ名は英字（common · management · manufacturing）で、画面には韓国語の名前を使います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0. キャラクター画像は研究室のキャラクターパック（著作権者の許可なく再利用不可）。three.jsはMITライセンス。

---

<a id="uz"></a>

# Ulsan AX tadqiqot markazi

Dala shaklidagi AX amaliy o'qituvchilarini tayyorlash kursining uchta sharh laboratoriyasi bitta repozitoriyga jamlangan. Shakli [Ishlab chiqarish AX laboratoriyasi](https://adminmrobo.github.io/ax_for_product_lab/) ([repozitoriy](https://github.com/adminmrobo/ax_for_product_lab)) bilan bir xil, ish mezoni esa [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Sayt: https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html
- Til: koreys

| Papka | Laboratoriya | Hajmi | Holat |
|---|---|---|---|
| [`common/`](common/) | Umumiy kurs — raqamli transformatsiya (DX) va generativ AI tushunchasi | 15-sessiya | 15 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`management/`](management/) | AI asosida aqlli boshqaruv yordamchi xodimlarini tayyorlash kursi | 40 kun (umumiy · chuqurlashtirilgan · amaliyot, 09:00~13:00) | 40 bob sharhi · amaliyot · boshqaruv paneli tayyor |
| [`manufacturing/`](manufacturing/) | AI asosida ishlab chiqarish dalasi DX amaliy o'qituvchilarini tayyorlash kursi | 41 kun (umumiy · ixtisoslashgan · amaliyot, 14:00~18:00) | 41 bob sharhi · amaliyot · boshqaruv paneli tayyor |

Barcha boblarda laboratoriya oilasining to'qqiz a'zosi (Doktor · Haru · meva pashshasi · Sia · X1 · X2 · AbaBot · Moa · X3) birga chiqadi va sahifa ichida ma'ruza, amaliyot va harakatlanuvchi boshqaruv panelini beradi. Notion manba havolalari keyinroq qo'shiladi.

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi nusxada ko'rish mumkin.

- Tanlash usuli: sahifa yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o'ng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o'tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo'llab-quvvatlanadigan til bo'lsa, o'sha tildagi nusxaga o'tadi. Tarjima manzili bilan kirsangiz, o'sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo'shsangiz, o'sha tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko'rinishida bo'ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko'rish |
|---|---|---|
| 한국어 | `index.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko'rish](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo'l | Mazmun |
|---|---|
| `index.html` | Yuqori sahifa — uchta laboratoriyaga havola (`engine/hub.py` yaratadi) |
| `engine/` | Umumiy yig'ish mexanizmi — Ishlab chiqarish AX laboratoriyasining `build/` qismi sayt papkalari uchun moslashtirilgan nusxasi (CSS · JS · personaj sprite'lari · 3D sahna manbasi) |
| `<사이트>/src/site.py` | Sayt nomi · Notion manzili · bosqich nomlari va vaqti |
| `<사이트>/src/plan.py` | Notion sessiyalar jadvalidan ko'chirilgan bob rejasi |
| `<사이트>/src/index.py` | Bosh sahifa matni |
| `<사이트>/src/chNN.py` | Bob matni (bo'lsa sharh sahifasi, bo'lmasa reja sahifasi) |
| `<사이트>/src/fx_data.py`, `practice.py` | Harakatlanuvchi ekran · amaliy mashq maydoni (ixtiyoriy) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Yig'ish natijasi |

## Qayta yig'ish

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Yig'ish taqiqlangan so'zlar tekshiruvidan o'tgandagina tugaydi.

## Joylash (deploy)

GitHub Pages: repozitoriy Settings → Pages → Branch `main` / `/ (root)`. Papka nomlari ingliz tilida (common · management · manufacturing), ekranda esa koreyscha nomlar ishlatiladi.

## Litsenziya

Muallif · Ahn Sangsun ((MChJ) M-Robo rahbari) · CC BY-NC 4.0. Personaj rasmlari laboratoriya personaj to'plamiga tegishli (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Ульсанский центр AX

В одном репозитории собраны три учебные лаборатории с разбором программы подготовки практикующих преподавателей AX. Формат такой же, как у [Лаборатории AX продуктов](https://adminmrobo.github.io/ax_for_product_lab/) ([репозиторий](https://github.com/adminmrobo/ax_for_product_lab)); рабочая основа — [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Сайт: https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html
- Язык: корейский

| Папка | Лаборатория | Объём | Статус |
|---|---|---|---|
| [`common/`](common/) | Общий курс — цифровая трансформация (DX) и понимание генеративного ИИ | 15 занятий | Разбор 15 глав · практика · панели завершены |
| [`management/`](management/) | Программа подготовки практикующих преподавателей по умному управлению бизнесом с использованием ИИ | 40 дней (общий · углублённый · практика, 09:00–13:00) | Разбор 40 глав · практика · панели завершены |
| [`manufacturing/`](manufacturing/) | Программа подготовки практикующих преподавателей по цифровой трансформации производства с использованием ИИ | 41 день (общий · специализация · практика, 14:00–18:00) | Разбор 41 главы · практика · панели завершены |

В каждой главе участвуют девять персонажей лаборатории (Доктор · Хару · Дрозофила · Сия · X1 · X2 · АбаБот · Моа · X3); лекции, практика и интерактивные панели находятся на самой странице. Ссылки на исходные материалы в Notion будут добавлены позже.

## Язык

Эту серию можно читать на корейском языке (оригинал) и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется версия на этом языке. Если вы открыли адрес переводной версии, она откроется сразу.
- Чтобы сразу открыть нужный язык, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Структура

| Путь | Содержание |
|---|---|
| `index.html` | Главный экран — ссылки на три лаборатории (создаётся `engine/hub.py`) |
| `engine/` | Общий движок сборки — переработанная версия `build/` из Лаборатории AX производства для сборки по папкам сайтов (CSS · JS · спрайты персонажей · исходники 3D-сцены) |
| `<사이트>/src/site.py` | Название сайта · адрес Notion · названия и часы этапов |
| `<사이트>/src/plan.py` | План глав, перенесённый из таблицы занятий в Notion |
| `<사이트>/src/index.py` | Текст главной страницы |
| `<사이트>/src/chNN.py` | Текст глав (если есть — страница разбора, если нет — страница плана) |
| `<사이트>/src/fx_data.py`, `practice.py` | Анимированный экран · полигон для практики (по желанию) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Результат сборки |

## Пересоздать

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Сборка завершается только после прохождения проверки запрещённых слов.

## Развёртывание

GitHub Pages: репозиторий Settings → Pages → Branch `main` / `/ (root)`. Имена папок на латинице (common · management · manufacturing), а на экране используются корейские названия.

## Лицензия

Автор · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Персонажи нарисованы для лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Viện AX Ulsan

Đã gom ba phòng nghiên cứu giải thích của khóa đào tạo giảng viên AX thực hành tại hiện trường vào một kho lưu trữ. Định dạng giống [Phòng nghiên cứu AX sản xuất](https://adminmrobo.github.io/ax_for_product_lab/) ([kho lưu trữ](https://github.com/adminmrobo/ax_for_product_lab)), và tiêu chuẩn làm việc là [`docs/notion_to_lab_site_playbook.md`](docs/notion_to_lab_site_playbook.md).

- Trang web: https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html
- Ngôn ngữ: Tiếng Hàn

| Thư mục | Phòng nghiên cứu | Quy mô | Trạng thái |
|---|---|---|---|
| [`common/`](common/) | Khóa chung — Chuyển đổi số (DX) và hiểu biết về AI tạo sinh | Đợt 15 | Hoàn tất giải thích · thực hành · bảng điều khiển cho 15 chương |
| [`management/`](management/) | Khóa đào tạo giảng viên quản lý doanh nghiệp thông minh ứng dụng AI | 40 ngày (chung · nâng cao · thực hành, 09:00~13:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 40 chương |
| [`manufacturing/`](manufacturing/) | Khóa đào tạo giảng viên thực hành DX sản xuất ứng dụng AI | 41 ngày (chung · chuyên sâu · thực hành, 14:00~18:00) | Hoàn tất giải thích · thực hành · bảng điều khiển cho 41 chương |

Mọi chương đều có chín thành viên của phòng nghiên cứu (Tiến sĩ · Haru · Ruồi giấm · Sia · X1 · X2 · AbaBot · Moa · X3) cùng xuất hiện, và bài giảng · thực hành · bảng điều khiển chuyển động được đặt ngay trong trang. Liên kết gốc Notion sẽ được thêm sau.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ trên menu đầu trang, hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là một ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở trực tiếp.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_ulsan_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Màn hình đầu — liên kết tới ba phòng nghiên cứu (do `engine/hub.py` tạo) |
| `engine/` | Công cụ build chung — bản đã chỉnh từ `build/` của Phòng nghiên cứu AX sản xuất để dùng cho từng thư mục trang (CSS · JS · sprite nhân vật · mã nguồn sân khấu 3D) |
| `<사이트>/src/site.py` | Tên trang · địa chỉ Notion · tên và thời lượng giai đoạn |
| `<사이트>/src/plan.py` | Kế hoạch chương chuyển từ bảng lịch Notion |
| `<사이트>/src/index.py` | Nội dung trang đầu |
| `<사이트>/src/chNN.py` | Nội dung chương (nếu có thì là trang giải thích, nếu không thì là trang kế hoạch) |
| `<사이트>/src/fx_data.py`, `practice.py` | Màn hình chuyển động · sân luyện tập (tùy chọn) |
| `<사이트>/chapters/`, `<사이트>/index.html`, `<사이트>/assets/` | Sản phẩm build |

## Tạo lại

```bash
python3 engine/build.py all      # 또는 common / management / manufacturing
python3 engine/hub.py            # 맨 위 바로가기 화면
```

Build chỉ hoàn tất khi qua kiểm tra từ cấm.

## Triển khai

GitHub Pages: kho lưu trữ Settings → Pages → Branch `main` / `/ (root)`. Tên thư mục bằng tiếng Anh (common · management · manufacturing), trên màn hình dùng tên tiếng Hàn.

## Giấy phép

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0. Tranh nhân vật thuộc bộ nhân vật của phòng nghiên cứu (không tái sử dụng nếu không có sự cho phép của tác giả). three.js theo giấy phép MIT.
