# 2026-12-07 | 프로필 첫 화면에 AX 배너를 올리다

기존 프로필은 이름과 ‘가능성을 구현하는 Creator’라는 소개 문구로 시작했다. 이번에는 그 위에 AX 배너를 올려, 프로필을 열면 ‘더 놀라운 혁신으로’라는 문구를 먼저 만나도록 했다. [배너 적용 커밋](https://github.com/hslcrb/hslcrb/commit/3fdd6d9d94686478aa0e5027f5b8a50acf3d0d26)

## 배너와 대체 텍스트

전달받은 [SVG](../../images/ax.svg)와 [WebP](../../images/ax.webp)를 `images/`에 함께 보관했다. README에는 확대해도 글자가 선명한 SVG를 사용했다. 저장소 안에서 이미지를 찾을 수 있도록 루트 README의 첫 줄에 상대경로를 썼다.

```markdown
![AX, 더 놀라운 혁신으로](./images/ax.svg)
```

WebP에는 검은 바탕 중앙에 흰 글씨로 ‘AX’가 크게 쓰여 있고 그 아래에 ‘더 놀라운 혁신으로’가 적혀 있다. 대체 텍스트는 두 줄을 위에서 아래로 읽는 순서에 맞췄다.

## 확인한 내용

배너 적용 커밋에서 README의 첫 두 줄에 이미지와 빈 줄이 추가된 것을 확인했다. 업로드한 두 파일의 Git 객체 해시도 첨부 원본에서 `git hash-object`로 계산한 값과 각각 일치했다.

| 파일 | Git 객체 해시 |
| --- | --- |
| `images/ax.svg` | `2c467e8c97fa5020ec1d62863b4e6079f5c2aa8f` |
| `images/ax.webp` | `6ce5f25b31944c049733dde85cb71b5d23e6f21a` |

저장소 루트에서 `git hash-object images/ax.svg images/ax.webp`를 실행하면 두 원본을 다시 대조할 수 있다.

[프로필 README](../../README.md) · [개발기 목록](README.md)
