# /ai-teammates/: Problem manifesto & principles for building an AI-native company with 24/7 AI Teammates.
# Original AgentWorks narrative; no competitor names, no retired terms, no inline styles.

MF_FAQ=[
  ("What is an AI-native company?","A company that moves past buying solo AI chat seats and builds 24/7 AI Teammates that own repeatable work across departments, run inside company governance and Vault guardrails, and improve every week from real usage."),
  ("Why aren't shared CLAUDE.md files or chat seats enough?","Static Markdown files go stale quickly, cannot hold scoped company credentials or execute real actions, cannot be reached by PMs or support in Slack or Linear, and never improve from incoming questions. Shared chat plans still leave sessions siloed on individual laptops."),
  ("Do developers have to stop using their personal Claude Code, Codex, Cursor, or other AI apps?","No. AgentWorks is cross-provider by design (Bring Your Own Agent). Engineers keep their personal Claude Code, Codex, Cursor, Antigravity, or Pi — even directly in their own terminal via agentworks attach — while business teams can connect from Slack, Linear, ChatGPT, Claude, or any MCP client. Every personal agent plugs into the same company AI Teammates, Vault, and Brain."),
  ("How is a Human + AI Teammate different from an autonomous bot or agent swarm?","Unowned autonomous bots and chaotic agent swarms run without a clear owner, burn tokens blindly, drift silently, and create unacceptable production risk. Every AgentWorks AI Teammate has human owners and collaborators steering it, coordinates with sibling teammates on shared Goals & Tasks with progress rings and daily check-ins, answers isolated Ask threads on Mac and Online, pauses for 1-click Needs-you sign-off before risky actions or held drafts, and only changes Skills or Brain with 1-click human approval."),
  ("How does a team of multiple AI Teammates work toward shared Goals?","Each project can hold multiple shared Goals & Tasks with a Linear-style Kanban board. Every Goal has an owner AI Teammate, collaborating teammates appear automatically on linked tasks, chat headers show a live progress ring when an agent owns or contributes to active Goals, daily check-ins and linked Schedules/Watchers keep momentum moving, and humans approve held drafts or steer anytime via Ask AI."),
  ("How do governance, secret management, MCP management, and logging work together?","Every online AI Teammate runs inside your VPC using Space-scoped 4-scope Vault secrets (never personal Gmail or Slack logins), off-by-default MCP tool grants with admin review on new tools, 1-click Needs-you approvals on risky actions, and full audit logging of requester, approver, tools used, and model cost."),
]

