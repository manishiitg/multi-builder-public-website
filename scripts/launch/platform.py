# /platform/: how AgentWorks works, on one page.
# Goals, Flows, LLM Gateway, Crews and Studio pages are retired and redirect here.
PLATFORM_PARTS=[
  ('01 · AI Teammates','1-Click Run Online &amp; Shared Owners','Turn any local Mac agent into a 24/7 <b>AI Teammate</b> in one click &mdash; moving files, skills, memory, Knowledge Bases, dashboards, and schedules onto your VPC with zero setup wizards. AI Teammates appear in one top-level left-menu list, with a plain-English Identity Card and scoped shared-owner collaborator controls (stop, approve, queue, steer) without exposing Space files or secrets.',None),
  ('02 · Collaborate &amp; Ask','Unified Mac &amp; Online Asks + Mobile','One unified Ask &amp; Collaborate model works identically on Mac and 24/7 online agents: pair live in the same chat when building together, or let teammates and their agents ask in isolated Ask threads (with a 1-line count while you work and full catch-up after a break). Approve <code>Needs you</code> cards, inspect diffs, and get Web Push alerts from <b>Mobile Companion</b>.',None),
  ('03 · Goals &amp; Tasks','Coordinated Multi-Agent Teams &amp; CI/CD','Organize multiple specialized AI Teammates around shared <b>Goals &amp; Tasks</b> &mdash; with an owner teammate per Goal, live progress rings in the chat header, daily check-ins, linked Schedules &amp; Watchers, a shared Kanban board, held drafts for review, and real CI/CD deploys (Jenkins, GitHub Actions, Vercel, AWS, CRM) gated by <code>Needs you</code> sign-off.',None),
  ('04 · Cross-Provider','Bring Your Own Agent, AgentBridge &amp; /review','Keep your personal Claude Code, Codex, Cursor, Antigravity, Pi, ChatGPT, or any MCP client &mdash; even attaching personal terminal sessions with <code>agentworks attach</code>. Plug every provider into one company network, hand work across tools, and run cross-model <code>/review</code> on any reply or Plan card with zero vendor lock-in.','/agentbridge/'),
  ('05 · Engineering','Developer-grade workspace','Track parallel agents in the live <b>Agent Process Monitor</b> (running/waiting counts, live cost, stuck-loop alerts, one-click Stop), cap runaway turns with per-message spend/step limits and <code>/limits</code> account switching, batch inline diff comments across Changes &amp; PRs, inspect localhost apps in the built-in <b>Preview</b> &amp; live browser, and keep multi-repo worktrees, Watch &amp; fix PRs, unified Plan mode, Simple Backup for non-git projects, and <code>/btw</code>.',None),
  ('06 · Knowledge','Unified Memory, Skills, Brain &amp; Review &amp; Tidy','Durable facts auto-save to agent <code>MEMORY.md</code> with a 1-line note, shared <b>Skills</b> and Git-backed <b>Brain</b> folders require 1-click human approval, and weekly <b>Review &amp; tidy</b> cards batch lessons from real Asks into one <code>Approve all / Pick / Skip</code> decision.','/brain/'),
  ('07 · Security','Space-Scoped Vault &amp; Isolation','4-scope secrets (Personal, Team, Project, Company), admin isolation, 1-click MCP import, $SECRET_NAME browser login without exposing values, zero personal logins on online AI Teammates, and operating-system workspace sandboxing.','/vault/'),
  ('08 · Library','Premade agents','Ready-made starting agents for sales, support, finance, Shopify, marketing, analytics and engineering that adapt to your company&rsquo;s tools and policies.','/agents/'),
]
PLATFORM_FAQ=[
  ("How do multiple AI Teammates coordinate on Goals & Tasks without acting like chaotic swarms?","Each project holds shared Goals & Tasks on a Kanban board. Every Goal has an owner AI Teammate, collaborating teammates appear automatically from linked tasks, chat headers show a progress ring for active Goals, daily check-ins and linked Schedules/Watchers keep work moving, per-message spend/step caps prevent runaway loops, and outward drafts or risky actions wait for 1-click human Needs-you sign-off."),
  ("How is an AI Teammate different from sharing a CLAUDE.md file?","A static Markdown or CLAUDE.md file goes stale quickly, cannot hold scoped company credentials or take real action, cannot be reached by non-technical teammates in Slack or Linear, and never improves from incoming questions. An AI Teammate is a live 24/7 role inside your VPC with Space-scoped Vault tools, human Needs-you approvals on risky actions, and shared Memory, Skills, and Brain."),
  ("Do we have to replace Jira, Notion or Slack?","No. Your tools stay where they are. AI Teammates work inside them through MCP servers, Slack, WhatsApp (local Mac), Linear, Gmail/Google Workspace and a real browser (logged-in Chrome over CDP or headless)."),
  ("Is it only for engineering teams?","No. PMs, QA, Ops, GTM, Sales, support, finance, and engineering share the same company network. Everyone builds tools, pages, and workflows safely with shared company rules, Vault secrets, and 1-click Team Commands—while developers keep multi-repo worktrees, pull requests, terminals and their coding CLIs."),
  ("How can non-dev teams build and deploy safely without creating shadow IT?","In Team › Kit ('How this team builds & ships'), your company encodes rules once in TEAM_INSTRUCTIONS.md, shares approved MCP tools and Vault secrets so non-devs never handle raw cloud or CI keys, adds 1-click Team Commands for checking policies or shipping without git or YAML, and runs an always-on online Review & Deploy agent that deploys through your real CI/CD (Jenkins, GitHub Actions, Vercel, AWS, CRM) and sends Needs-you approval cards to leads before production."),
  ("Which AI tools and models does it support?","Claude Code, Codex, Cursor, Antigravity, Pi, Claude Cowork and our own agent with any model (OpenAI, Anthropic, Gemini, open or self-hosted models). Manage personal, company and Mac AI accounts in one place with /limits quota bars, one-click account switching, and cross-model /review."),
  ("Can one AI model review another model's plan or reply?","Yes. Run /review or click Review with… on any reply or Plan card. AgentWorks opens an isolated fork on a different connected model (for example Codex auditing Claude's plan or vice versa), returns selectable Must fix, Risk and Suggestion findings, and sends the ones you pick back to the chat in one click."),
  ("How do we prevent runaway turns and monitor parallel agents?","Set a per-message dollar or step limit (via the Mode menu or keyboard shortcut) so runaway loops pause automatically, and open the top-bar Agent Process Monitor (running · waiting) to see live step text, turn counts, cost, stuck-loop alerts and one-click Stop across every parallel agent."),
  ("Can I approve local Mac agents from my phone without a cloud sandbox?","Yes. Mobile Companion connects directly to your local Mac agents (and joined Team members' own Mac agents) with a cross-project Needs you inbox, Active runs, Chat, Changes diff view, recently finished turns and Web Push notifications."),
  ("How does AgentWorks handle security and data residency?","AgentWorks runs inside your own VPC or on-premise servers. Workspace boundaries are enforced at the operating-system level, secrets stay inside Vault across four scopes, online AI Teammates never use personal logins, and there is no analytics or tracking in the app. Full details are on our Vault & Security page."),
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
        <p class="kicker">Platform &middot; AI-Native Company &middot; Human + AI Teammates</p>
        <h1>From solo laptop agents <span class="dim">to 24/7 AI Teammates in one click.</span></h1>
        <p class="lede">Not unsupervised black-box bots, unowned swarms, or walled gardens &mdash; <strong>cross-provider Human + AI Teammates</strong>. People keep their personal agents (Claude Code, Codex, Cursor, ChatGPT, or any MCP client), plugged into three plain concepts inside your VPC: a <strong>Space</strong> for setup (files, Vault secrets, MCPs, skills, Brain), human-owned <strong>AI Teammates</strong> (with unified Mac &amp; Online isolated Asks), and shared <strong>Goals &amp; Tasks</strong> coordinated across multiple teammates with 1-click <code>Needs you</code> sign-off.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noreferrer">Try the demo</a>
          <a class="pd-text-link" href="{INSTALL}">Self-host in your VPC &rarr;</a>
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
            <h3>Unified Team Workspace &amp; AI Teammates</h3>
            <p>Shared skills, Vault tools, and Brain ready on join, deep context from shared agents, 1-click Run Online into 24/7 AI Teammates, and Catch me up digests.</p>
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
          <p class="kicker">Two Plain Concepts &middot; AI Teammates</p>
          <h2>Build once on your laptop. <span class="dim">Accelerate the whole company.</span></h2>
          <p>Turn the coding agents your people already use into durable company capability &mdash; without rebuilding setups in another cloud tool or interrupting experts on Slack.</p>
        </div>
        <div class="pd-gap-grid reveal">
          <div class="pd-gap-col">
            <div class="pd-gap-num">01</div>
            <h3>1-click Run Online (zero setup friction)</h3>
            <p>Move any local Claude Code, Codex, Cursor, Antigravity, or Pi agent onto your company server in one click. Files (GitHub or direct upload), skills, memory, Brain, dashboards, and schedules move automatically with a plain-English Identity Card.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">02</div>
            <h3>Collaborate (Pair) or Ask from anywhere</h3>
            <p>Share an AI Teammate with specific people, teams, or the whole company without exposing Space files or keys. Pair live in a clean chat-first view, or let teammates ask 24/7 from Web, Slack, Linear, or their own local coding CLI.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">03</div>
            <h3>Internal guardrails &amp; compounding know-how</h3>
            <p>AI Teammates run strictly on Space-scoped Vault credentials (never personal logins), pause on risky actions for <b>Needs-you</b> lead sign-off, and compound company knowledge across Memory, Skills, and Git-backed Brain.</p>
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
          <p class="kicker">Enterprise Governance, Security &amp; Logging</p>
          <h2>Secret management, MCP controls &amp; audit logs. <span class="dim">Inside your own VPC.</span></h2>
        </div>
        <div class="pd-sec-matrix reveal">
          <div class="pd-sec-cell">
            <div class="pd-sec-label">01 &middot; MCP Management</div>
            <h3>Central allow-lists &amp; tool review</h3>
            <p>Connect Jira, Notion, Google Workspace, Slack, GitHub, and internal MCP servers once. Access starts off by default per team or tool with input rules, and new or changed MCP tools wait for admin review.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">02 &middot; Secret Management (Vault)</div>
            <h3>4-scope Vault &amp; zero personal logins</h3>
            <p>Personal, Team, Project, and Company secrets stay isolated and inject at run time as <code>SECRET_&lt;NAME&gt;</code> env vars or server-side <code>$SECRET_NAME</code> browser typing. Online AI Teammates never run on personal Gmail or Slack logins. <a href="/vault/">Vault &amp; Security &rarr;</a></p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">03 &middot; Logging &amp; Spend Control</div>
            <h3>Full audit trail &amp; per-message caps</h3>
            <p>Every step, tool call, approval decision, and model cost is logged inside your own database. Cap runaway turns per message, switch accounts in one click with <code>/limits</code>, and run with no analytics or tracking in the app.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">04 &middot; Governance &amp; VPC Ownership</div>
            <h3>Human approvals, OS sandbox &amp; zero lock-in</h3>
            <p>Outward messages, payments, merges, and sensitive actions wait for human <strong>Needs-you</strong> sign-off by default. Linux Landlock and macOS <code>sandbox-exec</code> enforce OS boundaries inside your own VPC. <a href="/ai-teammates/#governance">Why governance matters &rarr;</a></p>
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
pages['platform/index.html']=head('How AgentWorks Works - 24/7 AI Teammates & Enterprise Self-Hosted Platform','Turn the coding agents your team already runs (Claude Code, Codex, Cursor, Antigravity, Pi) into 24/7 AI Teammates in one click inside your own VPC — with Space-scoped Vault guardrails, Needs-you approvals, live Pairing, and compounding Brain knowledge.','/platform/',og='agentworks-product-og.jpg',extra_ld=ld(faq_ld(PLATFORM_FAQ),BC('How it works','/platform/')))+header('platform')+platform_body+footer()
SITEMAP_EXTRA=globals().get('SITEMAP_EXTRA',[])+[('/platform/','2026-12-20')]
