# Setup and verification · 설치 및 확인

[English](../README.md) · [한국어](../README.ko.md) · [Examples · 예시](examples.md)

## Choose one path · 실행 방식 선택

**Codex app** — The installer copies [SKILL.md](../project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md). The app provides the tools to create chats, read replies and send follow-ups. With those tools available, the skill needs no separate MCP server.

**Codex 앱** — 설치 도구는 [SKILL.md](../project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md)를 복사합니다. 앱에서 대화방 생성, 답변 조회, 후속 지시 기능을 사용할 수 있으면 별도 MCP 서버가 필요 없습니다.

**CLI** — Use Git, Python 3.9+ available as `python3` and the signed-in CLI for your product. Keep the hidden configuration and scripts together in the product folder.

**명령줄** — Git, `python3`로 실행되는 Python 3.9 이상, 로그인한 제품별 CLI가 필요합니다. 제품 폴더 안의 숨김 설정과 스크립트는 함께 사용합니다.

```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms
python3 check_clone.py
```

Run one row from the clone root. 각 행은 복제한 폴더의 최상위에서 시작합니다.

| Product | Folder | Start | Skill | Local configuration |
| --- | --- | --- | --- | --- |
| Codex CLI | `cd project-workrooms/codex` | `codex` | `$project-workrooms` | [config.toml](../project-workrooms/codex/.codex/config.toml) |
| Antigravity CLI | `cd project-workrooms/antigravity` | `agy` | `/project-workrooms` | [mcp_config.json](../project-workrooms/antigravity/.agents/mcp_config.json) |
| Claude Code (experimental) | `cd project-workrooms/claude-code` | `claude` | `/project-workrooms` | [.mcp.json](../project-workrooms/claude-code/.mcp.json) |

The local MCP process calls the product’s CLI. It stores the plan, progress and replies under `.workroom-data/` in the working directory. Each model call counts toward the product’s usage.

로컬 MCP 프로세스가 해당 제품의 CLI를 호출합니다. 실행 계획과 진행 기록, 답변은 작업 폴더의 `.workroom-data/`에 저장됩니다. 각 모델 호출은 해당 제품의 사용량에 포함됩니다.

## Verification · 실행 확인

Three `OK` lines from `check_clone.py` confirm the skill names, launch commands and local tool listings. This check makes no model calls. In the Codex CLI project folder, `codex mcp get workrooms` shows whether the CLI recognizes the server.

`check_clone.py`에서 `OK`가 세 줄 나오면 세 제품의 스킬 이름, 실행 명령, 로컬 도구 목록을 확인한 것입니다. 모델은 호출하지 않습니다. Codex CLI가 서버를 인식했는지는 제품 폴더에서 `codex mcp get workrooms`로 확인합니다.

For a live test, start two workrooms and send a follow-up to one. The chats should have distinct IDs, and the new reply should appear only in the selected chat under its original ID.

실제 동작은 실행실 두 곳을 만든 뒤 한 곳에만 후속 지시를 보내 확인합니다. 두 방의 대화 번호가 서로 다르고, 지시를 받은 방에만 기존 번호 그대로 새 답변이 추가되면 정상입니다.

## Troubleshooting and updates · 문제 해결과 업데이트

If the skill is missing, restart Codex or point to [the instructions](../project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md). If the CLI tool is missing, check the product folder, executable, supported model and approvals. Inspect existing chats and local records before trying again to avoid duplicate work.

스킬이 보이지 않으면 Codex를 다시 시작하거나 지침 파일을 지정합니다. CLI 도구가 없으면 현재 폴더, 실행 파일, 모델 지원 여부와 권한을 확인합니다. 실패 후에는 기존 대화와 기록을 먼저 확인해 중복 실행을 피합니다.

For a Git checkout, review `git status --short` before `git pull --ff-only`. A separate installer copy won't update with the clone.

복제본을 갱신하기 전 `git status --short`로 변경 사항을 확인하고 `git pull --ff-only`를 실행합니다. 별도로 설치한 스킬 사본은 함께 갱신되지 않습니다.

## Workload and concurrency · 작업량과 동시 실행 수

The app follows skill instructions. The CLI runner separately enforces a batch size per request. Its default is the smaller of four and the detected CPU count (one if unknown). Set `WORKROOMS_MAX_WORKERS` to a positive integer in the environment of the MCP process to override it. For example, `2` runs five independent tasks in groups of 2, 2 and 1. Later stages wait for earlier results.

앱은 스킬 지침에 따라 작업을 나눕니다. CLI 실행기는 요청별로 동시에 처리할 작업 수를 제한합니다. 기본값은 CPU 수와 4 중 작은 값이며 CPU 수를 모르면 1입니다. MCP 프로세스 환경의 `WORKROOMS_MAX_WORKERS`에 양의 정수를 설정할 수 있습니다. 2로 설정하면 다섯 작업을 2개, 2개, 1개로 나눕니다. 앞 단계가 끝난 뒤 후속 작업을 시작합니다.

The CLI runs a finite plan. A failed or uncertain batch stops new batches. A budget mismatch permits one correction. Three consecutive identical prose replies in a room (ignoring whitespace) stop further planned turns.This check compares text, so paraphrases can pass.

CLI는 미리 정한 작업만 수행합니다. 실패하거나 응답이 불확실하면 남은 묶음을 시작하지 않습니다. 예산 계산이 틀리면 한 번만 재검산합니다. 같은 방에서 공백 차이를 제외한 동일한 일반 답변이 세 번 이어지면 남은 작업을 중단합니다. 같은 뜻이라도 표현이 다르면 반복으로 감지하지 않습니다.

CLI limits still apply to request text (12,000 characters), serialized plans (48,000 characters), timeouts and host quotas. A repeated request with the same origin, text and plan returns its saved report. New CLI requests do not automatically resume previous sessions. Approval for extra work is a coordinator instruction, not a billing control.

CLI에는 요청문 12,000자, 직렬화한 실행 계획 48,000자, 시간 제한과 제품별 사용 한도가 적용됩니다. 같은 전략실에서 같은 요청과 계획을 반복하면 저장된 보고서를 반환합니다. 별도 CLI 요청에서는 이전 방을 자동으로 이어 쓰지 않습니다. 작업 확대 전 승인 절차는 전략실 지침이며 결제 차단 기능은 없습니다.

Run the offline regression tests for all three packages from the clone root. 세 제품의 모의 시험은 저장소 최상위에서 실행합니다.

```sh
python3 -B tests/test_scaling.py
```
