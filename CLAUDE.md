# DistantHead — 개인 홈페이지

`https://simoninhochoi.github.io/distanthead/` 로 발행되는 Hugo 정적 사이트.
영문(`/`)과 국문(`/ko/`) 두 판을 같은 템플릿으로 찍는다.
디자인 DNA는 `Projects/circle-of-fish`(그리고 그 원본인 `complex-intelligence.github.io`)
에서 가져왔다 — 스티키 헤더, 모티프 위의 가운데 히어로, 교차 밴드 섹션, 카드 그리드,
세리프 표제 + 산세리프 본문. 팔레트만 먹빛(slate)·구릿빛(copper)으로 갈라놓았다.

## 클라우드 세션에서 ROG 컴퓨터 파일 다루기

클라우드(Claude Code on the web) 세션에서 **ROG 컴퓨터의 파일을 불러오거나 저장하는 일은
전부 구글 드라이브를 거친다.**

- **불러오기**: ROG 의 파일이 필요하면 Google Drive 커넥터로 드라이브에서 찾아 읽는다
  (`search_files` → `read_file_content` / `download_file_content`).
- **저장하기**: ROG 로 보내야 할 산출물은 드라이브에 올린다(`create_file` / `update_file`).
  ROG 에서는 드라이브 동기화(`G:`)로 받는다.
- Remote Control 로 ROG 를 세션에 붙이려 하지 않는다(`list_computer_folders`·
  `request_computer_folder` 쓰지 않음). 본문의 `G:`·`Projects/…` 같은 로컬 경로가 필요하면
  드라이브의 같은 경로에서 찾는다.
- 찾는 파일이 드라이브에 없으면 추측해서 만들지 말고, ROG 에서 드라이브에 올려 달라고 말한다.

## EAI 글로벌(eAIs) 작업 지침 — `eai-global/`

EAI Global 보고서 작업(기획의도·제목·편집) 지침의 사본이다. 원본은 ROG 의
`Projects/EAI 글로벌/`이고 2026-12-16에 복사했다. 홈페이지와 무관하며 Hugo 빌드에 들어가지 않는다.

- 작업 전 `eai-global/CLAUDE.md` 부터 읽는다. 기획의도에는 `기획의도_통합지침.md` 전문을 붙인다.
- 지침이 말하는 Chrome 조작(eAIs 대시보드)과 로컬 벡터 DB·허브(맞춤지침 작성)는 클라우드에서 쓸 수 없다.
  클라우드에서는 지침을 읽고 기획의도·제목·문장 초안을 쓰는 데까지 하고, 대시보드 입력은 ROG 에서 한다.
- 원본이 바뀌면 이 사본은 낡는다. 어긋나 보이면 ROG 원본을 기준으로 한다.

## 구조

```
data/en/ · data/ko/   ← 페이지 내용의 정본. 여기만 고치면 양쪽 언어가 바뀐다
content/*.md          ← 제목·nav 순서(weight)·레이아웃만 담은 껍데기. 본문 없음
layouts/              ← Hugo 템플릿. 내용은 들어가지 않는다
static/css/style.css  ← 스타일시트 전부(단일 파일)
static/img/           ← network.svg(히어로 모티프) · favicon.svg · cv/page-N.png — 전부 생성물
_build/               ← 생성 스크립트 둘. 산출물을 손으로 고치지 말 것
data/cv_pages.yaml    ← 생성물. CV 지면 목록·PDF 해시
static/files/         ← choi-cv.pdf
.github/workflows/    ← main 에 push 하면 Hugo 0.142.0 으로 빌드해 Pages 로 발행
```

**내용을 고칠 때는 `data/<lang>/*.yaml` 만 건드린다.** 템플릿을 고쳐야 한다면 그것은
새 구성요소가 필요하다는 뜻이다.

| 파일 | 담는 것 |
|---|---|
| `site.yaml` | 이름·소속·히어로 문구·소개 본문·홈 섹션 제목·UI 문자열 |
| `research.yaml` | 연구 영역 5개(본문 + 진행 중인 갈래) |
| `publications.yaml` | 게재 논문. `groups[].entries` 가 `entries[].id` 를 순서대로 참조 |
| `wip.yaml` | 진행 중인 논문과 초록 |
| `seminars.yaml` | 세미나와 소속. `sections[].entries[]` 두 겹이다 |
| `teaching.yaml` | 강의. 구조는 `seminars.yaml` 과 같다(`sections[].entries[]`). 레이아웃 `teaching.html` |
| `resources.yaml` | 자료와 도구 링크 |
| `cv.yaml` | 이력서 페이지 문구 |

두 언어의 **키 구조는 반드시 같아야 한다.** 한쪽에만 키를 더하면 다른 언어에서
`StrictUndefined` 가 아니라 빈칸으로 조용히 새어 나간다.

## 히어로 배경

