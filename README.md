# Project Workrooms

한 대화방에서 여러 작업을 맡기고, 작업별 대화방에서 나온 결과를 원래 대화방으로 모읍니다. 발표 원고와 대본은 그대로 두고 예상 문답만 더 검토하는 식으로 사용할 수 있습니다.

## Git으로 복제하기

Git이 설치된 터미널에서 처음 한 번 실행합니다. 마지막의 `workrooms`는 새로 만들 로컬 폴더 이름입니다.

```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms
```

복제한 폴더 안에서 사용할 **제품 폴더 하나**를 프로젝트로 엽니다. 각 폴더에 숨김 설정, 스킬 지침, 실행 코드가 함께 들어 있습니다. `project-workrooms/SKILL.md`는 제품별 안내입니다.

```text
workrooms/
├── README.md
├── check_clone.py
└── project-workrooms/
    ├── SKILL.md
    ├── codex/          .agents/ + .codex/ + scripts/
    ├── antigravity/    .agents/ + scripts/
    └── claude-code/    .claude/ + .mcp.json + scripts/
```

## Codex 앱에서 시작하기

1. Codex에서 **폴더 열기**로 `workrooms/project-workrooms/codex`를 엽니다. 폴더 내용과 요청 권한을 확인한 뒤 신뢰할 수 있는 프로젝트일 때만 승인합니다.
2. 대화 입력창에서 `$project-workrooms`를 선택합니다. 목록에 없으면 현재 프로젝트의 `.agents/skills/project-workrooms/SKILL.md`를 읽고 따르도록 요청합니다.
3. 예를 들어 아래 요청을 보냅니다. 두 실행실의 링크를 열어 각 답변이 전략실에 모인 결과와 일치하는지 확인합니다.

> $project-workrooms 가상의 학회 발표를 준비해 주세요. 주제는 손목 진동으로 방향을 알려 주는 밴드입니다. 실행실 A는 영어 발표 제목 3개, 실행실 B는 영어 예상 질문 2개를 동시에 작성하고 이 대화에 결과와 방별 링크를 모아 주세요.

## 제품별 실행 위치

아래 경로는 복제한 `workrooms` 폴더 기준입니다. 각 제품에 로그인하고 해당 폴더에서 시작합니다.

| 환경 | 열 폴더 | 호출어와 준비 사항 |
|---|---|---|
| Codex 앱 | [codex](project-workrooms/codex/) | `$project-workrooms` · 목록에 없다면 [지침 파일](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md)을 지정합니다. 앱의 대화 생성·조회·후속 지시 권한이 필요합니다. |
| Antigravity CLI | [antigravity](project-workrooms/antigravity/) | `/project-workrooms` · 로그인된 `agy`와 프로젝트의 `.agents/mcp_config.json`을 사용합니다. |
| Claude Code 시험용 | [claude-code](project-workrooms/claude-code/) | `/project-workrooms` · 로그인된 `claude`와 프로젝트의 `.mcp.json`을 사용합니다. |

명령줄 방식은 `python3`로 실행되는 Python 3.9 이상과 각 제품의 실행 파일이 필요합니다. 프로젝트의 `workrooms/run_current` 도구는 요청을 받아 같은 제품의 독립 세션을 엽니다. Codex 앱은 앱의 대화 관리 기능을 우선 사용합니다. 명령줄에서 선택한 모델을 지원하지 않으면 해당 모델을 지원하는 앱에서 확인합니다.

Antigravity CLI는 `cd project-workrooms/antigravity` 후 `agy`, Claude Code는 `cd project-workrooms/claude-code` 후 `claude`로 시작합니다. 프로젝트 도구가 표시되지 않으면 작업 폴더와 프로젝트 신뢰·승인 상태를 확인합니다.

## 복제 상태 확인 및 업데이트

선택 사항입니다. 복제한 `workrooms` 폴더에서 Python 3.9 이상으로 아래 명령을 실행합니다. 표준 라이브러리만 사용합니다.

