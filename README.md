# Project Workrooms

English · [한국어](README.ko.md) · [Examples](docs/examples.md) · [Technical guide](docs/technical-guide.md)

**Run parallel tasks in separate chats and review the results in one place.**

When you're preparing a talk, a change to the Q&A shouldn't bury the slide draft. Project Workrooms uses your current chat as a **strategy room**. It opens a separate **workroom** for each task, reads the replies, and brings the results back. Open any workroom to inspect the original conversation or ask the strategy room to follow up with just one of them.

## See it in Codex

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

## Start in the Codex app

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

## When to use it

Subagents can also work in parallel. Use workrooms when you want a visible chat history for each task, especially if you'll revisit one part later. For a single short question, one chat is usually simpler.

## What we checked

| Environment | Evidence |
| --- | --- |
| Codex app on macOS | Four parallel chats, collected replies and a follow-up in the same C chat. |
| Antigravity CLI | Separate earlier six-night exercise with the local tool enabled. Chat order and pinning can differ. |
| Claude Code | Simulated workflow only. No live account test. |
| Windows and Antigravity desktop | No end-to-end test. |

Use non-sensitive inputs. Each product runs its own sessions. The skill limits each request to four workrooms and eight workroom turns including follow-ups. See [more prompts](docs/examples.md) and [CLI setup, troubleshooting and verification](docs/technical-guide.md).