`static/img/network.svg` 는 손으로 그린 것이 아니라 **`Projects/3d-network-sculpture`
의 조형물 기하에서 뽑은 것**이다. 렌더 PNG 를 따지 않고 `prims_v3_150mm.json`
(실린더 391·구 226·토러스 6)을 직접 투영해 단순화한다 — 겉껍질의 대원(大圓),
솎아낸 안쪽 가새, 마디 몇 개. 파비콘은 같은 기하를 16px 에서 읽히는 데까지 줄인 것이다.

```bash
python _build/make_hero_motif.py              # static/img/network.svg
python _build/make_hero_motif.py --favicon    # static/img/favicon.svg
python _build/make_hero_motif.py --az 40 --el 8   # 시점 바꾸기
```

- **파비콘에서 넓은 고리 셋을 고르면 안 된다** — 셋 다 정면이라 찌그러진 원 하나로 보인다.
  가장 정면인 고리 하나 + 가장 옆면인 고리 둘이라야 혼천의 형태가 된다.
- 조형물 폴더 경로가 스크립트 안에 절대경로로 박혀 있다. 그 폴더가 없으면 돌지 않지만,
  **SVG 는 저장소에 커밋되어 있으므로 빌드에는 지장이 없다.**

## 이력서

이력서 페이지는 **PDF 링크 하나**다. 브라우저 PDF 뷰어를 `iframe` 으로 끼우면 어두운
패널이 페이지와 따로 놀고 iOS 에서는 아무것도 뜨지 않으며, 지면을 이미지로 미리 렌더하는
방식은 PDF 를 갈 때마다 다시 뽑아야 해서 묵은 이력서가 남는다. 둘 다 접었다.

**PDF 의 정본은 `_build/cv/choi-cv.tex` 다.** 내용을 고치면 다시 조판해서 복사한다.

```bash
xelatex -output-directory=_build/cv _build/cv/choi-cv.tex   # 두 번 돌린다(상호참조)
cp _build/cv/choi-cv.pdf static/files/choi-cv.pdf
```

- 본문 글꼴은 **TeX Gyre Termes**다. TeX Live 에 딸려 오므로 시스템 글꼴에 기대지 않고,
  Chosŏn 의 ŏ 같은 라틴 확장 문자도 그대로 낸다.
- **오른쪽 끝 연도는 `\rightdate`** 로 붙인다. 맨 `\hfill` 은 본문이 오른쪽 여백까지
  차면 벌어질 자리가 없어 연도가 마지막 낱말에 들러붙는다(`Hawaii Press.forthcoming`).
- 같은 내용의 마크다운본이 `Projects/Jobs/Choi_CV.md` 에도 있다. **한쪽만 고치면 갈라진다.**

## 실라버스

강의 페이지 맨 아래 「실라버스」 칸과 강좌 카드의 `syllabus:` 배지가 `static/files/syllabi/*.pdf` 를
가리킨다. **PDF 의 정본은 `_build/syllabi/src/*.md`(공개용 본문)다.** 원본 강의계획서는 각 강의
폴더와 구글 드라이브(빌켄트)에 그대로 있고, 공개판에서는 연락처·연구실·강의실·수업 시간·날짜,
비공개 링크(claude.ai·구글 문서), 미간행 원고, 운영 공지를 뺐다.

```bash
py -3.14 _build/syllabi/make_public_kgu.py       # 경기대 세 과목 원본 → src/ (서울대 셋은 src/ 를 손으로 고친다)
py -3.14 _build/syllabi/make_public_bilkent.py   # 빌켄트 docx(G:) → src/
py -3.14 _build/syllabi/build_pdfs.py            # src/*.md → static/files/syllabi/*.pdf
```

- weasyprint·markdown 은 `py -3.14` 에만 있다(공용 venv 에는 없다).
- make_public_* 는 고칠 자리를 정확히 못 찾으면 멈춘다. 원본이 바뀌어 멈추면 그 자리를 다시 맞춘다.
- 새 실라버스를 올리면 `data/{en,ko}/teaching.yaml` 의 `syllabi.entries` 와 해당 강좌의 `syllabus:` 를 함께 고친다.

## 빌드

Hugo 바이너리는 저장소에 없다. 로컬에서 볼 때는 내려받아 쓴다.

```bash
# 발행 경로 그대로 빌드 (GitHub Action 과 같은 결과)
hugo --gc --minify

# 로컬 미리보기 — baseURL 을 반드시 덮어쓸 것. 안 그러면 /distanthead/ 로 링크가 깨진다
hugo --gc -b "http://localhost:8099/" -d /tmp/preview
python -m http.server 8099 --directory /tmp/preview
```

## AI·검색엔진용 출력

템플릿이 `data/` 에서 자동으로 뽑으므로 따로 손볼 파일은 없다.

- **`/llms.txt`·`/ko/llms.txt`** — AI 에이전트용 색인. **`/llms-full.txt`** — 모든 페이지 본문을 한 마크다운으로.
  홈 페이지의 추가 출력 형식이다(`hugo.toml` 의 `outputFormats`, 템플릿 `layouts/index.llms*.txt`).
  새 페이지를 더하면 `layouts/partials/fn/page-data.html` 의 레이아웃→데이터 대응표와
  `index.llmsfull.txt` 에 그 절을 함께 넣는다.
