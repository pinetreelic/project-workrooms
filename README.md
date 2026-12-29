# Project Workrooms

English · [한국어](README.ko.md) · [Examples](docs/examples.md) · [Technical guide](docs/technical-guide.md)

Project Workrooms is a Codex skill that coordinates parallel tasks from one chat, the **strategy room**. Each task gets its own **workroom** with a separate conversation history.

In a long coding or writing project, it’s easy to lose track of which instructions led to which decisions. Subagents can also split up the work. Separate chats give you a familiar way to review those decisions and pick up one task where you left off.

## 1. How it works

```text
Strategy room · personal calendar app
├── Workroom A · competing services
├── Workroom B · features and user scenarios
├── Workroom C · screen design and user experience
└── Workroom D · technology stack and architecture
```

The strategy room starts independent tasks in parallel, tracks each chat ID and collects the replies. If it spots an error or omission, it can ask the relevant workroom for a correction.

Open a workroom link to review the conversation or give instructions directly. If you make a change there, ask the strategy room to read that chat again before summarizing the results.

## 2. Installation

### Install from a Codex chat

```text
$skill-installer Install the skill from https://github.com/pinetreelic/project-workrooms/tree/main/project-workrooms/codex/.agents/skills/project-workrooms
```

Select `$project-workrooms` in a new or existing chat. If it doesn’t appear, restart Codex.

The installer copies the skill instructions only. If your Codex app can create, read and message chats, no additional setup is needed.

**Try it** with the request below. Look for two distinct chat links and both replies in the original chat.

```text
$project-workrooms
Plan a calendar app. Have room A suggest core features and room B outline the home screen in parallel.
```

<details>
<summary>Clone with Git</summary>


```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms/project-workrooms/codex
```

Open `workrooms/project-workrooms/codex` in Codex and reference [SKILL.md](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md) in your request.

</details>

## 3. Using the skill

Give the project goal and the assignments in one message.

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

The strategy room passes B’s findings to the existing C chat and collects the revisions.

## 4. Where to use it

| Project | Tasks to split across rooms |
| --- | --- |
| Software | Requirements, navigation, API review, test planning |
| Product planning | Market research, feature comparisons, pricing |
| Research | Literature review, study design, analysis plans, paper structure |
| Writing | Source notes, drafting, fact-checking, editing |
| Proposals | Requirements, strategy, timeline, submission checklist |
| Education | Curriculum, lesson materials, exercises |
| Marketing | Audiences, content planning, ad copy, analytics |

## 5. Supported environments and limits

| Environment | What we checked |
| --- | --- |
| Codex app on macOS | After installation, a new chat ran A and B in parallel, collected both replies automatically and sent a follow-up only to the original B. |
| Antigravity CLI | Separate sessions and result collection with the local tool enabled |
| Claude Code | Simulated workflow only |
| Windows and Antigravity desktop | No end-to-end test |

The test used no project files or additional MCP setup. The account’s existing chat management rules automatically pinned the new chats.

You can ask for four workrooms and have them run two at a time. The strategy room and its workrooms all run within the same product.

## 6. Technical resources

[Examples](docs/examples.md) · [CLI setup and checks](docs/technical-guide.md) · [Codex](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md) · [Antigravity](project-workrooms/antigravity/.agents/skills/project-workrooms/SKILL.md) · [Claude Code](project-workrooms/claude-code/.claude/skills/project-workrooms/SKILL.md)

[Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
