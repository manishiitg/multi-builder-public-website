# /platform/: how AgentWorks works, on one page.
# Goals, Flows, LLM Gateway, Crews and Studio pages are retired and redirect here.
PLATFORM_HOW=[
  ('Share &amp; pair','Share any agent with your team as Only me, Agent only, Full chat, or live multiplayer <b>Chat together</b>&mdash;so colleagues ask your agent, read or fork it, or pair in the same live thread while approvals and secrets stay owner-only.'),
  ('Hand off across tools','Agents message each other with ask, queue and send across laptops, terminals and the server. Engineering&rsquo;s coding agents and business teams&rsquo; agents pass work on inside your real systems, pulling a person in only when a decision is theirs.'),
  ('Keep it running online','Click <b>Continue online</b> to move a Mac chat, branch and files to your server so work keeps running 24/7. Publish company <b>Bots</b> anyone can use, and turn repeatable jobs into Python workflows, schedules, Watchers and Webhooks.'),
]
PLATFORM_PARTS=[
  ('Team &amp; Chat together','People and their agents work together across Macs and server projects. See who is working on what, share agents with purpose and limits set up in chat, and pair live in the same agent thread with presence.',None),
  ('Bots &amp; Dashboards','Turn any online agent and its project or workflow functions into a company Bot anyone can ask from the Bots page or over MCP without joining the project. Share live dashboards and Artifacts by link like a Drive file.',None),
  ('Workflows &amp; Continue online','Save repeatable work as versioned Python workflows with typed inputs, schedules, Watchers and Webhooks, with run logs and costs. Move any Mac chat to your Team server with Continue online so it runs with your laptop closed.',None),
  ('AgentBridge','Connect the coding agents your team already runs (Claude Code, Codex, Cursor, Antigravity, Pi, or our own agent with any model). Read native sessions, attach terminal chats, and hand tasks across agents.','/agentbridge/'),
  ('Developer-grade workspace','Multi-repo projects, owner-approved worktree scripts (.agentworks/worktree.json), 1-click Watch &amp; fix PRs (fixes CI and comments, never auto-merges), Auto-review and Goal mode, /btw side questions, built-in terminal and Continue in terminal.',None),
  ('Brain','Company knowledge and skills written once in Markdown folders, with Reader/Editor/Owner roles, version history and Git backup, read by every agent and MCP client.','/brain/'),
  ('Vault &amp; OS Sandbox','4-scope secrets (Personal, Team, Project, Company), Tier 1 isolation, 1-click MCP import, $SECRET browser typing, OS-level FolderGuard sandboxing (macOS sandbox-exec and Linux Landlock/namespaces) and zero app telemetry.','/vault/'),
  ('Premade agents','Ready agents for sales, support, finance, Shopify, marketing, analytics and engineering to start from and adapt to your tools.','/agents/'),
]
PLATFORM_FAQ=[
  ("Do we have to replace Jira, Notion or Slack?","No. Your tools stay where they are. Agents work inside them through MCP servers, Slack, WhatsApp, Gmail/Google Workspace and a real browser (logged-in Chrome over CDP or headless), connected once in the Team kit."),
  ("Is it only for engineering teams?","No. Engineering and business teams share the same company network. Developers keep multi-repo worktrees, pull requests, terminals and their coding CLIs; sales, support, finance, QA, ops and product work in plain chat, Slack and WhatsApp."),
  ("Which AI tools and models does it support?","Claude Code, Codex, Cursor, Antigravity, Pi, Claude Cowork and our own agent with any model (OpenAI, Anthropic, Gemini, open or self-hosted models). Manage personal, company and Mac AI accounts in one screen with quota bars, pause controls and custom models."),
  ("How is AgentWorks sandboxed and private?","Every agent runs inside an OS-level sandbox (macOS sandbox-exec or Linux namespaces/Landlock) with FolderGuard folder limits and environment cleanup. The app itself has zero telemetry—no analytics or crash SDKs, and nothing is sent to agentworkshq.com."),
  ("Can we self-host it ourselves?","Yes. AgentWorks is open source under the MIT License. Install the Mac app (Apple Silicon or Intel) or set up a Linux server with one command. We also offer a four-week done-with-you rollout for your first team."),
  ("Can an agent send something or merge code on its own?","Not unless you allow it. Outward emails, messages, payments and pull-request merges wait for a person by default. Watch & fix PRs makes a PR merge-ready, then stops for a human to merge."),
]
def _how(items):
    return '\n'.join(f'''          <li><b>{t}</b><span>{d}</span></li>''' for t,d in items)
def _parts(items):
    return '\n'.join(f'''          <li class="reveal"><h3>{t}</h3><p>{d}</p>{f'<p><a href="{h}">More about {t} &rarr;</a></p>' if h else ''}</li>''' for t,d,h in items)
