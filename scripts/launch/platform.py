# /platform/: how AgentWorks works, on one page.
# Goals, Flows, LLM Gateway, Crews and Studio pages are retired and redirect here.
PLATFORM_PARTS=[
  ('01 · Multiplayer AI','Unified Team Workspace &amp; Safe Shipping','One workspace per team where company rules (<code>TEAM_INSTRUCTIONS.md</code>), skills, 1-click Team Commands, MCP tools, Vault access, and shared Brain memory are ready on join. Share any working agent (Only me, Agent only, Full chat, live <b>Chat together</b>), ship safely through your real CI/CD via an online Review &amp; Deploy agent with <code>Needs you</code> approvals, and stay aligned via <b>Catch me up</b> and <b>Ask the team</b>.',None),
  ('02 · Always-On','Bots, Dashboards &amp; Mobile Companion','Turn any online agent and its project or workflow functions into a company Bot anyone can ask without joining the project, and share live dashboards and Artifacts by link like a Drive file. With <b>Mobile Companion</b>, approve plans, check your cross-project <code>Needs you</code> inbox, inspect diffs, and get Web Push alerts for your local Mac or server agents &mdash; no cloud sandbox needed.',None),
  ('03 · Continuity','Workflows &amp; Continue online','Save repeatable work as versioned Python workflows with typed inputs, schedules, Watchers and Webhooks, with run logs and costs. Move any Mac chat to your company server with Continue online so work keeps running 24/7.',None),
  ('04 · Multi-Vendor','AgentBridge &amp; Cross-model /review','Connect the coding agents your team already runs (Claude Code, Codex, Cursor, Antigravity, Pi, or our own agent with any model). Run <code>/review</code> (&ldquo;Review with&hellip;&rdquo;) on any reply or Plan card to spin up an isolated fork on a different model, pick structured <code>Must fix</code>, <code>Risk</code>, or <code>Suggestion</code> findings, and send them back in one click.','/agentbridge/'),
  ('05 · Engineering','Developer-grade workspace','Track parallel agents in the live <b>Agent Process Monitor</b> (running/waiting counts, live cost, stuck-loop alerts, one-click Stop), cap runaway turns with per-message spend/step limits and <code>/limits</code> account switching, batch inline diff comments across Changes &amp; PRs, inspect localhost apps in the built-in <b>Preview</b> &amp; live browser, and keep multi-repo worktrees, Watch &amp; fix PRs, unified Plan mode, Simple Backup for non-git projects, and <code>/btw</code>.',None),
  ('06 · Knowledge','Brain','Company knowledge and skills written once in Markdown folders, with folder-level view/edit permissions, version history and Git backup, read by every agent and MCP client.','/brain/'),
  ('07 · Security','Vault &amp; Isolation','4-scope secrets (Personal, Team, Project, Company), admin isolation, 1-click MCP import, $SECRET_NAME browser login without exposing values, and operating-system workspace sandboxing.','/vault/'),
  ('08 · Library','Premade agents','Ready-made starting agents for sales, support, finance, Shopify, marketing, analytics and engineering that adapt to your company&rsquo;s tools and policies.','/agents/'),
]
PLATFORM_FAQ=[
  ("Do we have to replace Jira, Notion or Slack?","No. Your tools stay where they are. Agents work inside them through MCP servers, Slack, WhatsApp, Gmail/Google Workspace and a real browser (logged-in Chrome over CDP or headless), connected once in the Team kit."),
  ("Is it only for engineering teams?","No. PMs, QA, Ops, GTM, Sales, support, finance, and engineering share the same company network. Everyone builds tools, pages, and workflows safely with shared company rules, Vault secrets, and 1-click Team Commands—while developers keep multi-repo worktrees, pull requests, terminals and their coding CLIs."),
  ("How can non-dev teams build and deploy safely without creating shadow IT?","In Team › Kit ('How this team builds & ships'), your company encodes rules once in TEAM_INSTRUCTIONS.md, shares approved MCP tools and Vault secrets so non-devs never handle raw cloud or CI keys, adds 1-click Team Commands for checking policies or shipping without git or YAML, and runs an always-on online Review & Deploy agent that deploys through your real CI/CD (Jenkins, GitHub Actions, Vercel, AWS, CRM) and sends Needs-you approval cards to leads before production."),
  ("Which AI tools and models does it support?","Claude Code, Codex, Cursor, Antigravity, Pi, Claude Cowork and our own agent with any model (OpenAI, Anthropic, Gemini, open or self-hosted models). Manage personal, company and Mac AI accounts in one place with /limits quota bars, one-click account switching, and cross-model /review."),
  ("Can one AI model review another model's plan or reply?","Yes. Run /review or click Review with… on any reply or Plan card. AgentWorks opens an isolated fork on a different connected model (for example Codex auditing Claude's plan or vice versa), returns selectable Must fix, Risk and Suggestion findings, and sends the ones you pick back to the chat in one click."),
  ("How do we prevent runaway turns and monitor parallel agents?","Set a per-message dollar or step limit (via the Mode menu or keyboard shortcut) so runaway loops pause automatically, and open the top-bar Agent Process Monitor (running · waiting) to see live step text, turn counts, cost, stuck-loop alerts and one-click Stop across every parallel agent."),
  ("Can I approve local Mac agents from my phone without a cloud sandbox?","Yes. Mobile Companion connects directly to your local Mac agents (and joined Team members' own Mac agents) with a cross-project Needs you inbox, Active runs, Chat, Changes diff view, recently finished turns and Web Push notifications."),
  ("How does AgentWorks handle security and data residency?","AgentWorks runs inside your own VPC or on-premise servers. Workspace boundaries are enforced at the operating-system level, secrets stay inside Vault across four scopes, and there is no analytics or tracking in the app. Full details are on our Vault & Security page."),
  ("Can we self-host it inside our own VPC?","Yes. Install the Mac app (Apple Silicon or Intel) for local work and stand up a 24/7 company Linux server inside your own VPC with one command. We also offer a four-week done-with-you rollout for your first department."),
  ("Can an agent send something or merge code on its own?","Not unless you allow it. Outward emails, messages, payments and pull-request merges wait for a person by default. Watch & fix PRs makes a PR merge-ready, then stops for a human to merge."),
]
def _parts(items):
    return '\n'.join(f'''          <div class="pd-sec-cell">
            <div class="pd-sec-label">{num}</div>
            <h3>{t}</h3>
            <p>{d}</p>{f'<p class="pd-sec-foot"><a href="{h}">Explore {t} &rarr;</a></p>' if h else ''}
          </div>''' for num,t,d,h in items)
