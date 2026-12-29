# Project Workrooms

English · [한국어](README.ko.md) · [Examples](docs/examples.md) · [Technical guide](docs/technical-guide.md)

**Manage parallel AI tasks from one chat, with a separate conversation for each task.**

Software projects, research and writing often involve several tasks at once. When everything shares one thread, it becomes hard to tell which decision belongs to which task or what still needs attention.

Subagents can also work in parallel. For people who prefer working in familiar chat windows, separate conversations make it easy to inspect the original instructions, review the work and pick up one task later.

Project Workrooms turns a new or existing chat into a **strategy room** and opens a dedicated **workroom** for each task. The primary environment is the OpenAI Codex app.

## 1. What you can do

- Assign independent tasks in one request and run them in parallel.
- Review progress and results in the strategy room. Open the linked chats for details.
- Revise just one task or use its results to inform another.
- Let the strategy room review replies and request corrections within the agreed scope.

## 2. How it works

```text
Strategy room · project goals and progress
├── Workroom A · research
├── Workroom B · requirements
└── Workroom C · review criteria
```

The strategy room tracks each conversation ID and its replies. Each workroom maintains its own context. When one task depends on another, the strategy room reads the earlier result and passes on the relevant information.

You can also open a workroom and give instructions directly. If you do, ask the strategy room to check that conversation again before relying on its summary.

## 3. Installation

**Skill installer.** Paste this into Codex. Review the source before approving installation.

```text
$skill-installer Install the skill from https://github.com/pinetreelic/project-workrooms/tree/main/project-workrooms/codex/.agents/skills/project-workrooms
```

In a new or existing chat, select `$project-workrooms` and describe the tasks. If the skill doesn't appear, restart Codex. The app needs permission to create, read and message other chats. The installer copies the skill instructions only. The app's built-in chat tools can handle this workflow without a separate MCP server.

**Using Git.** To point Codex directly to the skill file, clone the repository and open the resulting product folder in Codex.

```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms/project-workrooms/codex
```

Select the skill or explicitly reference [SKILL.md](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md) in your request. We tested the full workflow by referencing the file directly. We verified the installer separately.

## 4. Using the skill

Describe the project and the work you want to split up. For example, you could start planning an app with this prompt.

```text
$project-workrooms
I'm planning a personal calendar app. Use this chat as the strategy room
and run these tasks in parallel in separate workrooms.

A. Compare competing services.
B. Define core features and user scenarios.
C. Design the screens and user experience.
D. Review the technology stack and system architecture.
```

After reviewing the results, you can connect two tasks with a single follow-up.

> Ask C to review the screen designs against the features B identified.

The strategy room passes B’s findings to the existing C chat. You can open C to inspect the revisions or read the summary in the strategy room.

## 5. Where to use it

| Project | Tasks to split across rooms |
| --- | --- |
| Software | Requirements, navigation, API review, test planning |
| Product planning | Market research, feature comparisons, pricing |
| Research | Literature review, study design, analysis plans, paper structure |
| Writing | Source notes, drafting, fact-checking, editing |
| Proposals | Requirements, strategy, costs, submission checklist |
| Education | Curriculum, lesson materials, exercises |
| Marketing | Audiences, content planning, ad copy, analytics |

## 6. Supported environments and limits

| Environment | What we checked |
| --- | --- |
| Codex app on macOS | Separate chats, parallel work, result collection and follow-ups in existing chats |
| Antigravity CLI | Separate sessions and result collection with the local tool enabled |
| Claude Code | Simulated workflow only |
| Windows and Antigravity desktop | No end-to-end test |

You can choose how many rooms to create and how many tasks to run at once. Actual concurrency depends on the platform and available resources. Each product coordinates its own sessions.

More sessions can increase model usage and costs. Use non-sensitive material. After a follow-up, check whether exported files also reflect the changes.

## 7. Technical resources

[Examples](docs/examples.md) · [CLI setup and checks](docs/technical-guide.md) · [Codex](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md) · [Antigravity](project-workrooms/antigravity/.agents/skills/project-workrooms/SKILL.md) · [Claude Code](project-workrooms/claude-code/.claude/skills/project-workrooms/SKILL.md)
