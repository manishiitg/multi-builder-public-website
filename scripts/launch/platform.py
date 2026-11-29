# /platform/: how AgentWorks works, on one page.
# Goals, Flows, LLM Gateway, Crews and Studio pages are retired and redirect here.
PLATFORM_PARTS=[
  ('01 · Collaboration','Team &amp; Chat together','People and their agents work together across Macs and server projects. Share any agent as Only me, Agent only, Full chat, or live multiplayer <b>Chat together</b> with presence while approvals and secrets stay owner-only.',None),
  ('02 · Always-On','Bots &amp; Dashboards','Turn any online agent and its project or workflow functions into a company Bot anyone can ask from the Bots page or over MCP without joining the project. Share live dashboards and Artifacts by link like a Drive file.',None),
  ('03 · Continuity','Workflows &amp; Continue online','Save repeatable work as versioned Python workflows with typed inputs, schedules, Watchers and Webhooks, with run logs and costs. Move any Mac chat to your company server with Continue online so work keeps running 24/7.',None),
  ('04 · Multi-Vendor','AgentBridge','Connect the coding agents your team already runs (Claude Code, Codex, Cursor, Antigravity, Pi, or our own agent with any model). Read native sessions, attach terminal chats, and hand tasks across agents with structured status.','/agentbridge/'),
  ('05 · Engineering','Developer-grade workspace','Multi-repo projects, owner-approved worktree setup (.agentworks/worktree.json), 1-click Watch &amp; fix PRs (fixes CI and review comments, never auto-merges), Auto-review, /btw side questions, built-in terminal and Continue in terminal.',None),
  ('06 · Knowledge','Brain','Company knowledge and skills written once in Markdown folders, with folder-level view/edit permissions, version history and Git backup, read by every agent and MCP client.','/brain/'),
  ('07 · Security','Vault &amp; Isolation','4-scope secrets (Personal, Team, Project, Company), admin isolation, 1-click MCP import, $SECRET_NAME browser login without exposing values, and operating-system workspace sandboxing.','/vault/'),
  ('08 · Library','Premade agents','Ready-made starting agents for sales, support, finance, Shopify, marketing, analytics and engineering that adapt to your company&rsquo;s tools and policies.','/agents/'),
]
PLATFORM_FAQ=[
  ("Do we have to replace Jira, Notion or Slack?","No. Your tools stay where they are. Agents work inside them through MCP servers, Slack, WhatsApp, Gmail/Google Workspace and a real browser (logged-in Chrome over CDP or headless), connected once in the Team kit."),
  ("Is it only for engineering teams?","No. Engineering and business teams share the same company network. Developers keep multi-repo worktrees, pull requests, terminals and their coding CLIs; sales, support, finance, QA, ops and product work in plain chat, Slack and WhatsApp."),
  ("Which AI tools and models does it support?","Claude Code, Codex, Cursor, Antigravity, Pi, Claude Cowork and our own agent with any model (OpenAI, Anthropic, Gemini, open or self-hosted models). Manage personal, company and Mac AI accounts in one place with quota tracking and custom models."),
  ("How does AgentWorks handle security and data residency?","AgentWorks runs inside your own VPC or on-premise servers. Workspace boundaries are enforced at the operating-system level, secrets stay inside Vault across four scopes, and the app runs with zero external telemetry. Full details are on our Vault & Security page."),
  ("Can we self-host it ourselves?","Yes. AgentWorks is open source under the MIT License. Install the Mac app (Apple Silicon or Intel) or stand up a company Linux server with one command. We also offer a four-week done-with-you rollout for your first team."),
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
        <p class="kicker">Platform &middot; How AgentWorks Works</p>
        <h1>One governed network <span class="dim">for every team&rsquo;s AI agents.</span></h1>
        <p class="lede">Bridge engineering&rsquo;s coding agents with product, QA, ops and business teams. Keep your existing tools and AI plans, collaborate in live shared chats, and keep company agents running 24/7 inside your own infrastructure.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noreferrer">Try the demo</a>
          <a class="pd-text-link" href="{INSTALL}">Download &amp; self-host &rarr;</a>
        </div>
      </div>
    </section>

    <section class="pd-section pd-section-alt" id="how">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Operating Model</p>
          <h2>Share. Hand off. <span class="dim">Keep it running.</span></h2>
          <p>Three capabilities turn individual AI subscriptions into a connected company system.</p>
        </div>
        <div class="pd-gap-grid reveal">
          <div class="pd-gap-col">
            <div class="pd-gap-num">01</div>
            <h3>Share &amp; pair with exact control</h3>
            <p>Share any working agent as Only me, Agent only, Full chat, or live multiplayer <b>Chat together</b> &mdash; while approvals, file boundaries and secrets stay strictly owner-only.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">02</div>
            <h3>Hand work across departments</h3>
            <p>Agents delegate work with structured status across laptops, terminals and servers. Engineering and business teams collaborate inside Jira, Slack, GitHub and Workspace without copy-pasting.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">03</div>
            <h3>Keep company agents online 24/7</h3>
            <p>Move a desktop session to your server with <b>Continue online</b>, publish shared company <b>Bots</b>, and automate repeatable work with versioned Python workflows, schedules and Watchers.</p>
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

    <section class="pd-section pd-section-alt" id="parts">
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

    <section class="pd-section" id="readiness">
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
            <h3>Lower total AI spend across teams</h3>
            <p>Keep individual subscriptions people already pay for, route routine background jobs to lower-cost models, and share skills so teams stop paying to re-explain the same context.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">03 &middot; Security &amp; Privacy</div>
            <h3>Isolated execution on your servers</h3>
            <p>Runs inside your own VPC or on-prem servers with OS-level workspace boundaries, scoped Vault secrets, and zero external app telemetry. <a href="/vault/">Read security architecture &rarr;</a></p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">04 &middot; Ownership</div>
            <h3>Human approvals &amp; zero lock-in</h3>
            <p>Outward messages, payments and code merges wait for human approval by default. The full codebase is open and auditable under the MIT License.</p>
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
pages['platform/index.html']=head('How AgentWorks Works - One Governed Network for Every Team\'s AI Agents','Bridge engineering coding agents with product, QA, sales, support and ops on one company network. Live Chat together, 24/7 company Bots, Python workflows, Brain and Vault on your servers.','/platform/',og='agentworks-product-og.jpg',extra_ld=ld(faq_ld(PLATFORM_FAQ),BC('How it works','/platform/')))+header('platform')+platform_body+footer()
SITEMAP_EXTRA=globals().get('SITEMAP_EXTRA',[])+[('/platform/','2026-11-30')]
