# diorocinante.github.io

diorocinante의 개인 블로그입니다. 주소: <https://diorocinante.github.io>

[Chirpy](https://github.com/cotes2020/jekyll-theme-chirpy) 테마를 쓰고, GitHub Actions가 자동으로 빌드해 배포합니다.

## 글 쓰는 법

1. `_templates/` 에서 알맞은 양식을 복사해 `_posts/` 에 넣습니다.
2. 파일 이름은 `날짜-영문-제목.md` 형식으로 짓습니다. 예: `2026-12-20-first-movie.md`
3. 맨 위 `---` 사이의 `title`, `date`, `tags` 를 고치고 본문을 씁니다.
4. 커밋하고 push하면 몇 분 뒤 블로그에 반영됩니다.

> `date` 가 지금보다 미래이면 글이 게시되지 않습니다.

## 카테고리

| 카테고리 | 양식 | `categories` 값 |
|---|---|---|
| 일상과 생각 | `_templates/daily.md` | `[일상과 생각]` |
| 일상의 비평 | `_templates/daily.md` | `[일상의 비평]` |
| 정치와 사회 | `_templates/daily.md` | `[정치와 사회]` |
| 영화 감상 | `_templates/movie.md` | `[감상, 영화]` |
| 독서 감상 | `_templates/book.md` | `[감상, 책]` |
| 수학 공부 | `_templates/math.md` | `[수학 공부]` |
| 학습자료(중고등기준) | `_templates/learning.md` | `[학습자료(중고등기준)]` |

카테고리 페이지에 보이는 순서는 `_data/category_order.yml` 에서 정합니다.

## 수식

모든 글에서 LaTeX 수식을 쓸 수 있습니다.

- 문장 속 수식: `$$ a^2 + b^2 = c^2 $$`
- 한 줄 수식: 위아래를 빈 줄로 띄운 `$$ ... $$`

## 첨부 파일

학습자료 원본(PDF, HWP, PPT 등)은 `assets/files/learning/` 에 넣고 글에서 링크합니다.

```markdown
[학습지 내려받기](/assets/files/learning/파일이름.pdf)
```

파일 이름은 영문, 숫자, `-` 로 짓는 것이 안전합니다. 한 파일이 100MB를 넘으면 올릴 수 없습니다.