- **meta description** 은 홈이 `site.meta_description`, 나머지는 「이름 — 페이지 제목. 그 데이터의 `lede`」다.
  `lede` 를 고치면 검색 요약도 바뀐다.
- **JSON-LD**(`layouts/partials/jsonld.html`) — WebSite·Person·현재 페이지. 논문 페이지는 영문 데이터에서
  `ScholarlyArticle` 을 만든다. 국문 논문은 `original` 이 `name`, 영문 번역이 `alternateName` 이다.
  본인만 가리키는 다른 프로필(Google Scholar, Wikidata 등)은 `site.yaml` 의 **`same_as`** 에 더한다.
  학과 교수소개 목록은 여러 사람이 함께 있으므로 `same_as` 가 아니라 `department_url`(→ `worksFor` 의 `url`)에 둔다.
- **`robots.txt`·사이트맵은 도메인 루트에서만 읽힌다.** `/distanthead/robots.txt` 는 크롤러가 보지 않으므로
  실제 robots 는 `simoninhochoi/simoninhochoi.github.io` 저장소의 루트 파일이다.

## 함정

- **YAML 스칼라 안의 `: ` 는 매핑으로 읽힌다.** 논문 제목은 거의 다 콜론 이중 구조라
  이 문제를 반드시 만난다. `- "「사대의 국제정치이론: 일어난 미래로서 병자호란」"` 처럼
  **큰따옴표로 감쌀 것.** 감싸지 않으면 빌드가 `mapping values are not allowed` 로 죽는다.
- **`range` 안에서 `$` 는 반복 항목이 아니라 페이지다.** 항목의 다른 필드를 쓰려면
  `{{- $e := . }}` 로 먼저 묶는다(`layouts/_default/seminars.html` 참조).
- **`html { font-size: 150% }`** 가 걸려 있어 모든 rem 값이 1.5배로 읽힌다. circle-of-fish
  에서 그대로 가져온 것이고, 좁은 화면에서는 125% → 108% 로 내려간다. **새 규칙을 쓸 때
  보통 감각의 rem 을 쓰면 1.5배로 커진다.**
- **그리드 트랙은 `minmax(min(Xrem, 100%), 1fr)`** 로 쓴다. `min()` 없이 쓰면 트랙이
  뷰포트보다 넓어져 휴대폰에서 문서 전체가 가로로 넘친다.
- **헤드리스 크롬 스크린샷은 믿지 말 것.** 윈도우 배율 때문에 CSS 뷰포트가 최소 485px
  로 고정되고, `--window-size=390` 을 줘도 485px 로 그린 화면을 390px 로 **잘라서** 저장한다.
  잘려 보이는 것은 레이아웃 버그가 아니다. 진짜 좁은 화면을 재려면 **390px iframe**
  안에 페이지를 띄우고 `documentElement.scrollWidth` 를 읽는다.
- **nav 라벨이 길면 헤더가 두 줄로 접힌다.** 페이지 제목과 따로 짧은 라벨을 주려면
  `content/*.md` 앞머리에 `nav_title` 을 쓴다(`세미나와 소속` → nav 는 `세미나`).
  1100px 아래에서는 헤더가 알아서 세로로 쌓이므로 그 위 구간만 신경 쓰면 된다.
- **언어 전환은 `.AllTranslations`** 로 돈다. 같은 페이지의 다른 언어판으로 가며
  홈으로 떨어지지 않는다. `content/x.md` 와 `content/x.ko.md` 의 **파일 이름이 짝을
  이룰 때만** 연결된다.
- **CV PDF 를 갈면 `_build/make_cv_preview.py` 를 반드시 다시 돌린다.** 이력서 페이지는
  PDF 를 브라우저 뷰어로 끼우지 않고 **미리 렌더한 지면 이미지**로 보여주기 때문에,
  스크립트를 안 돌리면 새 PDF 를 올려도 화면에는 옛 이력서가 계속 걸려 있다.
  `data/cv_pages.yaml` 의 `source_sha` 가 현재 PDF 의 해시와 같은지로 확인할 수 있다.
- `static/files/choi-cv.pdf` 는 사이트 본문과 **따로 논다** — 소속을 바꿔도 PDF 는 그대로다.

## 표기

- 국문 소속은 **「경기대학교 정치외교학전공」**(「정치외교학과」 아님),
  영문은 "Department of Political Science and International Relations, Kyonggi University".
- 서지(저자·제목·게재지)는 **원어 그대로** 둔다. 국문 논문은 국문 제목이 정본이고
  영문판에서는 영문 번역 제목을 쓰되 국문 원제를 함께 보인다(`original` 필드).
- 국문 본문은 **한다체**(학술 문체)다. 슬라이드나 정책 글의 문체를 섞지 않는다.
  문체 규약은 `Projects/문체/` 와 `inho-paper-style`·`inho-english-style` 스킬에 있다.
