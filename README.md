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

**Path used in the demo.** To point Codex directly to the skill file, clone the repository and open the resulting product folder in Codex.

```sh
git clone https://github.com/pinetreelic/project-workrooms.git workrooms
cd workrooms/project-workrooms/codex
```

Select the skill or explicitly reference [SKILL.md](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md) in your request. The demo used an explicit file reference. We haven't repeated the full demo after an installer-only setup.

## 4. Using the skill

In a new or existing chat, select the skill and give it a goal and assignments. Here's a product planning example.

```text
$project-workrooms
Use this chat as the strategy room for a personal calendar app.
Use separate workrooms and run at most two at a time.
A. Compare features in similar products.
B. Design core features and user scenarios.
C. Outline screens and navigation.
D. Evaluate technical options and implementation risks.
```

Four rooms can run in batches of two. Continue in the strategy room as work progresses.

| Goal | Example follow-up |
| --- | --- |
| Check progress | Which tasks are complete and which are still waiting for replies? |
| Revise one task | Add pricing policies to the product comparison. |
| Connect two tasks | Send B’s scenarios to C and check for missing screens. |
| Review results | Read the latest replies and identify conflicting assumptions and open decisions. |

Compare the summary with the original replies. Check exported files separately after a revision.

## 5. A real Codex session

We opened four workrooms to prepare a fictional conference presentation. The strategy room collected replies without a separate request. A follow-up increased the Q&A count in the same C chat from four to six.

<details>
<summary>QuietWay request and screenshots</summary>

We tried this on macOS with QuietWay, a fictional wristband that signals directions through vibration. The screenshots show the actual Korean conversation. Here's the request in English.

```text
$project-workrooms

Set up a strategy room and prepare a conference talk about QuietWay,
a fictional wearable band that uses wrist vibrations to give directions.

Run these tasks simultaneously in separate workrooms.
- A. Draft six slides in English.
- B. Write a five-minute presentation script in English.
- C. Prepare four English Q&A pairs.
- D. Plan a four-day, three-night trip to an overseas conference and estimate costs.
```

| One request | Five separate chats |
| --- | --- |
| ![Original Korean prompt for four parallel tasks](docs/images/quietway-request.png) | ![Strategy room and workrooms A through D in the Codex sidebar](docs/images/quietway-rooms.png) |

**The strategy room collected all four replies without another prompt.** It also spotted a reference to research findings for a fictional product and asked D to describe a proposed study instead. This was an observed correction in this run. Always check important details yourself.

![Codex summary showing six slides, a 581-word script, four Q&A pairs and an estimated trip cost of KRW 1,254,000](docs/images/quietway-summary.png)

Then we asked, “Have C add two more Q&A pairs.” The same chat kept the original four and added two about cue timing and voice guidance. A, B and D received no new tasks during this follow-up. The combined file still contained the original four pairs.

![Follow-up in the strategy room confirming six Q&A pairs in the same C chat](docs/images/quietway-done.png)

</details>

## 6. Where to use it

| Project | Tasks to split across rooms |
| --- | --- |
| Software | Requirements, navigation, API review, test planning |
| Product planning | Market research, feature comparisons, pricing |
| Research | Literature review, study design, analysis plans, paper structure |
| Writing | Source notes, drafting, fact-checking, editing |
| Proposals | Requirements, strategy, costs, submission checklist |
| Education | Curriculum, lesson materials, exercises |
| Marketing | Audiences, content planning, ad copy, analytics |

## 7. Supported environments and limits

**Scale test in the Codex app on macOS.** A library app exercise completed five initial tasks and four follow-ups in the same A–D chats. All nine turns completed with at most three active at once. E had one reply. This test used the skill file directly. Larger live runs remain unverified.

| Environment | Evidence |
| --- | --- |
| Codex app on macOS | QuietWay (four rooms) and the library exercise (five rooms, nine turns). |
| Antigravity CLI | Separate earlier six-night exercise with the local tool enabled. Chat order and pinning can differ. |
| Claude Code | Simulated workflow only. No live account test. |
| Windows and Antigravity desktop | No end-to-end test. |

**Room count and concurrency are independent.** The skill no longer caps a request at four rooms or eight turns. The app follows the requested concurrency and host capacity. Each product works within its own sessions.

More sessions may increase model usage and cost. The skill directs the coordinator to explain the expected workload and seek approval before expanding beyond the authorized scope or incurring separate charges. It should pause and report unfinished work on repeated errors or lack of progress. Use non-sensitive inputs.

## 8. Technical resources

[Examples](docs/examples.md) · [CLI setup and checks](docs/technical-guide.md) · [Codex](project-workrooms/codex/.agents/skills/project-workrooms/SKILL.md) · [Antigravity](project-workrooms/antigravity/.agents/skills/project-workrooms/SKILL.md) · [Claude Code](project-workrooms/claude-code/.claude/skills/project-workrooms/SKILL.md)
