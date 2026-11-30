# Math · 대학 수학 독학 교재
수학을 다시 시작하는 대학 졸업자가 구체적인 관찰에서 정의와 증명으로 나아가는 한국어 교재다.

[학습 사이트](https://lorenzinisignal.github.io/basic_math/) · [표준 교재](docs/curriculum/stage-01/S01-L002.html) · [작업 기록](reviews/progress.md)

재개할 때 README.md와 AGENTS.md를 먼저 읽는다. docs/가 정적 사이트 루트다. 로컬에서는 python3 -m http.server 8000 --directory docs 로 열 수 있다. templates/lesson.html의 표식을 채우고 docs/curriculum 아래에 저장한다. docs/data/curriculum.json에는 메타데이터만 넣는다. 인덱스와 이전·다음 표시를 함께 점검한다. tests/의 검증과 풀이 검산을 마치고 main의 /docs를 GitHub Pages에서 배포한 다음 실제 주소를 연다.

학습자는 예제를 읽고 문제를 종이에 푼 뒤 힌트와 해설을 연다. 개인 답안과 회고는 Drive, 완료 체크는 기존 Sheets에서 관리한다. GitHub에는 공개용 교재와 익명 검수 기록만 둔다.


이번 표준안의 Pages 빌드는 main에서 성공했다. 공개 루트의 배포 파일과 main/docs의 내용이 일치한다. 초기 배포 점검 시 만든 gh-pages 브랜치는 당시 docs의 스냅샷이다. 편집은 main/docs에서 한다. 배포 설정 화면에는 관리자 로그인이 필요하다.

## 기초 진단과 1단계 공개본
[기초 진단](docs/curriculum/stage-00/S00-D001.html)과 [1단계 20권](docs/curriculum/index.html)을 학습 순서대로 제공한다. [로드맵](docs/roadmap.html)은 0~5단계 선수관계, 예상 학습량과 단계 평가 기준을 설명한다. 학습 완료 상태는 개인 체크리스트에서 관리한다. tests/check.py는 내부 링크와 표준 교재를, tests/stage.py는 전체 21권의 브라우저 동작을 검증한다. Python 3, Playwright, Chromium을 사용하며 CHROMIUM_PATH로 브라우저 실행 경로를 지정할 수 있다.