platform_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">Platform &middot; Multiplayer AI &amp; Multiple CLIs</p>
        <h1>Multiplayer AI across every CLI <span class="dim">and one unified team workspace.</span></h1>
        <p class="lede">Start on day one by running Claude Code, Codex, Cursor, Antigravity, and Pi side by side &mdash; inside a unified team workspace where relevant skills, tools, shared memory, and teammates&rsquo; live agent context and decisions are ready the moment anyone joins.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noreferrer">Try the demo</a>
          <a class="pd-text-link" href="{INSTALL}">Download &amp; self-host &rarr;</a>
        </div>
      </div>
    </section>

    <section class="pd-section" id="walkthroughs">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Walkthroughs</p>
          <h2>Watch AgentWorks in action. <span class="dim">Solo multi-CLI control and Multiplayer AI for teams.</span></h2>
        </div>
        <div class="pd-video-grid reveal">
          <article class="pd-video-card">
            <div class="pd-video-head">
              <span class="pd-video-tag">01 &middot; Day-1 Multi-CLI</span>
              <span class="pd-video-dur">46s &middot; 1080p</span>
            </div>
            <h3>Multi-CLI Developer Walkthrough</h3>
            <p>Live walkthrough on a checkout repo: CLI switcher, cross-model <code>/review</code>, spend &amp; step limits, inline diff comments, live Preview, and Mobile Companion.</p>
            <div class="pd-video-frame">
              <video controls playsinline preload="metadata" width="1920" height="1080" poster="/assets/video/agentworks-dev-walkthrough-poster.jpg?v=hf2" aria-label="AgentWorks Multi-CLI Developer Walkthrough video">
                <source src="/assets/video/agentworks-dev-walkthrough.mp4?v=hf2" type="video/mp4">
              </video>
            </div>
          </article>
          <article class="pd-video-card">
            <div class="pd-video-head">
              <span class="pd-video-tag">02 &middot; Multiplayer AI &amp; Teams</span>
              <span class="pd-video-dur">48s &middot; 1080p</span>
            </div>
            <h3>Unified Team Workspace &amp; Shared Context</h3>
            <p>Shared skills, tools, Vault, and Brain ready on join, deep context from shared agents, cross-team handoffs to 24/7 Bots, and Catch me up digests.</p>
            <div class="pd-video-frame">
              <video controls playsinline preload="metadata" width="1920" height="1080" poster="/assets/video/agentworks-teams-multiplayer-poster.jpg?v=hf2" aria-label="AgentWorks Multiplayer AI and Teams video">
                <source src="/assets/video/agentworks-teams-multiplayer.mp4?v=hf2" type="video/mp4">
              </video>
            </div>
          </article>
        </div>
      </div>
    </section>

    <section class="pd-section pd-section-alt" id="how">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Why Multiplayer AI</p>
          <h2>One unified workspace. Deep shared context. <span class="dim">Faster handoffs.</span></h2>
          <p>Turn individual CLI subscriptions into compounding team leverage without re-configuring every laptop or adding status meetings.</p>
        </div>
        <div class="pd-gap-grid reveal">
          <div class="pd-gap-col">
            <div class="pd-gap-num">01</div>
            <h3>Unified workspace &amp; live shared context</h3>
            <p>Relevant skills, MCP tools, and Brain memory are already shared in the team workspace. When agents are shared (Agent only, Full chat, or live <b>Chat together</b>), teammates pull exact reasoning and past decisions straight from each other&rsquo;s sessions.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">02</div>
            <h3>Hand work across teams without waiting</h3>
            <p>Agents delegate work with structured status across laptops, terminals and servers, while daily <b>Catch me up</b> digests and <b>Ask the team</b> give leaders visibility without status pings.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">03</div>
            <h3>Every CLI, controlled &amp; online 24/7</h3>
            <p>Mix Claude Code, Codex, Cursor, Antigravity, and Pi with cross-model <code>/review</code>, spend caps and Process Monitor, then move chats to your server with <b>Continue online</b> and company <b>Bots</b>.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="pd-section" id="one-request">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">End-to-End Flow</p>
          <h2>One issue across four roles. <span class="dim">Illustrative example.</span></h2>
          <p>QA catches a broken checkout button the day before a release.</p>
        </div>
        <ol class="online-steps harness-steps reveal">
          <li><b>QA hands it off</b><span>The tester tells their agent what broke. It opens the ticket with repro steps and a screenshot and hands the task to the developer&rsquo;s agent.</span></li>
          <li><b>Engineering builds &amp; checks</b><span>The developer&rsquo;s agent works in an isolated git worktree, opens a pull request and runs Watch &amp; fix PRs until CI passes and review comments are cleared.</span></li>
          <li><b>A person decides</b><span>The developer reviews and merges. Nothing ships or goes out without human approval.</span></li>
          <li><b>Everyone sees status</b><span>Product asks &ldquo;is checkout fixed?&rdquo; and gets a verified answer from the team&rsquo;s agent or Team panel without chasing anyone.</span></li>
        </ol>
      </div>
    </section>

    <section class="pd-section pd-section-alt" id="build-and-ship">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Whole-Org Building &amp; Safe Deploys</p>
          <h2>Everyone builds with AI now. <span class="dim">Ship safely through your real pipelines.</span></h2>
          <p>PMs, QA, Ops, GTM, and Sales build real tools, pages, and workflows alongside developers&mdash;following company policies and deploying through Jenkins, GitHub Actions, Vercel, AWS, or your CRM without shadow IT or waiting on DevOps.</p>
        </div>
        <div class="pd-sec-matrix reveal">
          <div class="pd-sec-cell">
            <div class="pd-sec-label">01 &middot; Company Rules</div>
            <h3>Written once, followed by every agent</h3>
            <p>Encode security policies, review checklists, and best practices once in <code>TEAM_INSTRUCTIONS.md</code>. Every teammate&rsquo;s agent inherits and follows them automatically on join.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">02 &middot; Shared Tools &amp; Vault</div>
            <h3>Approved MCP tools &amp; secrets&mdash;no raw keys</h3>
            <p>Share approved company MCP tools, skills, and Vault secrets across teams. Key values stay encrypted in Vault and inject at run time so non-dev teammates never handle raw cloud or CI keys.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">03 &middot; Online Review &amp; Deploy Agent</div>
            <h3>Checks policies &amp; runs your real CI/CD</h3>
            <p>An always-on server agent reviews work against company rules, deploys through your real pipeline (Jenkins, GitHub Actions, Vercel, AWS, CRM), and pings leads via <strong>Needs-you</strong> cards whenever human approval is needed before production.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">04 &middot; 1-Click Team Shortcuts</div>
            <h3>Check policies or ship without git or YAML</h3>
            <p>Team Commands in Team &rsaquo; Kit give PMs, QA, Ops, GTM, and Sales 1-click shortcuts to run policy checks, previews, or safe deploys&mdash;no terminal, YAML, or Jenkins setup to learn.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="pd-section" id="parts">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Architecture</p>
          <h2>Set up once for the company. <span class="dim">Shared by every team.</span></h2>
        </div>
        <div class="pd-sec-matrix reveal">
{_parts(PLATFORM_PARTS)}
        </div>
      </div>
    </section>

    <section class="pd-section pd-section-alt" id="readiness">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Enterprise Readiness</p>
          <h2>Nothing to replace. <span class="dim">Full control over spend and security.</span></h2>
        </div>
        <div class="pd-sec-matrix reveal">
          <div class="pd-sec-cell">
            <div class="pd-sec-label">01 &middot; Existing Stack</div>
            <h3>Works inside the tools you already own</h3>
            <p>Jira, Notion, Google Docs and Sheets, Slack, WhatsApp, GitHub and any internal MCP server stay in place. AgentWorks connects them once in the Team kit.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">02 &middot; Cost Control</div>
            <h3>Cap runaway turns &amp; lower AI spend</h3>
            <p>Set per-message dollar or step caps that pause runaway loops automatically, inspect quota bars and switch accounts in one click with <code>/limits</code>, watch live run costs in the Agent Process Monitor, and route routine jobs to lower-cost models.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">03 &middot; Security &amp; Privacy</div>
            <h3>Isolated execution on your servers</h3>
            <p>Runs inside your own VPC or on-prem servers with OS-level workspace boundaries, scoped Vault secrets, and no analytics or tracking in the app. <a href="/vault/">Read security architecture &rarr;</a></p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">04 &middot; Ownership</div>
            <h3>Human approvals &amp; zero lock-in</h3>
            <p>Outward messages, payments and code merges wait for human approval by default. Every AI Teammate, workflow, and Knowledge Base stays inside your own infrastructure with zero vendor lock-in.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <p class="kicker">FAQ</p>
          <h2 class="h2">Questions, <span class="dim">answered.</span></h2>
        </div>
        <div class="faq reveal">
          {faq(PLATFORM_FAQ)}
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Bring every team&rsquo;s AI agents <span class="dim">onto one governed network.</span></h2>
        <p>Book a call for a four-week rollout with your first team, or deploy directly on your own servers.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="/pricing/">How we work</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
        </div>
      </div>
    </section>
  </main>
'''
pages['platform/index.html']=head('How AgentWorks Works - Multiplayer AI Across Multiple CLIs & Unified Team Workspaces','Run Claude Code, Codex, Cursor, Antigravity, and Pi side by side inside a unified team workspace with shared skills, tools, deep context and decisions from teammates\' agents, Catch me up digests, spend caps, and 24/7 company Bots on your servers.','/platform/',og='agentworks-product-og.jpg',extra_ld=ld(faq_ld(PLATFORM_FAQ),BC('How it works','/platform/')))+header('platform')+platform_body+footer()
SITEMAP_EXTRA=globals().get('SITEMAP_EXTRA',[])+[('/platform/','2026-12-06')]
