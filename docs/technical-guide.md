# Setup and verification · 설치 및 확인

[English](../README.md) · [한국어](../README.ko.md) · [Examples · 예시](examples.md)

## Choose one path · 실행 방식 선택

**Codex app.** The [skill folder](../project-workrooms/codex/.agents/skills/project-workrooms/) contains only the instructions. The app supplies the chat tools. Installing the skill doesn't grant permissions or register a CLI server. Check for chat creation, reading, waiting and messaging in your environment. If unavailable, stop and report the missing capability.

**Codex 앱.** 설치 도구는 지정한 스킬 폴더만 복사합니다. 앱에서 대화방을 만들고 답변을 읽고 후속 지시를 보낼 수 있어야 합니다. 기능이 보이지 않으면 앱의 권한과 지원 여부를 확인하세요. 설치만으로 권한이 생기지는 않습니다.

**Command line.** Keep each product's hidden configuration and scripts together. Use Git, Python 3.9+ available as `python3` and the signed-in CLI for your product. Review project permissions before trusting a folder.

**명령줄.** Git, `python3`로 실행되는 Python 3.9 이상, 로그인한 제품별 CLI가 필요합니다. 숨김 설정과 스크립트를 함께 유지하고 폴더를 신뢰하기 전에 실행 내용을 확인합니다.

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

The client launches a local MCP process over standard input and output. Its `workrooms/run_current` tool uses the same product's CLI. This setup needs no hosted MCP server. Model requests can still use the product's online service and incur charges.

제품이 로컬 MCP 프로세스를 실행하고 표준 입출력으로 통신합니다. 별도 서버를 호스팅할 필요는 없습니다. 모델 요청은 제품의 온라인 서비스를 이용하며 요금이 발생할 수 있습니다.

## Interpret the checks · 점검 결과 읽기

- Three `OK` lines confirm the skill name, launch command and local tool listing. The check makes no model call and creates no chats. A missing `run_current` in the app can still indicate a project trust, approval or discovery issue.
- 세 줄이 모두 `OK`이면 스킬 이름과 실행 명령을 확인하고 로컬 도구 목록을 읽은 것입니다. 제품에서 실제로 도구가 보이는지는 별도로 확인합니다. Codex CLI에서는 제품 폴더에서 `codex mcp get workrooms`를 실행합니다.
- For a live test, check that each workroom has a distinct chat ID, open each original answer, then request a change in just one room. Verify its ID stays the same and other answers remain unchanged. Check exported files separately.
- 실제 시험에서는 방마다 대화 번호가 다른지, 원래 답변을 열 수 있는지 확인합니다. 한 방에만 후속 요청을 보내 같은 방에서 이어지는지 확인하고 통합 파일의 갱신 여부도 따로 확인합니다.

## Troubleshooting and updates · 문제 해결과 업데이트

If the skill is missing, restart Codex or point to [the instructions](../project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md). If the CLI tool is missing, check the product folder, executable, supported model and approvals. Inspect existing chats and local records before trying again to avoid duplicate work.

스킬이 보이지 않으면 Codex를 다시 시작하거나 지침 파일을 지정합니다. CLI 도구가 없으면 현재 폴더, 실행 파일, 모델 지원 여부와 권한을 확인합니다. 실패 후에는 기존 대화와 기록을 먼저 확인해 중복 실행을 피합니다.

For a Git checkout, review `git status --short` before `git pull --ff-only`. A separate installer copy won't update with the clone. Keep local `.workroom-data/` logs and credentials private.

복제본을 갱신하기 전 `git status --short`로 변경 사항을 확인하고 `git pull --ff-only`를 실행합니다. 별도로 설치한 스킬 사본은 함께 갱신되지 않습니다. 실행 기록과 인증 정보는 공유하지 마세요.

## Workload and concurrency · 작업량과 동시 실행 수

The app follows skill instructions. The CLI runner separately enforces a batch size per request. Its default is the smaller of four and the detected CPU count (one if unknown). Set `WORKROOMS_MAX_WORKERS` to a positive integer in the environment of the MCP process to override it. For example, `2` runs five independent tasks in groups of 2, 2 and 1. Later stages wait for earlier results.

앱은 스킬 지침에 따라 작업을 나눕니다. CLI 실행기는 요청별로 동시에 처리할 작업 수를 제한합니다. 기본값은 CPU 수와 4 중 작은 값이며 CPU 수를 모르면 1입니다. MCP 프로세스 환경의 `WORKROOMS_MAX_WORKERS`에 양의 정수를 설정할 수 있습니다. 2로 설정하면 다섯 작업을 2개, 2개, 1개로 나눕니다. 앞 단계가 끝난 뒤 후속 작업을 시작합니다.

The CLI runs a finite plan. A failed or uncertain batch stops new batches. A budget mismatch permits one correction. Three consecutive identical prose replies in a room (ignoring whitespace) stop further planned turns. Review the last observed reply and pending tasks before resuming. This check does not detect all semantic repetition.

CLI는 미리 정한 작업만 수행합니다. 실패하거나 응답이 불확실하면 남은 묶음을 시작하지 않습니다. 예산 계산이 틀리면 한 번만 재검산합니다. 같은 방에서 공백 차이를 제외한 동일한 일반 답변이 세 번 이어지면 남은 작업을 중단합니다. 표현이 다른 반복은 따로 검토하세요.

CLI limits still apply to request text (12,000 characters), serialized plans (48,000 characters), timeouts and host quotas. A repeated request with the same origin, text and plan returns its saved report. New CLI requests do not automatically resume previous sessions. Approval for extra work is a coordinator instruction, not a billing control.

CLI에는 요청문 12,000자, 직렬화한 실행 계획 48,000자, 시간 제한과 제품별 사용 한도가 적용됩니다. 같은 전략실에서 같은 요청과 계획을 반복하면 저장된 보고서를 반환합니다. 별도 CLI 요청에서는 이전 방을 자동으로 이어 쓰지 않습니다. 작업 확대 전 승인 절차는 전략실 지침이며 결제 차단 기능은 없습니다.

Run the offline regression tests for all three packages from the clone root. 세 제품의 모의 시험은 저장소 최상위에서 실행합니다.

```sh
python3 -B tests/test_scaling.py
```
