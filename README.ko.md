# Project Workrooms

[English](README.md) · 한국어 · [활용 예시](docs/examples.md) · [기술 안내](docs/technical-guide.md)

Project Workrooms는 한 채팅방을 **전략실**로 삼아 여러 작업을 나누고, 작업별 **실행실**에서 나온 결과를 한곳에 모으는 Codex 스킬입니다.

코딩이나 문서 작업을 한 채팅방에서 진행하면 여러 작업의 지시와 답변이 뒤섞이기 쉽습니다. 서브에이전트로도 일을 나눌 수 있지만, 사람에게는 여전히 채팅방이 익숙합니다. 작업마다 채팅방을 두면 이전 지시와 답변을 찾아보고 필요한 작업만 이어 가기 편리합니다.

## 1. 작동 원리

```text
[전략실] 일정 관리 앱 기획
├── [실행실] A 경쟁 서비스 분석
├── [실행실] B 주요 기능과 사용자 시나리오 설계
├── [실행실] C 화면 구성과 사용자 경험 설계
└── [실행실] D 기술 스택과 시스템 구조 검토
```

전략실은 서로 독립적인 작업을 동시에 시작하고, 각 실행실의 대화방 번호와 답변을 기록합니다. 결과를 검토하다 누락이나 오류를 발견하면 해당 실행실에 보완을 요청할 수 있습니다.

각 실행실의 링크를 열면 작업 과정과 원래 답변을 볼 수 있습니다. 실행실에서 직접 추가 지시를 했다면 전략실에 그 방의 최신 답변을 다시 읽어 달라고 요청하면 됩니다.

## 2. 설치 방법

### Codex 대화창에서 설치하기

```text
$skill-installer 다음 경로의 스킬을 설치해 줘.
https://github.com/pinetreelic/project-workrooms/tree/main/project-workrooms/codex/.agents/skills/project-workrooms
```

설치 후 새 대화나 기존 대화에서 `$project-workrooms`를 선택합니다. 목록에 보이지 않으면 Codex를 다시 시작합니다.

설치 도구는 스킬 지침만 복사합니다. Codex 앱에서 대화방을 만들고 읽고 메시지를 보낼 수 있으면 별도 설정 없이 시작할 수 있습니다.

**첫 실행**에서 아래 요청을 보내세요. 서로 다른 실행실 두 곳의 링크와 답변이 이 대화에 모이는지 확인합니다.

```text
$project-workrooms
일정 관리 앱의 핵심 기능은 실행실 A에서, 첫 화면 구성은 실행실 B에서 동시에 제안해 줘.
```

<details>
<summary>Git으로 복제해 사용하기</summary>


```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms/project-workrooms/codex
```

Codex에서 `workrooms/project-workrooms/codex` 폴더를 열고 [SKILL.md](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md)를 지정합니다.

</details>

## 3. 사용 방법

프로젝트 목표와 실행실별 작업을 한 번에 입력합니다.

```text
$project-workrooms
개인 일정 관리 앱을 개발하려고 해. 이 대화를 전략실로 삼고
다음 작업을 각각의 실행실에서 동시에 진행해 줘.

A. 경쟁 서비스 분석
B. 주요 기능과 사용자 시나리오 설계
C. 화면 구성과 사용자 경험 설계
D. 기술 스택과 시스템 구조 검토
```

B의 결과를 C에 반영하려면 전략실에서 이렇게 요청합니다.

> B에서 정리한 주요 기능을 바탕으로 C에서 화면 구성을 다시 검토해 줘.

전략실은 B의 답변을 기존 C 실행실에 전달하고, C가 수정한 내용을 다시 모읍니다.

## 4. 활용 분야

| 프로젝트 | 나누어 맡길 수 있는 일 |
| --- | --- |
| 소프트웨어 개발 | 요구사항 분석, 화면 흐름 설계, API 검토, 테스트 계획 |
| 제품 기획 | 시장 조사, 경쟁 제품 비교, 가격 정책 검토 |
| 학술 연구 | 선행연구 검토, 연구 설계, 분석 계획, 논문 구성 |
| 문서 작성 | 자료 정리, 집필, 사실 확인, 교정 |
| 사업 제안 | 공고 분석, 제안 전략, 추진 일정, 제출 요건 검토 |
| 교육 | 교육과정 설계, 교재 작성, 실습 설계 |
| 마케팅 | 고객 분석, 콘텐츠 기획, 광고 문구, 성과 분석 |

## 5. 지원 환경과 한계

| 환경 | 확인한 범위 |
| --- | --- |
| macOS Codex 앱 | 설치 도구로 설치한 뒤 새 대화에서 A·B 병렬 실행, 자동 취합, 기존 B에만 후속 지시 확인 |
| Antigravity CLI | 로컬 도구를 허용한 환경에서 독립 세션 생성과 결과 취합 |
| Claude Code | 모의 시험만 진행 |
| Windows 및 Antigravity 데스크톱 앱 | 실제 환경에서 전체 과정 미검증 |

설치 후 시험은 별도 프로젝트와 MCP 설정 없이 진행했습니다. 시험 계정에는 대화방 관리 규칙이 있어 새 방이 자동으로 고정됐습니다.

실행실 수와 동시에 진행할 작업 수는 따로 정할 수 있습니다. 예를 들어 실행실 네 곳에 일을 맡기고 두 곳씩 진행하도록 요청할 수 있습니다. 전략실과 실행실은 같은 제품 안에서만 연결됩니다.

## 6. 기술 문서

[활용 예시](docs/examples.md) · [CLI 설정과 검증](docs/technical-guide.md) · [Codex](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md) · [Antigravity](project-workrooms/antigravity/.agents/skills/project-workrooms/SKILL.md) · [Claude Code](project-workrooms/claude-code/.claude/skills/project-workrooms/SKILL.md)

[기여 방법](CONTRIBUTING.md) · [MIT 라이선스](LICENSE)
