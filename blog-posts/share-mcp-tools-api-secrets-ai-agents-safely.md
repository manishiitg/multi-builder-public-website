---
title: How to share MCP tools and API secrets across AI agents without pasting keys into prompts
description: Save each key once in a vault, let agents use it by name, decide which teams can use each MCP tool, and keep a record of every call.
date: 2026-12-28
tag: Guide
image: cover.webp
---

To share MCP tools and API secrets across AI agents safely, save each key once in a vault, let agents use it by name, and decide per team who may use each tool. **AgentWorks** does this with [Vault](/vault/) on your own server: keys are filled in when an agent runs, so they stay out of prompts and project files, and every tool call is logged.

*(Illustrative example: a new customer goes live. The agents of sales, engineering and finance need the CRM, the code repository and the billing system. Each key is saved once, and nobody pastes one into a chat.)*

## Give every key an owner

![Diagram: a key belongs to one person, one team, one project or the whole company](/assets/blog/share-mcp-tools-api-secrets-ai-agents-safely/scopes.webp "Illustrative diagram: who each key belongs to.")

Save a key once, where it belongs: with one person, a team, a project or the whole company. When it changes, save the new value under the same name, and everything that uses it keeps working.

Server admins manage company keys only. Personal, team and project keys stay with their owners and members.

## Decide which teams can use each tool

![Diagram: an admin connects a tool, chooses the teams that may use it, and every call is checked and logged](/assets/blog/share-mcp-tools-api-secrets-ai-agents-safely/tools.webp "Illustrative diagram: a company tool stays closed until an admin gives a team access.")

When an admin connects an MCP server for the company, nobody can use it until the admin gives a team access. Admins can also block single actions. Each call is logged with the person and the agent.

Tools you already use in Claude Code, Codex or Cursor can be imported on your Mac. Those work in that project right away.

## Keep keys out of prompts and files

![Diagram: scripts and the browser get the key by name when they run, so it stays out of prompts and project files](/assets/blog/share-mcp-tools-api-secrets-ai-agents-safely/runtime.webp "Illustrative diagram: the key is filled in only when the agent runs.")

You ask an agent to "use CRM_API_KEY". Its scripts read the key as `SECRET_CRM_API_KEY`, so there is no `.env` file to send around.

For websites with a login, the agent types `$SECRET_PORTAL_PASSWORD` in the built-in browser, and the server puts in the real password.

## Frequently asked questions

![Diagram: people see names only, agents get the key when they run, and a leaked key must be replaced with its provider](/assets/blog/share-mcp-tools-api-secrets-ai-agents-safely/faq.webp "Illustrative diagram: the limits to plan for.")

| Question | Answer |
|---|---|
| Can teammates see the key? | Not in the app: they see its name. An agent does get the key when it runs, so give keys only to people you trust to use them. |
| If I share my agent, can others use my keys? | The agent can use the apps and keys you connected while it answers them. They never see the values. |
| What if a key leaks? | Replace it with its provider. A key already handed to a running job can't be taken back. |
| Where are the keys kept? | On your Mac, or on your own Linux server when the whole team works there. The app has no analytics or tracking. |

[How Vault works](/vault/) · [Share secrets step by step](/docs/guides/share-secrets/) · [Book a call](/book/)
