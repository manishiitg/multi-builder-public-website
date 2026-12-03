# /pricing/ "How we work": unified page covering done-with-you company rollout + MIT self-hosting.
# No published price numbers; fits both enterprise rollouts and teams evaluating internally first.
FAQ_PRICING=[
 ("What does the four-week team rollout include?","We pick one team and one workflow that currently moves by hand. We deploy AgentWorks on your servers, connect the tools that work touches in the Team kit and Vault, add shared knowledge to Brain, and build the agents alongside your people. At the end your team owns and runs it."),
 ("What do you charge for?","Done-with-you implementation and rollout on your servers: assessing where work moves by hand and where AI spend goes, setting up your first team in four weeks, connecting your systems, training your people, and optional ongoing run-and-improve support as you expand team by team. Scope and fees are fixed and agreed on a call."),
 ("Can our team self-host AgentWorks for free?","Yes. AgentWorks is open source under the MIT License. Your team can install the Mac app or set up a company Linux server in one command with no per-seat software fee and no license gate."),
 ("How does AgentWorks keep AI spend under control?","Three ways: people keep the AI plans they already pay for instead of buying new per-seat AI suites, routine agents run on lower-cost models while judgment tasks use stronger ones, and shared skills and context mean nobody pays to explain the same work twice. We never mark up model costs."),
 ("Do we have to change our tools?","No. Jira, Notion, Google Docs and Sheets, Slack, WhatsApp and your CRM or ERP stay where they are. Agents work inside them through MCP servers and a real browser."),
 ("What happens after the first team?","Add the next department when the first one works—on your own, or with us. Every next team reuses the same Team kit, Brain and Vault, so each rollout starts faster."),
]

body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">How we work</p>
        <h1>Roll out with our team. <span class="dim">Or self-host on your servers.</span></h1>
        <p class="lede">Move from single-player AI tools to multiplayer work across every CLI and team. Start with a four-week done-with-you rollout inside your own infrastructure&mdash;or have your engineering team self-host the MIT open-source platform directly on macOS or Linux.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noreferrer">Try the demo</a>
          <a class="pd-text-link" href="{INSTALL}">Download &amp; self-host &rarr;</a>
        </div>
      </div>
    </section>

    <section class="pd-section pd-section-alt" id="options">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Two ways to start</p>
          <h2>Same company platform. <span class="dim">Pick how fast you want to move.</span></h2>
        </div>
        <div class="pd-work-grid reveal">
          <div class="pd-work-card is-primary">
            <div>
              <div class="pd-work-eyebrow">Recommended for Companies</div>
              <h3>Done-with-you 4-week team rollout</h3>
              <p>Fixed scope, no hourly billing. We work alongside your engineering and ops leads to deploy AgentWorks on your servers, connect your real tools, and hand over a production network your company owns.</p>
              <ul class="pd-phase-list">
                <li><b>STEP 01</b><span>Assess team handoffs, security boundaries, Vault scopes, and current AI spend across tools.</span></li>
                <li><b>WEEKS 02&ndash;04</b><span>Deploy inside your infrastructure, connect Slack, Jira, GitHub and Workspace, and go live with your first team.</span></li>
                <li><b>EXPAND</b><span>Roll out department by department at your pace, with optional ongoing engineering support.</span></li>
              </ul>
            </div>
            <div>
              <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a 30-minute call</a>
            </div>
          </div>

          <div class="pd-work-card">
            <div>
              <div class="pd-work-eyebrow is-muted">Self-Hosted Deployment</div>
              <h3>Deploy directly on your own servers</h3>
              <p>Prefer to evaluate internally first? Install the desktop app on macOS or stand up a company Linux server directly from our open-source repository, with unlimited teammates.</p>
              <div class="pd-kv-list pd-kv-top">
                <div class="pd-kv-row"><b>Desktop evaluation</b><span>macOS (Apple Silicon &amp; Intel)</span></div>
                <div class="pd-kv-row"><b>Company server</b><span>Ubuntu / Debian Linux in your VPC</span></div>
                <div class="pd-kv-row"><b>Licensing</b><span>MIT License &middot; zero seat fees</span></div>
              </div>
            </div>
            <div class="pd-work-actions">
              <a class="btn btn-ghost" href="{INSTALL}">Download &amp; install guide</a>
              <a class="pd-text-link" href="{GH}" target="_blank" rel="noreferrer">View on GitHub &rarr;</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="pd-section" id="what-you-keep">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">What your company keeps</p>
          <h2>A working company system. <span class="dim">Not a pile of one-off scripts.</span></h2>
        </div>
        <div class="pd-sec-matrix reveal">
          <div class="pd-sec-cell">
            <div class="pd-sec-label">01 &middot; Unified Team Workspace</div>
            <h3>Skills, tools &amp; shared context ready on join</h3>
            <p>Each team gets one unified workspace where relevant skills, Jira, Notion, Google Workspace, Slack, WhatsApp, GitHub and internal MCP servers are already shared in Team kit &mdash; while shared agents and Brain let teammates pull real context and past decisions without starting from zero.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">02 &middot; Multiple CLIs &amp; Spend Discipline</div>
            <h3>Every coding CLI, controlled budget</h3>
            <p>Keep existing Claude Code, Codex, Cursor, Antigravity, and Pi subscriptions, cap runaway turns per message, assign lower-cost models to routine work, and track usage across every team.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">03 &middot; Governance</div>
            <h3>People stay in charge of key actions</h3>
            <p>Outward emails, messages, payments and pull-request merges wait for human approval by default. Every run, tool call and model cost is recorded. <a href="/vault/">Security &amp; Vault &rarr;</a></p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">04 &middot; Full Ownership</div>
            <h3>Your servers, your team, zero lock-in</h3>
            <p>Everything runs inside your own infrastructure with full MIT source auditability and your team trained to expand to the next department without waiting on us.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <p class="kicker">FAQ</p>
          <h2 class="h2">Questions, <span class="dim">answered.</span></h2>
          <p class="muted">Still unsure? <a href="{CAL}" target="_blank" rel="noreferrer">Book 30 minutes with us.</a></p>
        </div>
        <div class="faq">
          {faq(FAQ_PRICING)}
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Launch your first team in four weeks, <span class="dim">or deploy directly on your servers.</span></h2>
        <p>Book 30 minutes to scope your first team, or install the open-source platform directly.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
        </div>
      </div>
    </section>
  </main>
'''
PRICE_LD={"@type":"WebPage","name":"How we work with AgentWorks","url":"https://agentworkshq.com/pricing/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
BC=lambda name,path: {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"AgentWorks","item":"https://agentworkshq.com/"},{"@type":"ListItem","position":2,"name":name,"item":"https://agentworkshq.com"+path}]}
pages['pricing/index.html']=head('How We Work - Self-Host Free (MIT) or Roll Out With Your Team | AgentWorks','Start with a four-week done-with-you team rollout inside your own infrastructure, or self-host the MIT open-source AgentWorks platform on macOS or Linux.','/pricing/',og='agentworks-pricing-og.jpg',extra_ld=ld(PRICE_LD,BC('How we work','/pricing/'),SOFT,faq_ld(FAQ_PRICING)))+header('pricing')+body+footer()
