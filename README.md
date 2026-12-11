<p align="center">
  <a href="https://rheehose.com/"><strong>리라이프</strong></a> ·
  <a href="https://rhee.life/"><strong>리메인</strong></a> ·
  <a href="https://iristheme.rhee.life/"><strong>더 아이리스 플랫폼</strong></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./images/profile-hero-dark.svg">
  <img src="./images/profile-hero.svg" alt="Rheehose. 만들고, 살피고, 다시 고칩니다. 화면과 도구를 다루는 작업을 표현한 그래픽" width="1200">
</picture>

# 이호세 · Rheehose

**화면을 설계하고, 브라우저와 로컬에서 쓰는 도구를 만듭니다.**

Figma로 흐름을 그리고 코드로 구현합니다. Java 실습 환경을 브라우저로 옮기고, 폰트 파일을 기기 안에서 변환하고, 웹페이지를 아카이브로 남기는 작업을 하고 있습니다. 글자와 화면의 모양을 다루는 일부터 그 뒤에서 돌아가는 저장과 실행까지, 직접 만들어 보며 관심을 넓혀 갑니다.

결과물 옆에는 개발기를 남깁니다. 무엇을 바꿨는지, 어떤 선택을 했는지, 어디까지 확인했는지 함께 볼 수 있도록 하기 위해서입니다. 만들어 둔 것과 다시 고쳐 온 과정을 이곳에 모았습니다.

