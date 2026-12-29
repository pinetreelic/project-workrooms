# CLI 설정과 검증 · CLI setup and checks

[한국어](../README.ko.md) · [English](../README.md) · [활용 예시 · Examples](examples.md)

Codex 앱은 [스킬 지침](../project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md)과 앱의 대화방 생성·조회·후속 지시 기능을 사용합니다. 이 기능을 쓸 수 있으면 아래 CLI와 MCP 설정은 필요 없습니다.

The Codex app can use the skill with its built-in chat tools. Skip CLI and MCP setup if the app can create, read and message chats.

## 1. 준비 · Setup

Git, Python 3.9+ (`python3`), 로그인한 제품별 CLI가 필요합니다. 숨김 설정과 스크립트는 같은 프로젝트 폴더에 둡니다.

Use Git, Python 3.9+ (`python3`) and a signed-in CLI. Keep each product’s hidden configuration and scripts together.

```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms
python3 check_clone.py
```

복제한 폴더에서 제품별 명령을 실행합니다. Run the commands for your product from the clone root.

| Product | Folder | Start | Skill | Local configuration |
| --- | --- | --- | --- | --- |
| Codex CLI | `cd project-workrooms/codex` | `codex` | `$project-workrooms` | [config.toml](../project-workrooms/codex/.codex/config.toml) |
| Antigravity CLI | `cd project-workrooms/antigravity` | `agy` | `/project-workrooms` | [mcp_config.json](../project-workrooms/antigravity/.agents/mcp_config.json) |
| Claude Code (experimental) | `cd project-workrooms/claude-code` | `claude` | `/project-workrooms` | [.mcp.json](../project-workrooms/claude-code/.mcp.json) |

## 2. 점검 · Checks

| 확인할 항목 · Check | 확인 방법 · Expected result |
| --- | --- |
| 복제본 · Clone | `check_clone.py`의 `OK` 세 줄은 스킬 이름, 실행 명령, 로컬 도구 목록을 확인한 결과입니다. 모델 호출은 없습니다. / Three `OK` lines verify skill names, launch commands and local tool listings without model calls. |
| Codex CLI | 제품 폴더에서 `codex mcp get workrooms`로 서버 등록을 확인합니다. / Run `codex mcp get workrooms` in the Codex folder to check server registration. |
| 실제 실행 · Live run | 두 방의 ID가 서로 다르고, 한 방에만 후속 지시를 보내면 그 ID에만 답변이 추가됩니다. / Open two chats with distinct IDs. A follow-up to one should add a reply only there. |
| 모의 시험 · Offline tests | 저장소 최상위에서 `python3 -B tests/test_scaling.py`로 세 제품을 점검합니다. / Run `python3 -B tests/test_scaling.py` at the repository root to test all three packages. |

## 3. 실행 범위 · Runtime

로컬 MCP 도구 `workrooms/run_current`는 해당 제품의 CLI를 호출합니다. 계획·진행 상태·답변은 작업 폴더의 `.workroom-data/`에 저장됩니다. 모델 호출은 제품 사용량에 포함됩니다.

The local MCP tool `workrooms/run_current` calls the product’s CLI and saves plans, progress and replies in `.workroom-data/` under the working directory. Model calls count toward product usage.

- **동시 실행** — MCP 환경 변수 `WORKROOMS_MAX_WORKERS`에 양의 정수를 지정합니다. 기본값은 CPU 수와 4 중 작은 값이며 CPU 수를 모르면 1입니다. 앞 단계가 끝나면 후속 작업을 시작합니다.
- **입력 한도** — 요청문 12,000자, 직렬화한 작업 계획 48,000자입니다. 제품별 시간·사용량 제한도 적용됩니다. 승인 절차는 요금을 차단하지 않습니다.
- **중단 조건** — 실패하거나 응답이 불확실하면 다음 묶음을 시작하지 않습니다. 예산 계산 불일치는 한 번 재검산합니다. 같은 방에서 공백을 제외한 답변이 세 번 연속 같으면 남은 작업을 멈춥니다. 의미가 같아도 문구가 다르면 감지하지 않습니다.

- **Concurrency** — Set `WORKROOMS_MAX_WORKERS` to a positive integer in the MCP process environment. The default is the smaller of four and the CPU count, or one if unknown. Follow-ups wait for the preceding stage.
- **Limits** — Request text allows 12,000 characters and the serialized task plan allows 48,000. Host timeouts and quotas apply. Approval prompts do not cap spending.
- **Stops** — A failed or uncertain batch stops later batches. A budget mismatch allows one correction. Three consecutive identical text replies in one room halt pending work. Comparison ignores whitespace but does not detect paraphrases.

## 4. 문제 해결과 업데이트 · Troubleshooting and updates

- Codex 스킬이 보이지 않으면 앱을 재시작하거나 지침 파일을 지정합니다. CLI 도구가 없으면 제품 폴더, 실행 파일, 모델 지원 여부와 권한을 확인합니다.
- 재시도 전 기존 대화와 기록을 확인합니다. 같은 전략실에서 동일한 요청문과 계획을 보내면 저장된 보고서를 반환합니다. 별도 CLI 요청은 이전 방을 자동으로 이어 쓰지 않습니다.
- 복제본은 `git status --short`로 변경 사항을 확인한 뒤 `git pull --ff-only`로 갱신합니다. 설치 도구로 따로 받은 사본은 그대로 남습니다.

- If the skill is missing, restart Codex or reference the skill file. For a missing CLI tool, check the product folder, executable, model support and permissions.
- Check chat history and logs before retrying. The same strategy room, request text and plan return the saved report. Separate CLI requests do not automatically resume earlier chats.
- Run `git status --short` before `git pull --ff-only`. Updating the clone leaves separately installed copies unchanged.
