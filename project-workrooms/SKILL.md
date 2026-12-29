---
name: project-workrooms
description: 여러 작업을 독립된 대화방에서 동시에 진행하고 결과를 한곳에 모을 때 사용합니다. 현재 대화를 전략실로 삼아 작업별 실행실을 만들고, 필요한 방에만 후속 지시를 보냅니다.
---

# Project Workrooms

이 파일은 기존 경로를 위한 안내입니다. 이 파일이 있는 폴더를 기준으로 현재 제품에 해당하는 아래 지침 하나만 읽고 따릅니다. 제품별 폴더에 포함된 프로젝트 설정과 scripts를 유지합니다.

- Codex 앱 또는 CLI — [실행 지침](codex/.agents/skills/project-workrooms/SKILL.md)
- Antigravity — [실행 지침](antigravity/.agents/skills/project-workrooms/SKILL.md)
- Claude Code 시험용 — [실행 지침](claude-code/.claude/skills/project-workrooms/SKILL.md)

현재 대화를 전략실로 유지합니다. 계획만 요청했다면 방을 만들지 않습니다. 다른 제품에 작업을 보내지 않습니다. 지침 파일이나 대화 관리 권한이 없으면 어디까지 진행했는지와 필요한 기능을 알립니다. 하위 도구가 필요한 경우 해당 제품의 폴더 자체를 작업공간으로 사용합니다.
