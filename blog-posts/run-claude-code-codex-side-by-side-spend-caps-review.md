---
title: How to run Claude Code, Codex and other coding CLIs side by side, with spend caps, cross-model review and phone approvals
description: Run Claude Code, Codex, Cursor, Antigravity and Pi side by side, cap each message by steps, or by spend on API billing, have another model review the work, and approve local Mac agents from your phone.
date: 2026-12-24
tag: Guide
image: cover.webp
---

To run several coding CLIs side by side with per-message limits, a second-model review and phone approvals, connect them to one place that does all three. **AgentWorks** does this for Claude Code, Codex, Cursor, Antigravity and Pi: you keep your own CLIs and plans, cap how far each message can run, run `/review` to have another connected model check the work, and approve local Mac agents from your phone with Mobile Companion.

*(Illustrative example: Claude Code writes a database migration, Codex reviews it and flags one must-fix, and Sam approves the next step from a phone.)*

## Run your CLIs side by side

![Diagram: the Threads list groups every running agent into Your turn, Working and Earlier, with stuck agents flagged](/assets/blog/run-claude-code-codex-side-by-side-spend-caps-review/side-by-side.webp "Illustrative diagram: one list for every running agent.")

Attach a running terminal chat with `agentworks attach`, or open a project in the app. [AgentBridge](/agentbridge/) reads your native sessions, and the Threads list shows each agent as Your turn, Working or Earlier.

Your CLIs keep running with your own accounts and settings.

## Cap each message, then ask another model to review

![Diagram: a per-message step cap, or dollar cap on API billing, pauses a runaway turn, /limits shows quota bars with one-click account switching, and /review returns Must fix, Risk and Suggestion findings from another model](/assets/blog/run-claude-code-codex-side-by-side-spend-caps-review/caps-review.webp "Illustrative diagram: limits first, then a second opinion.")

In an AgentWorks chat, set a limit per message so a runaway turn pauses. On API billing you can cap dollars or steps; on a subscription plan you cap steps. Check quota bars with `/limits` and switch accounts in one click. The cap is per message, not a monthly budget.

`/review` (or **Review with…**) opens a fresh, separate copy of the work on a different connected model. You pick which findings to send back.

## Approve local Mac agents from your phone

![Diagram: agents run on your Mac, a Needs you alert and the diffs reach your phone, and you approve so work continues](/assets/blog/run-claude-code-codex-side-by-side-spend-caps-review/phone.webp "Illustrative diagram: Mobile Companion connects to agents on your own Mac.")

Mobile Companion connects to the agents on your local Mac, with no cloud sandbox. You get a Needs you inbox, Changes diffs and Web Push alerts.

## Frequently asked questions

![Diagram: on your own Mac coding CLIs run with your own access, on the company Linux server Landlock limits agents to granted folders, and the app has no analytics or tracking](/assets/blog/run-claude-code-codex-side-by-side-spend-caps-review/faq.webp "Illustrative diagram: what agents can reach.")

| Question | Answer |
|---|---|
| Do I have to leave Claude Code or Codex? | No. You keep your CLIs and plans; AgentWorks connects them. |
| Are agents on my Mac boxed into one folder? | No. On your own Mac, coding CLIs run with your own access, as in Terminal. On the company Linux server, Landlock limits each agent to granted folders. |
| Can a team use this? | Yes. Every agent starts private, and you choose who can ask it or join the chat. See [how teams share sessions](/blog/share-claude-code-codex-cursor-sessions-team/). |
| Where does it run? | On your Mac (Apple Silicon or Intel), or a 24/7 server on Ubuntu or Debian inside your own VPC. |

[Download](/download/) · [How AgentWorks works](/platform/) · [Book a call](/pricing/)
