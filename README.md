# Math · 대학 수학 독학 교재
수학을 다시 시작하는 대학 졸업자가 구체적인 관찰에서 정의와 증명으로 나아가는 한국어 교재다.

[학습 사이트](https://lorenzinisignal.github.io/basic_math/) · [표준 교재](docs/curriculum/stage-01/S01-L002.html) · [작업 기록](reviews/progress.md)

재개할 때 README.md와 AGENTS.md를 먼저 읽는다. docs/가 정적 사이트 루트다. 로컬에서는 python3 -m http.server 8000 --directory docs 로 열 수 있다. templates/lesson.html의 표식을 채우고 docs/curriculum 아래에 저장한다. docs/data/curriculum.json에는 메타데이터만 넣는다. 인덱스와 이전·다음 표시를 함께 점검한다. tests/의 검증과 풀이 검산을 마치고 main의 /docs를 GitHub Pages에서 배포한 다음 실제 주소를 연다.

학습자는 예제를 읽고 문제를 종이에 푼 뒤 힌트와 해설을 연다. 개인 답안과 회고는 Drive, 완료 체크는 기존 Sheets에서 관리한다. GitHub에는 공개용 교재와 익명 검수 기록만 둔다.


이번 표준안의 Pages 빌드는 main에서 성공했다. 공개 루트의 배포 파일과 main/docs의 내용이 일치한다. 초기 배포 점검 시 만든 gh-pages 브랜치는 당시 docs의 스냅샷이다. 편집은 main/docs에서 한다. 배포 설정 화면에는 관리자 로그인이 필요하다.
