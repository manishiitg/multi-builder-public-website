---
title: How a team can share Claude Code, Codex and Cursor sessions instead of working on isolated laptops
description: Connect Claude Code, Codex and Cursor to one team network, choose what each session shares, and let teammates and their agents pull context without interrupting the person doing the work.
date: 2026-12-07
tag: Explainer
image: /assets/video/agentworks-teams-multiplayer-poster.jpg
---

To share Claude Code, Codex, and Cursor sessions across a team instead of leaving context trapped on isolated laptops, connect each developer's coding CLI to a shared team network with per-session sharing controls. **AgentWorks** (self-hosted inside your own VPC) does this with [AgentBridge](/agentbridge/): it reads native CLI sessions, lets owners pick what each session shares, and lets teammates and their agents pull context, pair live, or continue work online without switching tools.

*(Illustrative example: Priya's Claude Code session holds why a checkout tax rule changed; Sam's Codex agent pulls that decision directly without pinging Priya.)*

## Connect Claude Code, Codex, and Cursor to one team network

![Diagram: Claude Code, Codex, Cursor, Antigravity and Pi connect through AgentBridge to one team network that teammates and their agents use](/assets/blog/share-claude-code-codex-cursor-sessions-team/connect.webp "Illustrative diagram: every coding CLI connects to the same team network.")

AgentBridge connects Claude Code, Codex, Cursor, Antigravity and Pi onto one team network. It reads the native sessions each CLI already keeps, and `agentworks attach` brings a running one in.

Your team keeps using the tools it prefers.

## Choose what each session shares and pull context

![Walkthrough video: a teammate's agent pulls context and decisions from another shared agent session](/assets/video/agentworks-teams-multiplayer.mp4 "Walkthrough diagram (illustrative example): owners pick how much a session shares, and teammates' agents pull context without interrupting them.")

Each session has four modes: Only me, Agent only, Full chat, and Chat together for live pairing. Teammates and their agents pull context and decisions without interrupting the owner, while approvals, Vault secrets and settings stay owner-only.

Daily Catch me up digests summarize what happened across the team, Ask the team answers questions from shared work without interrupting anyone, and ask, queue and send hand tasks from one CLI to another.

## Run cross-model /review and share skills once

![AgentWorks cross-model review: a second opinion from another model in one click](/assets/video/agentworks-dev-walkthrough-poster.jpg "Real AgentWorks walkthrough: one model reviews work started by another.")

Run cross-model `/review` ("Review with…") to audit any reply or plan in a fresh fork on another connected CLI or model, pick the `Must fix`, `Risk`, or `Suggestion` findings you want, and send them back in one click.

Teach a skill once in the shared Team kit or Brain, and every teammate's agent inherits it.

## Frequently asked questions

![Diagram: a local session moves with Continue online to a self-hosted Linux server and keeps running 24/7](/assets/blog/share-claude-code-codex-cursor-sessions-team/faq.webp "Illustrative diagram: Continue online moves a local session to your own Linux Team server.")

| Question | Answer |
|---|---|
| Do teammates have to switch from Claude Code, Codex, or Cursor? | No. They keep their own CLI and subscription; AgentBridge connects native sessions and terminal chats via `agentworks attach`. |
| Can teammates see private chats or secrets? | No. Every session starts as `Only me`; approvals, Vault secrets and settings stay owner-only. |
| What happens when a laptop closes? | Continue online moves a local session, git branch and files onto your own Linux server, so it runs 24/7. |
| Does this require a vendor cloud? | No. AgentWorks is self-hosted: run locally on Mac and deploy the 24/7 server on Ubuntu/Debian Linux inside your own VPC. |

Install the Mac app (Apple Silicon or Intel) or self-host the Team server free on Ubuntu/Debian Linux with one command — or book a four-week done-with-you rollout. Continue online moves a local session and branch to your own Linux Team server, so work keeps running 24/7 after the laptop closes.  
[Try it in the demo](https://demo.agentworkshq.com/) · [Download](/download/) · [Explore AgentBridge](/agentbridge/)
