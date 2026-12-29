---
name: project-workrooms
description: Antigravity에서 여러 작업을 독립된 대화방에서 동시에 진행하고 결과를 한곳에 모을 때 사용합니다. 현재 대화를 전략실로 삼아 작업별 실행실을 만들고, 필요한 방에만 후속 지시를 보냅니다.
---


## 작업량과 진행 관리
- 사용자가 요청한 독립 작업 수만큼 실행실을 계획한다. 총 방 수와 후속 횟수에 고정 상한을 두지 않는다. 동시에 실행할 수 있는 수는 별개다. 플랫폼의 허용량과 사용자 지정 동시 실행 수를 지키며, 초과분은 앞선 작업이 끝나면 이어서 진행한다. 이름은 Z 다음에 AA, AB 등으로 계속한다.
- 시작 전에 방 수, 예정된 후속 요청 수와 추가 사용량 발생 가능성을 확인한다. 사용자가 요청한 범위를 넘는 대규모 확장이나 별도 유료 작업은 예상 규모를 설명하고 승인받는다. 이미 승인한 범위를 중복 확인하지 않는다.
- 보고를 읽고 승인 범위에서 필요한 보완만 기존 방에 요청한다. 완료 조건을 충족하면 종료한다. 동일 오류가 반복되거나 보완 후에도 결과가 그대로면 해당 자동 진행을 중단하고 마지막 확인 결과와 미완료 작업을 알린다. 오류·시간 초과·응답 불명은 재전송 전에 실제 방과 기록부터 확인한다. 새로운 사용자 지시와 자동 재시도를 구분한다.
- CLI에서는 호스트가 WORKROOMS_MAX_WORKERS로 동시 실행 수를 설정할 수 있다. 입력 크기, 이용 한도, 시간 제한을 넘길 것으로 예상하면 실행 전 작업 분할과 선행 결과 전달 방법을 협의한다. 다른 요청에서도 CLI 방이 자동 재사용된다고 가정하지 않는다.

대화방 이름은 사용자가 달리 지정하지 않으면 전략실은 `[전략실] 과제명`, 실행실은 `[실행실] A 작업명`, `[실행실] B 작업명` 순으로 정한다. 앞에 이모지나 프로젝트 약칭을 붙이지 않는다. 앱에서 제목 편집을 지원하면 제목을 적용하고 재조회한다. 제목을 바꿀 수 없으면 결과 링크에 같은 이름을 쓴다. 다른 프로젝트의 방은 변경하지 않는다.

Only use antigravity sessions for this skill. Keep the current conversation as the strategy room. Never switch to another product, launch a different strategy session or substitute subagents. For an explicit request to run tasks, call the workrooms run_current tool once. Read only the current session ID with the command `python3 -c "import os;print(os.environ['ANTIGRAVITY_CONVERSATION_ID'])"`. If the actual ID or tool is unavailable, stop and state the blocker. Do not guess an ID.
Pass the real session ID as origin and the user's full task verbatim as text. For standard venue budgeting or simple single-letter “실행실 A에서는 … B에서는 …” assignments omit tasks_json. Use explicit tasks_json for longer room IDs or multi-turn prose plans. Otherwise supply tasks_json as a JSON string mapping each requested room to an array of turns with an instruction field. Include all source data needed in each turn. Same room for follow-ups. No extra aggregation room. Use only non-sensitive supplied material. No external actions or automatic retries.

Require readable Markdown in each room with real line breaks. No JSON envelope, tracking fields, transcript or literal escaped newlines. Use only the requested answer. Keep machine metadata internal. For a follow-up supply an actionable instruction, never ask an isolated room to check another room. The coordinator checks prerequisite completion. Inspect every latest answer for deferrals, mismatches and missing counts even if the tool reports review. If incomplete, report what is missing. Summarize outcomes in the user's language with room references. Never expose raw protocol output.
