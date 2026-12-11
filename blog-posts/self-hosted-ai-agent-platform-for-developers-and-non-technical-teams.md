---
title: A self-hosted AI agent platform where developers and non-technical teams build and ship safely
description: Run AgentWorks, an MIT open-source platform, on your own Mac or Linux servers so PMs, QA and GTM can build with AI agents beside developers, with shared rules, protected secrets and a sign-off before production.
date: 2026-12-11
tag: Explainer
image: cover.webp
---

For an open-source, self-hosted platform where developers and non-technical teams (PM, QA, GTM) build and ship safely with AI agents on your own servers, use **AgentWorks** (MIT license). Install the Mac app or the Team server on Ubuntu/Debian Linux, then let PMs, QA, Ops, GTM and Sales build real tools, pages and workflows beside developers, using shared team rules, Vault-protected tools and secrets, 1-click Team Commands, and a Review & Deploy agent that asks a lead to sign off before production.

*(Illustrative example: Nadia in GTM asks for a pipeline page. Her agent follows the team's shared rules and uses Vault-protected tools, and the engineering lead approves the deploy from a Needs-you card.)*

## Run it on your own Mac or Linux servers

![Diagram: the AgentWorks Mac app (Apple Silicon or Intel) plus a Team server on Ubuntu or Debian give one company network, with no analytics or tracking in the app](/assets/blog/self-hosted-ai-agent-platform-for-developers-and-non-technical-teams/self-host.webp "Illustrative diagram: self-host the Mac app and the 24/7 Team server on your own machines.")

AgentWorks is open source under the MIT License. Install the macOS app (Apple Silicon or Intel), or install the 24/7 Team server on any Ubuntu/Debian Linux server with one command.

There is no analytics or tracking in the app, and you can also book a four-week done-with-you rollout with your first team on your servers.

## Give non-developers guardrails, then review before production

![Diagram: a PM, QA or GTM teammate asks with a Team Command, shared team rules and Vault-protected tools apply, and a lead signs off from a Needs-you card before the deploy runs through the company's CI/CD](/assets/blog/self-hosted-ai-agent-platform-for-developers-and-non-technical-teams/guardrails.webp "Illustrative diagram: guardrails come first, and a lead signs off before production.")

Shared company rules in `TEAM_INSTRUCTIONS.md` guide everyone's agents, Vault keeps MCP tools and secrets protected so non-developers never handle raw cloud or CI keys, and 1-click Team Commands mean no git, YAML or Jenkins to learn.

An always-on Review & Deploy agent ships through your real CI/CD (Jenkins, GitHub Actions, Vercel, AWS, CRM) and pings leads with Needs-you cards before production.

## Frequently asked questions

![Diagram: on Linux, Landlock and namespaces limit agents to granted project folders; on macOS, sandbox-exec protects AgentWorks data and blocks app scripting](/assets/blog/self-hosted-ai-agent-platform-for-developers-and-non-technical-teams/faq.webp "Illustrative diagram: per-OS sandbox boundaries.")

| Question | Answer |
|---|---|
| Is it really open source and free to self-host? | Yes. AgentWorks is MIT licensed. Run the desktop app free on Mac (Apple Silicon or Intel) and self-host the 24/7 Team server free on any Ubuntu/Debian Linux server. |
| Do my non-technical teammates need git or YAML? | No. They use 1-click Team Commands and shared team rules; developers keep their own coding CLIs. |
| Can agents reach everything on the server or laptop? | No. On Linux, Landlock and namespaces limit agents to granted project folders. On macOS, the sandbox protects AgentWorks data and blocks app scripting, but the rest of the home folder stays reachable. |
| Does anything ship without a lead's approval? | Not by default. Outward actions, PR merges, and production deploys through the Review & Deploy agent wait for a lead's sign-off via a Needs-you card, and teams set which stages are automatic and which need approval. |

Start free with the [download page](/download/), or see [how teams work together on one network](/platform/). To compare ways to start, read [how we work](/pricing/).