```sh
python3 check_clone.py
```

세 제품이 각각 `OK`이면 스킬 이름과 설정의 실행 명령을 확인하고 로컬 도구에서 `run_current` 목록을 읽은 것입니다. 이 점검은 모델을 호출하거나 실행실을 만들지 않습니다. 앱의 스킬 인식과 계정 권한은 실제 제품에서 확인합니다.

이미 복제했다면 같은 저장소에서 `git status --short`로 수정 사항을 확인한 뒤 `git pull --ff-only`로 업데이트합니다. 로컬 변경과 충돌하면 변경 사항을 먼저 보존합니다.

## 한 번에 시험하기

Codex에서는 아래 첫 단어를 `$project-workrooms`로 바꿉니다. 학회 발표를 준비하는 가상 사례입니다.

> /project-workrooms 이 대화를 [전략실] QuietWay 발표 준비로 삼고 새 실행실 네 개를 동시에 만들어 주세요. 지원하면 전략실 바로 아래에 A~D 순서로 고정하세요. 손목의 진동 위치로 네 방향을 알려 주는 가상 밴드입니다. 참가자 16명이 인접 방향을 혼동한다고 가정합니다. 실제 정확도와 안전성은 확인하지 않았습니다. 연구와 일정, 비용이 모두 가상임을 각 답변에 표시하세요.
>
> [실행실] A 발표 원고는 영어 슬라이드 6장 분량의 제목과 한 문장씩, B 영어 대본은 5분 분량의 6단락, C 예상 문답은 영어 4쌍, D 일정·경비는 한국어로 작성하세요. 4월 12일 입실, 13~17일 행사, 18일 퇴실입니다. 항공 140만 원, 숙박 1박 16만 원, 식비 하루 5만 원씩 7일, 교통 총 9만 원입니다. 등록비는 별도입니다. 숙박만 하루 더 늘릴 때의 금액도 계산하세요.
>
> 네 방의 최초 답변을 확인한 후 같은 C에만 기존 문답 네 쌍을 그대로 두고 검증 문답 두 쌍을 더하도록 지시하세요. 각 방에는 읽기 좋은 본문을 남기고 전략실에 방별 링크 또는 대화 ID와 최신 결과를 모아 주세요.

## 결과 확인

- 전략실과 네 실행실의 대화 ID가 모두 다른지 확인합니다. A·B·D는 답변을 한 번씩만 작성하고 C의 같은 대화에서 문답이 4쌍에서 6쌍으로 늘어야 합니다.
- 6박 7일의 1인 경비는 280만 원입니다. 다른 조건을 유지하고 숙박만 하루 늘리면 296만 원입니다.
- macOS의 Codex 앱과 Antigravity CLI 1.6.4에서 위 유형의 작업을 각각 한 번 지시해 결과 취합까지 확인했습니다. Codex 앱에서는 지침 파일을 지정했고 Antigravity CLI에서는 해당 세션에 실행 도구를 허용했습니다. CLI 목록에서는 대화 제목과 ID를 확인했습니다. 고정 표시와 A~D 순서는 보장되지 않습니다.
- Claude Code는 모의 시험만 진행했습니다. Windows와 Antigravity 데스크톱 앱은 실기 검증 전입니다. 설치 환경에 따라 스킬 검색과 최초 권한 승인이 필요할 수 있습니다.

## 운영 범위

한 요청은 실행실 네 개, 후속 포함 여덟 단계까지 지원합니다. 각 제품은 자체 대화만 사용합니다. 한 방에서 다른 방의 완료 여부를 판단하지 않도록 전략실이 후속 작업의 시작 시점을 관리합니다.

명령줄 실행 기록은 작업 위치의 `.workroom-data`에 남습니다. 오류가 발생하면 기존 대화와 기록부터 확인해 중복 생성을 피합니다. 제품 서비스에 자료가 전달될 수 있으므로 개인정보·비밀키·비공개 연구자료는 넣지 마세요. 실행 기록과 계정 설정은 배포하지 마세요.