ai_teammates_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">Why Human + AI Teammates &middot; Building an AI-Native Company</p>
        <h1>Your people use AI. <span class="dim">Your company still doesn&rsquo;t.</span></h1>
        <p class="lede">Most companies bought AI seats and expected company-wide acceleration &mdash; or tested autonomous bots nobody trusted near production. Know-how stayed trapped on solo laptops, experts became human Slack routers, and security teams got zero governance over what agents touch.</p>

        <div class="mf-def">
          <p class="mf-def-k">Plain Definition</p>
          <p>An <strong>AI-native company</strong> doesn&rsquo;t lock people into a walled-garden bot or unleash unowned agent swarms. People keep their <strong>personal agents</strong> (Claude Code, Codex, Cursor, ChatGPT, or any MCP client) and pair them with coordinated teams of <strong>Human + AI Teammates</strong> &mdash; governed 24/7 roles driving shared <strong>Goals &amp; Tasks</strong> inside your own VPC, with 1-click human sign-off on risky actions.</p>
        </div>

        <nav class="mf-toc" aria-label="On this page">
          <a href="#why">01 &middot; 4 Reasons Solo AI Stalls</a>
          <a href="#misconceptions">02 &middot; 3 Misconceptions</a>
          <a href="#principles">03 &middot; 6 Principles</a>
          <a href="#governance">04 &middot; Governance, Secrets, MCP &amp; Logging</a>
          <a href="#start">05 &middot; Start With AgentWorks</a>
        </nav>
      </div>
    </section>

    <section class="pd-section pd-section-alt" id="why">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">01 &middot; The Problem</p>
          <h2>Four reasons solo AI seats <span class="dim">don&rsquo;t accelerate a company.</span></h2>
          <p>Individual productivity rose, yet work between teams still moves at manual handoff speed.</p>
        </div>

        <div class="mf-stack">
          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Reason 01 &middot; Siloed Work</span>
              <h3>People got faster; the company didn&rsquo;t</h3>
              <p>Every other tool went collaborative &mdash; email to Slack, local files to shared docs, static mocks to live canvases. AI pulled teams backward into private, single-player chat tabs.</p>
              <p>Whatever an engineer, analyst, or ops lead figures out stays locked in one browser or terminal session by default, and stops the moment their laptop closes.</p>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Today &middot; Single-Player AI</span><span class="mf-pill is-warn">4 closed rooms</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow is-bad"><span>DevOps Laptop &middot; Claude Code</span><small>Offline at 6 PM</small></div>
                <div class="mf-drow is-bad"><span>Backend Laptop &middot; Codex CLI</span><small>Private history</small></div>
                <div class="mf-drow is-bad"><span>PM Browser &middot; Chat tab</span><small>Zero repo context</small></div>
                <div class="mf-drow is-bad"><span>Ops Laptop &middot; Local scripts</span><small>No audit log</small></div>
              </div>
              <div class="mf-diag-foot">Result: 4 AI subscriptions, zero shared company capability.</div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Reason 02 &middot; Human Bottlenecks</span>
              <h3>Your best experts became human routers</h3>
              <p>A senior engineer or DevOps lead spends weeks teaching their local agent how deployments, billing rules, and edge cases really work. Nobody else can tap into it.</p>
              <p>So every question from QA, support, product, or leadership still lands in that person&rsquo;s Slack DMs &mdash; turning high-leverage builders into full-time message relays.</p>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Slack DM Queue &middot; Senior Engineer</span><span class="mf-pill is-warn">Deep work broken</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow is-bad"><span>Support: &ldquo;Why did EU tax fail on #882?&rdquo;</span><small>Pinged Alex</small></div>
                <div class="mf-drow is-bad"><span>QA: &ldquo;Can you restart staging?&rdquo;</span><small>Pinged Alex</small></div>
                <div class="mf-drow is-bad"><span>PM: &ldquo;Did PR #418 change coupon rules?&rdquo;</span><small>Pinged Alex</small></div>
              </div>
              <div class="mf-diag-foot">Alex&rsquo;s local agent already knows all three answers.</div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Reason 03 &middot; Context Tax</span>
              <h3>Every handoff pays a context tax</h3>
              <p>One person works with Claude Code on a fix, pastes a summary into Slack, a teammate pastes that into Codex, and someone else updates Jira by hand. Every copy-paste strips away the reasoning, edge cases, and past decisions.</p>
              <p>Next week, a new teammate hits the exact same issue and pays to figure it out from scratch.</p>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Manual Relay Chain</span><span class="mf-pill is-warn">Context lost each hop</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow"><span>1. Alice&rsquo;s Claude Code finds root cause</span><small>Full context</small></div>
                <div class="mf-drow"><span>2. Pasted 3-line summary into Slack</span><small>Edge cases dropped</small></div>
                <div class="mf-drow is-bad"><span>3. Bob pastes into Codex &amp; re-debugs</span><small>2 hrs wasted</small></div>
              </div>
              <div class="mf-diag-foot">Repeatable work stays stuck in people&rsquo;s heads instead of compounding.</div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Reason 04 &middot; Unmanaged Access</span>
              <h3>Real actions require org-wide security, secrets &amp; MCP governance</h3>
              <p>AI moved from answering questions to touching production systems: GitHub, AWS, billing, CRM, Slack, and internal databases. Letting unmanaged laptop agents hold personal logins and pasted <code>.env</code> tokens creates shadow IT and accidental leaks.</p>
              <p>Security teams cannot approve company-wide AI without centralized <strong>secret management</strong>, <strong>MCP management</strong>, <strong>approval gates</strong>, and <strong>audit logging</strong>.</p>
            </div>
            <div class="mf-diag is-dark">
              <div class="mf-diag-head"><span>Unmanaged Laptop vs Governed VPC</span><span class="mf-pill is-warn">Security gap</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow is-bad"><span>Personal Gmail / Slack logins + local .env keys</span><small>Unscoped access</small></div>
                <div class="mf-drow is-bad"><span>Any MCP server installed per laptop</span><small>No review</small></div>
                <div class="mf-drow is-good"><span>4-scope Vault + admin-approved MCPs + full log</span><small>Governed</small></div>
              </div>
              <div class="mf-diag-foot">Governance is what unlocks real company-wide AI adoption.</div>
            </div>
          </article>
        </div>
      </div>
    </section>

    <section class="pd-section" id="misconceptions">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">02 &middot; Common Misconceptions</p>
          <h2>Why the obvious workarounds <span class="dim">fall short in real companies.</span></h2>
        </div>

        <div class="pd-gap-grid reveal">
          <div class="pd-gap-col">
            <div class="pd-gap-num">01</div>
            <h3>&ldquo;Can&rsquo;t we just share a CLAUDE.md file?&rdquo;</h3>
            <p>Static Markdown docs go stale the week they&rsquo;re written. They cannot hold scoped company credentials, cannot execute approved actions, cannot be asked by PMs or support in Slack, and never learn from real questions.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">02</div>
            <h3>&ldquo;Isn&rsquo;t our enterprise chat plan enough?&rdquo;</h3>
            <p>Team chat seats only share billing and prompt templates. Context stays trapped in private threads, there is no 24/7 operational role, no centralized MCP or Vault governance, and no cross-CLI control.</p>
          </div>
          <div class="pd-gap-col">
            <div class="pd-gap-num">03</div>
            <h3>&ldquo;Why not unleash autonomous bots or swarms?&rdquo;</h3>
            <p>Unowned black-box bots and chaotic swarms burn tokens without clear owners, drift silently, fail enterprise security review, and force builders off their local setups. Real leverage comes from <strong>coordinated teams of Human + AI Teammates</strong> &mdash; owned by experts, driving shared <strong>Goals &amp; Tasks</strong>, interruptible live, and gated by 1-click sign-off before risky actions.</p>
          </div>
        </div>

        <div class="mf-table-wrap reveal">
          <table class="mf-table">
            <thead>
              <tr>
                <th>Capability</th>
                <th>Solo AI Chat Seats</th>
                <th>Unowned Bots / Swarms</th>
                <th class="is-aw">Human + AI Teammates</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>Human ownership &amp; control</td>
                <td>Private per laptop</td>
                <td>No clear owner; black-box drift</td>
                <td class="is-aw">Owned &amp; shared by experts; steer or interrupt live</td>
              </tr>
              <tr>
                <td>Multi-agent &amp; shared Goals</td>
                <td>One prompt at a time; zero tracking</td>
                <td>Chaotic token burn; unowned outcomes</td>
                <td class="is-aw">Coordinated teammates on shared Goals &amp; Tasks with progress rings &amp; daily check-ins</td>
              </tr>
              <tr>
                <td>Usable by the whole team</td>
                <td>Trapped in private tabs</td>
                <td>High setup friction; ignored by teams</td>
                <td class="is-aw">Isolated Ask threads (Mac &amp; Online) via Web, Slack, Linear, or CLI</td>
              </tr>
              <tr>
                <td>Secret &amp; MCP management</td>
                <td>Local keys &amp; personal logins</td>
                <td>Broad tokens or unmanaged connectors</td>
                <td class="is-aw">4-scope Vault + admin-governed MCPs</td>
              </tr>
              <tr>
                <td>Real company actions</td>
                <td>Manual copy-paste or risky shell</td>
                <td>Unreviewed changes in production</td>
                <td class="is-aw">Held drafts &amp; 1-click Needs-you sign-off before risky actions</td>
              </tr>
              <tr>
                <td>Logging &amp; learning</td>
                <td>Fragmented; repeats mistakes</td>
                <td>Opaque runs; unsupervised drift</td>
                <td class="is-aw">Full run &amp; cost log; auto-saved Memory + weekly 1-click Review &amp; tidy for Skills &amp; Brain</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="pd-section pd-section-alt" id="principles">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">03 &middot; Six Principles</p>
          <h2>How AI-native companies <span class="dim">actually run with Human + AI Teammates.</span></h2>
          <p>Six practical rules designed for cross-provider interoperability, zero migration friction, and real enterprise trust.</p>
        </div>

        <div class="mf-stack">
          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Principle 01</span>
              <h3>Build local, run online in one click</h3>
              <p>Never ask people to rebuild working setups from scratch. Keep the coding CLIs they already love on their Mac, then turn any working agent into a 24/7 AI Teammate inside your VPC in one click.</p>
              <ul class="mf-pts">
                <li>Files (GitHub or direct upload), skills, memory, Knowledge Bases, dashboards, and schedules travel automatically.</li>
                <li>First share generates a plain-English Identity Card and hides internal sub-agent complexity.</li>
              </ul>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Zero Migration Friction</span><span class="mf-pill is-ok">1-Click Run Online</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow"><span>Local Mac Agent (Claude / Codex / Cursor)</span><small>Space setup</small></div>
                <div class="mf-drow is-mid"><span>Run Online &rarr; auto-writes online rules</span><small>Zero wizards</small></div>
                <div class="mf-drow is-good"><span>24/7 DevOps AI Teammate on your VPC</span><small>Identity Card live</small></div>
              </div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Principle 02 &middot; Cross-Provider Philosophy</span>
              <h3>Bring your own agent &mdash; never a walled garden</h3>
              <p>People shouldn&rsquo;t have to abandon their personal Claude Code, Codex, Cursor, ChatGPT, or favorite MCP client to join the company network. AgentWorks is the <strong>cross-provider integration layer</strong> underneath &mdash; connecting every person&rsquo;s personal agent into shared company AI Teammates, Vault, and Brain.</p>
              <ul class="mf-pts">
                <li>Keep using personal terminal sessions via <code>agentworks attach</code> or connect any MCP client directly.</li>
                <li>Hand work across providers (for example, your local Claude Code asking a teammate&rsquo;s Codex agent or running cross-model <code>/review</code>) with zero vendor lock-in when new models arrive.</li>
              </ul>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Cross-Provider Open Network</span><span class="mf-pill is-info">Bring Your Own Agent</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow is-good"><span>Your terminal &middot; Personal Claude Code</span><small>agentworks attach</small></div>
                <div class="mf-drow is-mid"><span>Teammate IDE &middot; Codex, Cursor, Pi, Antigravity</span><small>Handoff &amp; /review</small></div>
                <div class="mf-drow is-good"><span>PM &amp; Ops &middot; Slack, ChatGPT &amp; MCP clients</span><small>Ask 24/7 Teammates</small></div>
              </div>
              <div class="mf-diag-foot">Swap models or personal agents anytime &mdash; company rules, Vault, and Brain stay intact.</div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Principle 03 &middot; Multi-Agent Goals</span>
              <h3>Coordinated teams &mdash; not human routers or chaotic swarms</h3>
              <p>A person shouldn&rsquo;t be pinged on Slack for an answer an AI Teammate already knows &mdash; and companies shouldn&rsquo;t unleash unowned swarms without shared accountability. Multiple specialized AI Teammates hold shared <strong>Goals &amp; Tasks</strong> together, message each other directly, and run parallel work with spend caps.</p>
              <ul class="mf-pts">
                <li>Each Goal has an owner AI Teammate, a live progress ring in the chat header, daily check-ins, linked Schedules &amp; Watchers, and a shared Kanban board.</li>
                <li>Non-technical teams ask from Web, Slack, or Linear; engineers ask directly from their personal coding CLI.</li>
              </ul>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Shared Goals &amp; Multi-Agent Team</span><span class="mf-pill is-info">Coordinated</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow is-good"><span>Goal: Cut checkout p95 &lt; 250ms &middot; Ring 72%</span><small>Daily check-in</small></div>
                <div class="mf-drow is-mid"><span>DevOps Teammate &harr; QA Teammate &harr; GTM</span><small>Agent-to-agent</small></div>
                <div class="mf-drow is-good"><span>Slack / Linear / Codex CLI &rarr; Ask anytime</span><small>No Slack router</small></div>
              </div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Principle 04</span>
              <h3>Protect deep work across Mac &amp; Online</h3>
              <p>One unified Ask &amp; Collaborate model works identically for 24/7 online AI Teammates and agents on a person&rsquo;s Mac: <strong>Collaborate</strong> live as shared owners (stop, approve, queue, steer), and <strong>Ask</strong> in isolated threads that never block or pollute Main Chat.</p>
              <ul class="mf-pts">
                <li>While you&rsquo;re working, Asks show as a quiet 1-line count; after a break, you get a clean Q&amp;A catch-up.</li>
                <li>Space files, Vault secrets, MCP configs, and other agents stay isolated from callers and collaborators.</li>
              </ul>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Unified Mac &amp; Online Model</span><span class="mf-pill is-info">Collaborate vs Ask</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow is-mid"><span><strong>Collaborate</strong> &middot; Shared-owner controls</span><small>Steer &amp; approve</small></div>
                <div class="mf-drow is-good"><span><strong>Isolated Ask</strong> &middot; Mac &amp; Online threads</span><small>1-line count</small></div>
                <div class="mf-drow"><span>Space files, Vault &amp; other agents</span><small>Isolated</small></div>
              </div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Principle 05</span>
              <h3>Human + AI &mdash; never autonomous black boxes</h3>
              <p>Companies shouldn&rsquo;t choose between runaway autonomous bots with raw credentials and useless chat toys. Every AI Teammate has human owners, runs strictly on Space-scoped Vault credentials and approved MCPs, holds outward drafts for review, and can be watched or interrupted live at any moment.</p>
              <ul class="mf-pts">
                <li>Company rules in <code>TEAM_INSTRUCTIONS.md</code> guide every agent automatically.</li>
                <li>Safe questions answer 24/7; risky deploys, merges, refunds, or outward sends pause for 1-click <strong>Needs-you</strong> human sign-off.</li>
              </ul>
            </div>
            <div class="mf-diag is-dark">
              <div class="mf-diag-head"><span>Human + AI &middot; Needs-You Sign-Off</span><span class="mf-pill is-ok">Human-owned</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow"><span>Action: Restart staging checkout service</span><small>Space Vault</small></div>
                <div class="mf-drow is-mid"><span>Requested by: Maya (QA) via Slack</span><small>Paused for human</small></div>
                <div class="mf-drow is-good"><span>Approved by: Alex (DevOps Lead)</span><small>Logged &amp; ran</small></div>
              </div>
            </div>
          </article>

          <article class="mf-row reveal">
            <div>
              <span class="mf-num">Principle 06</span>
              <h3>Human-curated learning that compounds</h3>
              <p>AI Teammates never silently rewrite company procedures on their own. Durable facts save straight to agent <strong>Memory</strong> with a 1-line note, while updates to shared <strong>Skills</strong> and Git-backed <strong>Brain</strong> wait for 1-click human approval.</p>
              <ul class="mf-pts">
                <li>Weekly <strong>Review &amp; tidy</strong> notices batch lessons from real Asks and Goal runs into one clean <code>Approve all / Pick / Skip</code> card.</li>
                <li>Each week, your Human + AI Teammates hit more Goals with fewer escalations and zero silent drift.</li>
              </ul>
            </div>
            <div class="mf-diag">
              <div class="mf-diag-head"><span>Unified Memory &amp; Weekly Review</span><span class="mf-pill is-ok">Zero silent drift</span></div>
              <div class="mf-diag-rows">
                <div class="mf-drow"><span>Short facts &amp; pointers</span><small>Auto-saved &rarr; Memory</small></div>
                <div class="mf-drow is-mid"><span>Repeatable runbooks &amp; procedures</span><small>1-click &rarr; Skills</small></div>
                <div class="mf-drow is-good"><span>Weekly Review &amp; tidy from Asks</span><small>Approve all / Pick / Skip</small></div>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>

    <section class="pd-section" id="governance">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">04 &middot; Enterprise Non-Negotiables</p>
          <h2>Governance, security, secrets, MCPs &amp; logging &mdash; <span class="dim">built in from day one.</span></h2>
          <p>Enterprise AI fails security review when governance is bolted on later. Every deployment must answer five questions a year from now: <strong>which AI Teammate ran, who asked, who approved, what secrets and MCP tools it touched, and what it cost.</strong></p>
        </div>

        <div class="mf-audit-banner reveal">
          <div class="mf-diag-head"><span>Sample Enterprise Audit Record &middot; Retained Inside Your VPC</span><span class="mf-pill is-ok">Verified &amp; Logged</span></div>
          <div class="mf-audit-grid">
            <div class="mf-audit-cell"><span>AI Teammate &amp; Runtime</span><b>DevOps Teammate &middot; VPC Linux Sandbox</b></div>
            <div class="mf-audit-cell"><span>Requester &amp; Approver</span><b>Requested: Maya (QA) &middot; Approved: Alex</b></div>
            <div class="mf-audit-cell"><span>Vault Secrets Used</span><b>AWS_STAGING (injected at runtime; 0 leaked)</b></div>
            <div class="mf-audit-cell"><span>MCP Tools Checked</span><b>github.create_deploy (allowed) &middot; prod_db (blocked)</b></div>
            <div class="mf-audit-cell"><span>Execution Log</span><b>14 steps &middot; full diff &amp; tool-call transcript saved</b></div>
            <div class="mf-audit-cell"><span>Spend Attribution</span><b>$0.19 &middot; Engineering / Checkout Space</b></div>
          </div>
        </div>

        <div class="pd-sec-matrix reveal">
          <div class="pd-sec-cell">
            <div class="pd-sec-label">01 &middot; Governance &amp; Approvals</div>
            <h3>Company rules &amp; human sign-off</h3>
            <p>Encode compliance, security, and deploy rules once in <code>TEAM_INSTRUCTIONS.md</code>. Outward messages, payments, PR merges, and sensitive actions pause for human <strong>Needs-you</strong> sign-off by default, with clear per-person and per-team access scopes.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">02 &middot; Secret Management (Vault)</div>
            <h3>4-scope Vault &mdash; zero raw keys</h3>
            <p>Separate <strong>Personal, Team, Project, and Company</strong> vaults with strict admin isolation. Selected keys inject at run time as <code>SECRET_&lt;NAME&gt;</code> env vars or via server-side <code>$SECRET_NAME</code> browser typing &mdash; never pasted into prompts, files, or logs, and online AI Teammates never use personal logins. <a href="/vault/">Explore Vault &rarr;</a></p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">03 &middot; MCP Management</div>
            <h3>Central allow-lists &amp; tool review</h3>
            <p>Connect remote MCP servers once or import Mac setups in one click. Tool access starts <strong>off by default</strong>, scoped per team, server, or individual tool with input rules &mdash; and any newly added or changed MCP tool is held for admin review before agents can call it.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">04 &middot; Audit Logging &amp; Spend Control</div>
            <h3>Full run logs &amp; cost attribution</h3>
            <p>Every step, tool call, approval decision, and model cost is logged inside your own database by person, project, provider, and AI Teammate. Per-message spend and step caps stop runaway loops, and there is no analytics or tracking sent out of the app.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">05 &middot; OS-Level Sandboxing</div>
            <h3>Clear execution boundaries per OS</h3>
            <p>On Linux VPC servers, Landlock and namespaces limit each agent strictly to granted project folders. On macOS, <code>sandbox-exec</code> protects AgentWorks&rsquo; own data folders and blocks app scripting (<code>open</code>, <code>osascript</code>, Apple Events) while keeping local builds fast.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">06 &middot; Provider-Agnostic &amp; VPC-Owned</div>
            <h3>Any CLI, any model &mdash; zero lock-in</h3>
            <p>Run Claude Code, Codex, Cursor, Antigravity, Pi, or any model provider side by side using the subscriptions you already pay for. Every AI Teammate, workflow, and Git-backed Brain stays 100% inside your own VPC.</p>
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
          {faq(MF_FAQ)}
        </div>
      </div>
    </section>

    <section class="cta" id="start">
      <div class="wrap">
        <h2>This is why we built AgentWorks. <span class="dim">Build an AI-native company inside your VPC.</span></h2>
        <p>Book a 30-minute architecture call for a four-week rollout with your first department, or explore how the platform works.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="/platform/">How AgentWorks works</a>
          <a class="btn btn-ghost" href="/vault/">Vault, MCP &amp; Security</a>
        </div>
      </div>
    </section>
  </main>
