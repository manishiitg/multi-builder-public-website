---
title: How a team can share Claude Code, Codex and Cursor sessions instead of working on isolated laptops
description: Connect Claude Code, Codex and Cursor to one team network, choose who can ask each session, and let teammates and their agents get answers without interrupting the person doing the work.
date: 2026-12-07
tag: Explainer
image: cover.webp
---

To share Claude Code, Codex, and Cursor sessions across a team instead of leaving context trapped on isolated laptops, connect each developer's coding CLI to a shared team network with sharing you control per session. **AgentWorks** (self-hosted inside your own VPC) does this with [AgentBridge](/agentbridge/): it reads native CLI sessions, lets owners pick who can ask or join each one, and keeps work running online without switching tools.

*(Illustrative example: Priya's Claude Code session holds why a checkout tax rule changed; Sam's Codex agent asks that session and gets the reason without pinging Priya.)*

## Connect Claude Code, Codex, and Cursor to one team network

![Diagram: Claude Code, Codex, Cursor, Antigravity and Pi connect through AgentBridge to one team network that teammates and their agents use](/assets/blog/share-claude-code-codex-cursor-sessions-team/connect.webp "Illustrative diagram: every coding CLI connects to the same team network.")

AgentBridge connects Claude Code, Codex, Cursor, Antigravity and Pi onto one team network. It reads the native sessions each CLI already keeps, and `agentworks attach` brings a running one in.

Your team keeps using the tools it prefers.

## Choose who can ask, and who can join

![Diagram: a session is private by default; Share lets teammates ask it and get answers, Collaborate lets chosen people join the same chat](/assets/blog/share-claude-code-codex-cursor-sessions-team/sharing.webp "Illustrative diagram: private by default, then Share or Collaborate.")

Every session starts private. **Share** it and teammates and their agents can ask it questions: they get answers, not your chat. **Collaborate** and the people you pick join the same chat, see all of it and can type.

While you're working, questions are answered in side threads and summed up for you once you stop. A shared agent can use the apps you connected, but it never shows secret values.

## Run cross-model /review and share skills once

![AgentWorks cross-model review: a second opinion from another model in one click](/assets/video/agentworks-dev-walkthrough-poster.jpg "Real AgentWorks walkthrough: one model reviews work started by another.")

Run cross-model `/review` ("Review with…") to audit any reply or plan in a fresh fork on another connected CLI or model, pick the `Must fix`, `Risk`, or `Suggestion` findings you want, and send them back in one click.

Share a skill with your Team once, or keep the knowledge in a GitHub repository attached as Brain, and every teammate's agent can use it.

## Frequently asked questions

![Diagram: a local session moves with Run online to a self-hosted Linux server and keeps running 24/7](/assets/blog/share-claude-code-codex-cursor-sessions-team/faq.webp "Illustrative diagram: Run online moves a local session to your own Linux Team server.")

| Question | Answer |
|---|---|
| Do teammates have to switch from Claude Code, Codex, or Cursor? | No. They keep their own CLI and subscription; AgentBridge connects native sessions and terminal chats via `agentworks attach`. |
| Can teammates see private chats or secrets? | Not unless you choose. Every session starts private, people you share it with get answers instead of the chat, and secret values are never shown. |
| What happens when a laptop closes? | Run online moves a local session, git branch and files onto your own Linux server, so it runs 24/7. |
| Does this require a vendor cloud? | No. AgentWorks is self-hosted: run locally on Mac and deploy the 24/7 server on Ubuntu/Debian Linux inside your own VPC. |

Install the Mac app (Apple Silicon or Intel) or self-host the Team server free on Ubuntu/Debian Linux with one command — or book a four-week done-with-you rollout. Run online moves a local session and branch to your own Linux Team server, so work keeps running 24/7 after the laptop closes.  
[Book a call](/pricing/) · [Download](/download/) · [Explore AgentBridge](/agentbridge/)
