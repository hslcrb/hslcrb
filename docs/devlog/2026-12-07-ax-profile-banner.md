# 2026-12-07 | 프로필 첫 화면에 AX 배너를 올리다

기존 프로필은 이름과 ‘가능성을 구현하는 Creator’라는 소개 문구로 시작했다. 이번에는 그 위에 AX 배너를 올려, 프로필을 열면 ‘더 놀라운 혁신으로’라는 문구를 먼저 만나도록 했다. [배너 적용 커밋](https://github.com/hslcrb/hslcrb/commit/3fdd6d9d94686478aa0e5027f5b8a50acf3d0d26)

## 배너와 대체 텍스트

전달받은 [SVG](../../images/ax.svg)와 [WebP](../../images/ax.webp)를 `images/`에 함께 보관했다. README에는 확대해도 글자가 선명한 SVG를 사용했다. 저장소 안에서 이미지를 찾을 수 있도록 루트 README의 첫 줄에 상대경로를 썼다.

```markdown
![AX, 더 놀라운 혁신으로](./images/ax.svg)
```

WebP에는 검은 바탕 중앙에 흰 글씨로 ‘AX’가 크게 쓰여 있고 그 아래에 ‘더 놀라운 혁신으로’가 적혀 있다. 대체 텍스트는 두 줄을 위에서 아래로 읽는 순서에 맞췄다.

## 최초 등록 때 확인한 내용

배너 적용 커밋에서 README의 첫 두 줄에 이미지와 빈 줄이 추가된 것을 확인했다. 업로드한 두 파일의 Git 객체 해시도 첨부 원본에서 `git hash-object`로 계산한 값과 각각 일치했다.

| 파일 | Git 객체 해시 |
| --- | --- |
| `images/ax.svg` | `2c467e8c97fa5020ec1d62863b4e6079f5c2aa8f` |
| `images/ax.webp` | `6ce5f25b31944c049733dde85cb71b5d23e6f21a` |

## 같은 날 수정한 글자 아웃라인

첫 SVG는 ‘AX’와 ‘더 놀라운 혁신으로’를 두 개의 `<text>` 요소로 그렸고, `font-family`에 `SUITE-ExtraBold, SUITE`를 지정했다. 이 방식은 보는 기기에 설치된 글꼴에 따라 획 모양과 글자 폭이 달라질 수 있다.

새로 받은 SVG를 같은 `images/ax.svg` 경로에 올렸다. 영문과 한글의 흰색 글자 윤곽이 10개의 `<path>` 요소에 들어 있다. SVG에 글꼴을 지정하는 속성과 `<text>`, `<tspan>` 요소가 없는 것을 확인했다. 프로필에서 배너를 읽을 때는 README의 대체 텍스트 ‘AX, 더 놀라운 혁신으로’가 문구를 전달한다. [아웃라인 교체 커밋](https://github.com/hslcrb/hslcrb/commit/20986300c9d6eb80655637acda530638f5484bae)

새 SVG의 `viewBox`는 처음과 같은 `0 0 1366 772`다. Inkscape에서 WebP와 같은 2048 × 1158픽셀로 렌더링해 검은 배경 위에서 비교했다. 밝기 128 이상인 글자 영역은 두 이미지 모두 가로 635~1416픽셀, 세로 422~793픽셀에 놓였다. 저장소 루트에서 `git hash-object images/ax.svg`를 실행하면 교체본의 해시 `56528fbe23a9e34d7ac934fb714ef1635a80bac8`를 확인할 수 있다.

[프로필 README](../../README.md) · [개발기 목록](README.md)
