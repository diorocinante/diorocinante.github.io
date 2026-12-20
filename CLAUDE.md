# CLAUDE.md

diorocinante의 개인 블로그 저장소입니다. Jekyll과 Chirpy 테마(`jekyll-theme-chirpy ~> 7.6`)로 만들었고, 주소는 <https://diorocinante.github.io> 입니다.
글 쓰는 법, 카테고리, 수식, 첨부 파일 규칙은 README.md에 있습니다.

## 변경 반영 방식 (저장소 주인이 정함)

- 변경은 PR 없이 **main에 바로 반영**한다. 저장소 주인이 2026-12-19에 허락했다.
- 순서:
  1. `git fetch origin main` 으로 받은 뒤, 세션 작업 브랜치를 main에 맞춘다(fast-forward).
  2. 작업 브랜치에 커밋한다.
  3. 작업 브랜치와 main에 모두 push한다: `git push -u origin <작업 브랜치>` 다음 `git push origin HEAD:main`
  4. 배포 워크플로("Build and Deploy") 결과를 확인한다:
     `gh api "repos/diorocinante/diorocinante.github.io/actions/runs?head_sha=<커밋 SHA>"`
  5. 블로그 주소에 접속할 수 있으면 실제 페이지에서 반영을 확인한다.
- main push가 거절되면(다른 곳에서 커밋이 먼저 들어간 경우) force-push 하지 않는다. fetch 후 합쳐서 다시 올린다.
- 다른 세션이 연 PR은 저장소 주인이 요청할 때 머지한다.
- 커밋 메시지는 한국어로 짧게 쓴다. 기존 기록을 참고한다.

## 배포

- main에 push하면 `.github/workflows/pages-deploy.yml` 이 Jekyll 빌드, htmlproofer 검사(내부 링크만), GitHub Pages 배포를 차례로 실행한다. 보통 몇 분 안에 끝난다.
- README.md, LICENSE, .gitignore 만 바꾼 push는 배포가 돌지 않는다(paths-ignore).
- htmlproofer는 깨진 내부 링크나 없는 첨부 파일이 있으면 배포를 실패시킨다. 링크를 넣을 때 실제 경로를 확인한다.

## 사이트 구조 메모

- `_posts/`: 글
- `_tabs/`: 상단 메뉴 페이지(소개, 아카이브, 카테고리, 태그)
- `_templates/`: 글 양식(사이트에 나가지 않음)
- `assets/files/learning/`: 학습자료 첨부 파일
- 모든 글에 수식(`math: true`), 댓글, 목차가 기본으로 켜져 있다(`_config.yml` 의 defaults).
- `permalink: /posts/:title/` 는 바꾸지 않는다. 바꾸면 기존 글 주소가 모두 깨진다.
- 댓글은 giscus를 쓴다(저장소 Discussions의 Announcements 카테고리).
- 글의 `date` 가 현재 시각보다 미래이면 게시되지 않는다. 시간대는 `+0900` 이다.
- 루트에 새 파일(.md 등)을 추가하면 사이트에 그대로 공개될 수 있다. 공개하지 않을 파일은 `_config.yml` 의 `exclude` 에 넣는다. 이 CLAUDE.md도 그렇게 제외해 두었다.

## 작업 환경 메모 (Claude Code 클라우드 세션)

- 클라우드 환경 "diorocinante.github.io" 를 쓰면 블로그 주소에 접속해 실제 페이지를 확인할 수 있다. Default 환경에서는 이 주소가 막힌다.
- GitHub Pages 설정 API(`repos/.../pages`)는 세션 프록시가 막는다. Pages 설정 변경은 저장소 주인이 GitHub 웹에서 한다.
