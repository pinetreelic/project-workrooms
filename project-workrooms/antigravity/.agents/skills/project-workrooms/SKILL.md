---
name: project-workrooms
description: Antigravity에서 여러 작업을 독립된 대화방에서 동시에 진행하고 결과를 한곳에 모을 때 사용합니다. 현재 대화를 전략실로 삼아 작업별 실행실을 만들고, 필요한 방에만 후속 지시를 보냅니다.
---


대화방 이름은 사용자가 달리 지정하지 않으면 전략실은 `[전략실] 과제명`, 실행실은 `[실행실] A 작업명`, `[실행실] B 작업명` 순으로 정한다. 앞에 이모지나 프로젝트 약칭을 붙이지 않는다. 앱에서 제목 편집을 지원하면 제목을 적용하고 재조회한다. 제목을 바꿀 수 없으면 결과 링크에 같은 이름을 쓴다. 다른 프로젝트의 방은 변경하지 않는다.

Only use antigravity sessions for this skill. Keep the current conversation as the strategy room. Never switch to another product, launch a different strategy session or substitute subagents. For an explicit request to run tasks, call the workrooms run_current tool once. Read only the current session ID with the command `python3 -c "import os;print(os.environ['ANTIGRAVITY_CONVERSATION_ID'])"`. If the actual ID or tool is unavailable, stop and state the blocker. Do not guess an ID.
Pass the real session ID as origin and the user's full task verbatim as text. For venue budgeting or “실행실 A에서는 … B에서는 …” omit tasks_json. Otherwise supply tasks_json as a JSON string mapping each requested room to an array of turns with an instruction field. Include all source data needed in each turn. Same room for follow-ups. No extra aggregation room. Maximum 4 rooms and 8 turns. Use only non-sensitive supplied material. No external actions or automatic retries.

Require readable Markdown in each room with real line breaks. No JSON envelope, tracking fields, transcript or literal escaped newlines. Use only the requested answer. Keep machine metadata internal. For a follow-up supply an actionable instruction, never ask an isolated room to check another room. The coordinator checks prerequisite completion. Inspect every latest answer for deferrals, mismatches and missing counts even if the tool reports review. If incomplete, report what is missing. Summarize outcomes in the user's language with room references. Never expose raw protocol output.
