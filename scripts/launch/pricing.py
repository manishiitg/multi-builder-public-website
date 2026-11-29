# /pricing/ "How we work": unified page covering free MIT self-hosting + done-with-you company rollout.
# No published price numbers; fits both product-led teams and companies wanting implementation & ongoing support.
FAQ_PRICING=[
 ("Is AgentWorks really free to self-host?","Yes. AgentWorks is open source under the MIT License. You can install the Mac app or set up your own Linux server with one command and run it for free—no per-seat software fee and no license gate."),
 ("What do you charge for?","Done-with-you implementation and rollout on your servers: assessing where work moves by hand and where AI spend goes, setting up your first team in four weeks, connecting your systems, training your people, and optional ongoing run-and-improve support as you expand team by team. Scope and fees are fixed and agreed on a call."),
 ("What does the four-week setup include?","We pick one team and one piece of work they pass around by hand. We install AgentWorks on your servers, connect the tools that work touches in the Team kit and Vault, add company knowledge to Brain, and build the agents with the people who do the work. At the end your team runs it."),
 ("How does AgentWorks keep AI spend under control?","Three ways: people keep the AI plans they already pay for instead of buying new per-seat AI tools, routine agents run on cheaper models while judgment tasks use stronger ones, and shared skills and context mean nobody pays to explain the same work twice. We never mark up model costs."),
 ("Do we have to change our tools?","No. Jira, Notion, Google Docs and Sheets, Slack, WhatsApp and your CRM or ERP stay where they are. Agents work inside them through MCP servers and a real browser."),
 ("What happens after the first team?","Add the next team when the first one works—on your own, or with us. Every next team reuses the same Team kit, Brain and Vault, so each rollout starts faster."),
]

body=f'''  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="kicker">How we work</p>
        <h1>Self-host free today. <span class="dim">Or roll it out with us.</span></h1>
        <p class="lede">AgentWorks is open source under the MIT License. Install it yourself on Mac or your own Linux server in one command&mdash;or have us set it up with your first team on your servers in four weeks, connect your tools and hand it over for your team to run.</p>
        <div class="hero-actions">
          <a class="btn btn-amber" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host (MIT)</a>
        </div>
      </div>
    </section>

    <section class="section-tight" id="options">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">Two ways to start</p>
          <h2>Same open-source platform. <span class="dim">Pick how fast you want to move.</span></h2>
        </div>
        <ul class="control two">
          <li class="reveal">
            <h3>Self-host free (MIT)</h3>
            <p>Download the Mac app (Apple Silicon or Intel) or run the one-command Linux server installer on your own VM. Connect the AI plans your team already pays for, share agents across your Team, and run 24/7 online agents and Bots at your own pace.</p>
            <p><a href="{INSTALL}">Install in one command &rarr;</a></p>
          </li>
          <li class="reveal">
            <h3>Done-with-you company rollout</h3>
            <p>We implement AgentWorks across your company on your servers, starting with one team in four weeks. Fixed scope, no hourly billing: we connect your systems, build the agents with your people, keep AI spend under control, and expand team by team (with optional ongoing run-and-improve support).</p>
            <p><a href="{CAL}" target="_blank" rel="noreferrer">Book a 30-minute call &rarr;</a></p>
          </li>
        </ul>
      </div>
    </section>

    <section class="section" id="onboarding">
      <div class="wrap">
        <div class="section-head center reveal">
          <p class="kicker">Done-with-you rollout</p>
          <h2>One team first. <span class="dim">Then expand team by team.</span></h2>
        </div>
        <ol class="pilot">
          <li class="reveal"><small>Step 1 &middot; Assess</small><h3>Pick the work &amp; check AI spend</h3><p>On a short call (or a focused one-week assessment), we pick the team and the piece of work moving by hand, map the tools it touches, and spot where AI spend is leaking. We tell you honestly if it&rsquo;s a fit.</p></li>
          <li class="reveal"><small>Step 2 &middot; Four weeks</small><h3>Set up one team on your servers</h3><p>We deploy AgentWorks on your infrastructure, connect your tools in the Team kit and Vault, add shared knowledge to Brain, and build the agents with the people who do the work.</p></li>
          <li class="reveal"><small>Step 3 &middot; Run &amp; expand</small><h3>Your team owns it</h3><p>Your team runs it day to day&mdash;asking agents, handing work off and running scheduled workflows. Add the next team yourselves on the same setup, or keep us on an ongoing run-and-improve retainer.</p></li>
        </ol>
        <p class="tpl-more center-row"><a class="btn btn-amber" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">What you keep</p>
          <h2>A working company system. <span class="dim">Not a pile of one-off scripts.</span></h2>
        </div>
        <ul class="control">
          <li class="reveal"><h3>Built on the MIT platform</h3><p>Everything runs on open-source AgentWorks on your servers&mdash;shared agents, live Chat together, 24/7 Bots, Workflows, Brain and Vault. <a href="/platform/">How it works</a>.</p></li>
          <li class="reveal"><h3>Your tools connected once</h3><p>Jira, Notion, Google Docs, Slack, WhatsApp and any internal MCP server connected in the Team kit and reused by every team that joins.</p></li>
          <li class="reveal"><h3>Any AI tool, lower AI spend</h3><p>Keep existing subscriptions, run routine jobs on cheaper models, and share skills so teams stop paying to re-explain the same work.</p></li>
          <li class="reveal"><h3>OS-sandboxed &amp; zero telemetry</h3><p>FolderGuard OS sandboxing limits every agent to granted folders and keys. No tracking SDKs; nothing phones home to us.</p></li>
          <li class="reveal"><h3>People stay in charge</h3><p>Outward emails, messages, payments and pull-request merges wait for a person unless you allow them. Every run and cost is recorded.</p></li>
          <li class="reveal"><h3>Your team owns it</h3><p>We hand it over with your people trained on it and full MIT source code, so the next team or workflow never waits on us.</p></li>
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <p class="kicker">FAQ</p>
          <h2 class="h2">Questions, answered.</h2>
          <p class="muted">Still unsure? <a href="{CAL}" target="_blank" rel="noreferrer">Book 30 minutes with us.</a></p>
        </div>
        <div class="faq">
          {faq(FAQ_PRICING)}
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <div>
          <h2>Start free on your own servers, <span class="dim">or set up your first team with us.</span></h2>
          <p>Install under the MIT License in one command, or book 30 minutes to talk through your first team.</p>
          <div class="cta-actions">
            <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
            <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
          </div>
        </div>
      </div>
    </section>
  </main>
'''
PRICE_LD={"@type":"WebPage","name":"How we work with AgentWorks","url":"https://agentworkshq.com/pricing/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
BC=lambda name,path: {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"AgentWorks","item":"https://agentworkshq.com/"},{"@type":"ListItem","position":2,"name":name,"item":"https://agentworkshq.com"+path}]}
pages['pricing/index.html']=head('How We Work - Self-Host Free (MIT) or Roll Out With Your Team | AgentWorks','AgentWorks is MIT open source: self-host free on Mac or Linux in one command, or work with us for a four-week rollout with your first team on your servers.','/pricing/',og='agentworks-pricing-og.jpg',extra_ld=ld(PRICE_LD,BC('How we work','/pricing/'),SOFT,faq_ld(FAQ_PRICING)))+header('pricing')+body+footer()