'''

_MF_ART={
  "@type":"Article",
  "headline":"Why AI Teammates: Building an AI-Native Company",
  "description":"Why solo AI seats and unsupervised autonomous bots stall company acceleration, three common misconceptions, six principles for cross-provider Human + AI Teammates, and non-negotiable enterprise governance, secret management, MCP management, and audit logging.",
  "datePublished":"2026-12-20",
  "dateModified":"2026-12-20",
  "url":"https://agentworkshq.com/ai-teammates/",
  "author":{"@id":"https://agentworkshq.com/#organization"},
  "publisher":{"@id":"https://agentworkshq.com/#organization"},
  "isPartOf":{"@id":"https://agentworkshq.com/#website"}
}
pages['ai-teammates/index.html']=head(
  'Why AI Teammates - Building an AI-Native Company | AgentWorks',
  'Why solo AI seats and runaway bots stall company-wide adoption, six principles for cross-provider Human + AI Teammates, and built-in enterprise governance, secret management, MCP management, and audit logging inside your own VPC.',
  '/ai-teammates/',
  og='agentworks-home-og.jpg',
  extra_ld=ld(_MF_ART,BC('Why AI Teammates','/ai-teammates/'),faq_ld(MF_FAQ))
)+header('ai-teammates')+ai_teammates_body+footer()
SITEMAP_EXTRA=globals().get('SITEMAP_EXTRA',[])+[('/ai-teammates/','2026-12-20')]