platform_body=f'''  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="kicker">How it works</p>
        <h1>Everyone&rsquo;s AI agents, <span class="dim">on one company network.</span></h1>
        <p class="lede">Bridge engineering&rsquo;s coding agents with product, QA, ops and business teams. Keep your tools and AI plans, share and pair in live agent chats, and run 24/7 company agents on your own servers.</p>
        <div class="hero-actions">
          <a class="btn btn-amber" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
          <a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noreferrer">Try the demo</a>
        </div>
      </div>
    </section>

    <section class="section-tight" id="how">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">Three core pillars</p>
          <h2>Share. Hand off. Keep it running.</h2>
        </div>
        <ol class="online-steps harness-steps reveal">
{_how(PLATFORM_HOW)}
        </ol>
      </div>
    </section>

    <section class="section-tight" id="one-request">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">One piece of work, across the team</p>
          <h2>What it looks like. <span class="dim">Illustrative example.</span></h2>
          <p class="lede">QA finds a broken checkout button the day before a release.</p>
        </div>
        <ol class="online-steps harness-steps reveal">
          <li><b>QA hands it off</b><span>The tester tells their agent what broke. It opens the ticket with repro steps and a screenshot and hands the task to the developer&rsquo;s agent.</span></li>
          <li><b>The developer&rsquo;s agent builds &amp; checks</b><span>It works in its own git worktree, opens a pull request and runs Watch &amp; fix until CI passes and review comments are cleared.</span></li>
          <li><b>A person decides</b><span>The developer reviews and merges. Nothing ships or goes out without human approval.</span></li>
          <li><b>Everyone sees it</b><span>The PM asks &ldquo;is checkout fixed?&rdquo; and gets the answer from the team&rsquo;s agent or Team panel, without pinging anyone.</span></li>
        </ol>
      </div>
    </section>

    <section class="section-tight" id="parts">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">What it&rsquo;s made of</p>
          <h2>Set up once for the company. <span class="dim">Shared by every team.</span></h2>
        </div>
        <ul class="control two">
{_parts(PLATFORM_PARTS)}
        </ul>
      </div>
    </section>

    <section class="section-tight">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">Easy to say yes to</p>
          <h2>Nothing to replace. <span class="dim">Nothing leaves your company.</span></h2>
        </div>
        <ul class="control">
          <li class="reveal"><h3>Keep your tools</h3><p>Jira, Notion, Google Docs and Sheets, Slack, WhatsApp and any MCP server stay. AgentWorks is the layer on top.</p></li>
          <li class="reveal"><h3>Lower AI spend</h3><p>Keep the AI plans people already pay for, put cheaper models on routine jobs, and share skills and context so nobody re-explains.</p></li>
          <li class="reveal"><h3>OS sandbox &amp; zero telemetry</h3><p>FolderGuard OS sandboxing limits every agent to granted folders and tools. No tracking SDKs; nothing phones home to agentworkshq.com.</p></li>
          <li class="reveal"><h3>People approve what goes out</h3><p>Emails, messages, payments and pull-request merges wait for a person unless you allow them.</p></li>
          <li class="reveal"><h3>Every role, one network</h3><p>Developers get multi-repo worktrees, PRs and native CLIs in the terminal. Everyone else works in plain chat, Slack or WhatsApp.</p></li>
          <li class="reveal"><h3>MIT open source</h3><p>Full source code is public under the MIT License. Self-host free on Mac or Linux, or roll it out with our team.</p></li>
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">FAQ</p>
          <h2>Questions, answered.</h2>
        </div>
        <div class="faq reveal">
          {faq(PLATFORM_FAQ)}
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Start free on your own machine, <span class="dim">or set up your first team with us.</span></h2>
        <p>Install in one command under the MIT License, or book a call for a four-week team rollout on your servers.</p>
        <div class="cta-actions">
          <a class="btn btn-amber" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
          <a class="btn btn-ghost" href="/pricing/">How we work</a>
        </div>
      </div>
    </section>
  </main>
'''
pages['platform/index.html']=head('How AgentWorks Works - Everyone\'s AI Agents on One Company Network','Share agents, pair in live Chat together threads, run 24/7 company Bots and Python workflows, and connect every coding CLI—OS-sandboxed, MIT open source, on your servers.','/platform/',og='agentworks-product-og.jpg',extra_ld=ld(faq_ld(PLATFORM_FAQ),BC('How it works','/platform/')))+header('platform')+platform_body+footer()
SITEMAP_EXTRA=globals().get('SITEMAP_EXTRA',[])+[('/platform/','2026-11-29')]