[대표 작업](#대표-작업) · [포트폴리오](https://iristheme.rhee.life/) · [기록](https://www.rheehose.com/blog) · [연락](https://www.rheehose.com/contact)

## 대표 작업

### PlayTheClipse

Java와 JSP를 실습하기 위해 JDK와 개발 도구를 먼저 설치해야 하는 과정을 브라우저로 옮겼습니다. Java를 컴파일하고 실행하는 워크벤치에 Oracle 문법 호환 교육용 SQL 엔진과 JDBC, 서블릿·JSP 실행 흐름을 연결했습니다. 실제 Oracle 서버를 띄우는 방식은 아니며, 지원하는 Java·SQL·JSP 범위는 프로젝트 문서에 적었습니다.

`Java` `WebAssembly` `JSP` `SQL`

[실행](https://hslcrb.github.io/playtheclipse/) · [소스](https://github.com/hslcrb/playtheclipse) · [개발기](https://github.com/hslcrb/playtheclipse/blob/main/docs/DEVLOG.md)

### Wayglass

페이지를 수집해 WARC와 WACZ로 묶고, 저장된 자료를 로컬에서 다시 열어 보는 웹 아카이버입니다. Rust 코어와 Heritrix를 사용합니다. 별도 데이터베이스에만 남은 정보 때문에 아카이브를 옮기기 어려워지지 않도록 파일 자체에 자료를 담았습니다. CLI는 JSON 출력과 종료 코드를 문서화해 다른 도구에서도 호출할 수 있게 했습니다.

`Rust` `Heritrix` `WARC` `WACZ`

[CLI 릴리스 v0.1.0](https://github.com/hslcrb/wayglass/releases/tag/v0.1.0) · [소스](https://github.com/hslcrb/wayglass) · [개발기](https://github.com/hslcrb/wayglass/blob/main/docs/DEVLOG.md)

### 도시 캐릭터

수원이와 고양고양이의 공개된 모습을 관찰해 Blender에서 입체로 다시 만들었습니다. 모델을 GLB로 내보내 Three.js 뷰어에 올리고, 인사와 기쁨 같은 동작을 버튼으로 바꿔 볼 수 있게 했습니다. 형태를 만드는 과정과 표정·움직임을 다듬은 기록을 함께 남긴 비공식 팬 프로젝트입니다.

`Blender` `GLB` `Three.js`

[3D 뷰어](https://krcitychars.rhee.life) · [소스](https://github.com/hslcrb/korea-cities-characters) · [제작기](https://github.com/hslcrb/korea-cities-characters/blob/main/docs/DEVLOG.md)

### The Switcher

TTF, OTF, WOFF, WOFF2를 파일 업로드 없이 브라우저에서 변환합니다. 폰트의 원래 윤곽을 유지하며 설치용과 웹용 형식을 오갈 수 있게 했습니다. TTF와 CFF의 곡선을 서로 다시 그리는 변환은 하지 않으며, 가능한 출력 형식을 화면과 문서에 구분해 안내합니다.

`TypeScript` `Font`

[웹 앱](https://switcher.rhee.life/) · [소스](https://github.com/hslcrb/theswitcher) · [설계와 제약](https://github.com/hslcrb/theswitcher/blob/main/docs/ARCHITECTURE.ko.md)

### JSONote

노트를 JSON 파일로 보관하고, 로컬 폴더나 GitHub 저장소와 연결하는 작업공간입니다. 목록·표·보드로 내용을 정리하고 MCP 도구 연결도 다룹니다. 노트의 화면과 파일로 남는 구조를 함께 살펴보는 프로젝트입니다.

`Next.js` `TypeScript` `GitHub API` `MCP`

[웹 앱](https://jsonote.rheehose.com/) · [소스](https://github.com/hslcrb/jsonote) · [개발 기록](https://github.com/hslcrb/jsonote/blob/main/docs/development/integrated-history.md)

### HANBOM DATA

교육 공공데이터를 웹 화면과 REST API, 읽기 전용 MCP로 연결합니다. 공지 RSS, 급식·시간표·학사일정, 대학 교육여건 자료를 조회할 수 있습니다. 공식 데이터의 출처와 조회 조건을 안내하는 비공식 서비스이며, 학교나 교육기관이 운영하는 서비스는 아닙니다.

`TypeScript` `Next.js` `REST` `MCP`

[사이트](https://data.hanbom.rhee.life/) · [MCP 연결](https://mcp.hanbom.rhee.life/mcp-setup) · [소스](https://github.com/hslcrb/mcp-for-hanbom) · [개발기](https://data.hanbom.rhee.life/development)

## 기술을 쓰는 자리

| 만드는 일 | 사용하는 도구와 기술 | 작업에서 확인하기 |
| --- | --- | --- |
| 화면 설계와 웹 구현 | Figma, HTML, CSS, JavaScript, TypeScript, React, Next.js | The Switcher, JSONote, IRIS |
| 실행 환경과 파일 도구 | Java, WebAssembly, Rust, WARC/WACZ, 폰트 포맷 | PlayTheClipse, Wayglass, The Switcher |
| 입체와 움직임 | Blender, GLB, Three.js | 도시 캐릭터 |
| 데이터와 도구 연결 | REST API, MCP, GitHub API, Cloudflare | HANBOM DATA, JSONote, Wayglass |

## 그 밖의 작업

<details>
<summary>파일 도구와 편집기, 시각 실험 더 보기</summary>

- [imchips](https://github.com/hslcrb/imchips): 여러 이미지의 크기와 형식을 브라우저에서 바꾸는 작업실. [웹 앱](https://imchips.rhee.life/)
- [dayreco](https://github.com/hslcrb/dayreco): 브라우저에서 녹음하고 같은 기기에 저장하는 도구. [웹 앱](https://dayreco.rhee.life/)
- [Loadit](https://github.com/hslcrb/loadit): 다운로드, 선택 텍스트 저장, 페이지 아카이빙을 위한 Chrome 확장.
- [LabelStudio](https://github.com/hslcrb/LabelStudio): FIG 호환 파일과 Figma 문서를 다루는 디자인 편집기.
- [Reisian](https://github.com/hslcrb/reisian): 화면을 조정해 사이트로 내보내는 로컬 우선 비주얼 스튜디오.
- [pyflask_sleek-ytdownloader](https://github.com/hslcrb/pyflask_sleek-ytdownloader): Flask와 yt-dlp로 만든 미디어 아카이버.
- [thedecoder](https://github.com/hslcrb/thedecoder): 제어 흐름을 그림으로 보여 주는 어셈블리 디스어셈블러 IDE.
- [fontchanger](https://github.com/hslcrb/fontchanger): 안드로이드 시스템 글꼴 교체 앱.
- [pycryptor-cli](https://github.com/hslcrb/pycryptor-cli): Termux에서도 사용하는 AES-256 암복호화 CLI.
- [must-have-love-ascii](https://github.com/hslcrb/must-have-love-ascii): 한글 글꼴을 래스터화해 3D 아스키 아트로 만든 뮤직비디오.

[모든 저장소 보기](https://github.com/hslcrb?tab=repositories)

</details>

## 만드는 방식

기기 안에서 처리할 수 있는 파일은 원격 처리 서버로 보내지 않는 방식을 먼저 살핍니다. 폰트 변환과 이미지 작업, 녹음 도구에서 그런 선택을 했습니다. 데이터가 어디로 가는지는 각 프로젝트의 구조와 개인정보 안내에 적습니다.

도구를 만든 뒤에는 지원하는 형식과 아직 안 되는 것을 문서에 남깁니다. 작업을 이어받는 사람이나 도구가 같은 기준으로 다룰 수 있도록 JSON 출력, 종료 코드, 읽기 전용 API 같은 사용 방식을 정리합니다. 코드와 외부 자료의 출처·라이선스도 프로젝트별로 구분합니다.

## GitHub 활동

<a href="https://github.com/hslcrb#contributions">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./images/contributions-2026-12-11-dark.svg">
    <img src="./images/contributions-2026-12-11.svg" alt="2026년 12월 11일 GitHub 공식 기여 달력 스냅샷. 표시 기간 2025년 12월 7일부터 2026년 12월 11일까지, 총 29,521회." width="1200">
  </picture>
</a>

2026년 12월 11일 공식 달력에서 읽은 기록입니다. 위 그림은 날짜가 고정된 스냅샷이며 자동 갱신되지 않습니다. [현재 기여 기록](https://github.com/hslcrb#contributions) · [날짜별 원자료](docs/profile/contributions-2026-12-11.json)

<details>
<summary>외부 서비스 활동 그래프 펼치기</summary>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=hslcrb&amp;hide_border=true&amp;background=00000000&amp;border=30363d&amp;stroke=58a6ff&amp;ring=58a6ff&amp;fire=ff7b72&amp;currStreakNum=ffffff&amp;currStreakLabel=58a6ff&amp;sideNums=58a6ff&amp;sideLabels=c9d1d9&amp;dates=8b949e">
    <img alt="GitHub 기여 누계와 현재·최장 연속 활동 기록" src="https://streak-stats.demolab.com/?user=hslcrb&amp;hide_border=true&amp;background=00000000&amp;border=d0d7de&amp;stroke=0969da&amp;ring=0969da&amp;fire=cf222e&amp;currStreakNum=1f2328&amp;currStreakLabel=0969da&amp;sideNums=0969da&amp;sideLabels=57606a&amp;dates=6e7781" height="165">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=hslcrb&amp;bg_color=00000000&amp;color=8b949e&amp;line=58a6ff&amp;point=ffffff&amp;area=true&amp;area_color=1f6feb&amp;hide_border=true">
    <img alt="최근 31일의 일별 GitHub 기여 그래프" src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=hslcrb&amp;bg_color=00000000&amp;color=57606a&amp;line=0969da&amp;point=1f2328&amp;area=true&amp;area_color=54aeff&amp;hide_border=true">
  </picture>
</p>

GitHub 기여 데이터를 바탕으로 외부 서비스가 그리는 그래프입니다. 최신 집계는 [GitHub 공식 기여 기록](https://github.com/hslcrb#contributions)에서 볼 수 있습니다. 기여 수는 참여 기록이며 작업의 품질을 평가하는 점수로 쓰지 않습니다.

</details>

## In English

I'm Rheehose, a developer and designer who builds interfaces, browser tools, and local utilities. My projects include a browser-based Java/JSP workbench, a Rust web archiver, a font converter that processes files on your device, and 3D studies of Korean city characters.

I keep development notes alongside the work: what changed, why I changed it, and what I checked. Explore the projects above or visit [my portfolio](https://iristheme.rhee.life/).

---

[프로필 개발기](docs/devlog/README.md) · [모든 저장소](https://github.com/hslcrb?tab=repositories)

<sub>가능성을 구현하는 Creator<br>#NO_WAR &nbsp; #YES_PEACE &nbsp; #ONLY_LOVE<br>© 2026 Rhee Creative</sub>
