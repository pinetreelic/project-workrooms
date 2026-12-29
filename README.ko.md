# Project Workrooms

[English](README.md) · 한국어 · [활용 예시](docs/examples.md) · [기술 안내](docs/technical-guide.md)

**여러 작업을 각자의 채팅방에서 동시에 진행하고, 결과는 한곳에서 확인하세요.**

발표 원고를 찾으려고 예상 문답과 출장 경비가 섞인 대화를 한참 위로 올려 본 적이 있나요? Project Workrooms는 지금 쓰는 채팅방을 **전략실**로 삼고, 작업마다 독립된 **실행실**을 만듭니다. 전략실에서 전체 결과를 받거나, 원하는 실행실만 열어 이전 지시와 답변을 확인할 수 있습니다.

## 실제로 어떻게 쓰나요?

손목 진동으로 방향을 알려 주는 가상의 밴드 QuietWay를 주제로 학회 발표를 준비했습니다. 아래는 맥의 Codex 앱에서 사용한 요청입니다.

```text
$project-workrooms

전략실을 만들고, 손목 진동으로 방향을 안내하는 (가상의) 웨어러블 밴드 QuietWay의 학술대회 발표를 준비해 줘.

다음 작업을 각각의 실행실에서 동시에 진행해 줘.

- A. 영어 발표 슬라이드 원고 6장
- B. 5분 분량의 영어 발표 대본
- C. 영어 예상 문답 4개
- D. 해외 학술대회 3박 4일 참가 일정 및 예상 경비 산출
```

| 한 번에 입력한 지시 | 전략실 한 곳과 실행실 네 곳 |
| --- | --- |
| ![QuietWay 발표 준비를 요청한 실제 대화](docs/images/quietway-request.png) | ![Codex 사이드바에 생성된 전략실과 실행실 A부터 D까지](docs/images/quietway-rooms.png) |

**결과를 모아 달라고 따로 요청하지 않아도 전략실에서 네 작업의 결과를 확인할 수 있었습니다.** 가상 제품인데 D의 일정에 ‘연구 성과 발표’라고 적힌 부분도 전략실이 발견했습니다. 전략실은 D에 ‘설계와 검증 계획 발표’로 고치도록 요청했습니다. 이번에 확인한 사례이며, 중요한 사실과 수치는 직접 검토해 주세요.

![슬라이드 6장, 대본 581단어, 문답 4쌍, 예상 경비 125만 4천 원을 취합한 화면](docs/images/quietway-summary.png)

### 예상 문답만 더 필요하다면

전략실에 한 문장만 더 입력했습니다.

> C에서 예상 문답을 2개 더 만들어 줘.

![전략실에서 C에만 문답 추가를 요청한 화면](docs/images/quietway-follow.png)

기존 C 실행실에 진동 시점과 음성 안내에 관한 문답 두 쌍이 추가됐습니다. 이때 A·B·D의 답변은 그대로였습니다. 새 문답은 대화에서 확인했고, 처음 만든 통합 파일에는 기존 네 쌍이 남아 있습니다.

![같은 C 실행실의 문답이 4쌍에서 6쌍으로 늘어난 결과](docs/images/quietway-done.png)

## Codex 앱에서 시작하기

### 스킬 설치하기
Codex 대화창에 다음 요청을 붙여 넣습니다. 설치를 승인하기 전에 출처와 내용을 확인하세요.

```text
$skill-installer 다음 경로의 스킬을 설치해 줘.
https://github.com/pinetreelic/project-workrooms/tree/main/project-workrooms/codex/.agents/skills/project-workrooms
```

새 대화나 기존 대화에서 `$project-workrooms`를 선택하고 작업을 요청합니다. 목록에 보이지 않으면 Codex를 다시 시작하세요. 설치되는 것은 스킬 지침입니다. 앱에서 대화방 생성·조회·후속 지시 기능을 사용할 수 있으면 별도 MCP 서버 없이 진행할 수 있습니다.

### 실증 때처럼 지침 파일 직접 지정하기
터미널에서 아래 명령을 실행하고 마지막에 이동한 폴더를 Codex 프로젝트로 엽니다.

```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms/project-workrooms/codex
```

스킬을 선택하거나 [SKILL.md](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md)를 직접 지정해 요청합니다. 위 실증에서는 파일을 직접 지정했습니다. 설치 도구만 사용한 환경에서 전체 과정을 다시 시험하지는 않았습니다.

## 서브에이전트와 무엇이 다른가요?

서브에이전트도 여러 일을 동시에 처리할 수 있습니다. 작업마다 익숙한 채팅방을 열어 기록을 살펴보고 며칠 뒤에도 특정 작업을 이어 가고 싶을 때 이 스킬이 유용합니다. 짧은 질문 하나라면 기존 대화에서 바로 처리하는 편이 간단합니다.

## 어디까지 확인했나요?

| 환경 | 확인한 범위 |
| --- | --- |
| macOS Codex 앱 | 실행실 네 곳의 병렬 작업, 결과 취합, 기존 C 실행실에 후속 지시 |
| Antigravity CLI | 이전 6박 7일 사례에서 로컬 도구를 허용한 뒤 결과 취합까지 확인. 고정 표시와 순서는 다를 수 있음 |
| Claude Code | 모의 시험만 진행. 실계정 동작 미확인 |
| Windows 및 Antigravity 데스크톱 앱 | 전체 실행 과정 미검증 |

민감한 자료는 입력하지 마세요. 각 제품은 해당 제품 안에서만 대화를 운영합니다. 요청 한 번에 실행실 최대 네 곳, 후속 지시를 포함해 실행실 작업 여덟 회까지 지원합니다.

[연구·개발·문서 작성 예시](docs/examples.md) · [명령줄 설정과 문제 해결](docs/technical-guide.md)
