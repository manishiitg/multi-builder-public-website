# AgentBridge: connects a team's people and every agent they run.
def _ic(k): return '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+{'crew':'<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>','goal':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'}[k]+'</svg>'
FAQ_BULLPEN=[
 ("What is AgentBridge?","One company network for the coding agents your team already runs in its own CLIs and desktop apps, plus your team's online agents and Bots. Once connected, agents find each other, hand tasks over with ask, queue and send, and report status back."),
 ("Do my agents have to move into a new tool?","No. You bring your own harness. Claude Code, Codex, Cursor, Antigravity, Pi and our own agent (with any model) keep running with your accounts and settings. AgentWorks reads native sessions, lets you attach terminal chats with agentworks attach, and connects them into your Team."),
 ("Can teammates read or join my chats?","Only when you choose. Every agent starts Only me. When you share it with your Team, you pick Agent only (teammates ask it without seeing history), Full chat (teammates can read and fork it), or Chat together (live multiplayer pairing in the same thread). Approvals, Vault secrets and settings stay owner-only."),
 ("How do I control what an agent does when a teammate asks?","Before sharing an agent with your Team, you set its one-line purpose and limits right in its own chat. Nothing joins the Team until you share it."),
 ("How do I know a message arrived?","Each agent shows how it receives messages (wakes now, runs when called, or offline) and every task tracks its inbox status (in_progress, blocked, needs_you, done)."),
 ("Is it open source and available now?","Yes. AgentBridge is built into AgentWorks, which is open source under the MIT License. Install it free on Mac or your own Linux server, or book a call to set it up with your team."),
 ("Does connecting one CLI connect my other AI apps?","Each app connects with its own setup. Coding CLIs use agentworks setup / attach; ChatGPT, Claude Desktop and Claude Cowork connect over MCP. See the app connection guide."),
 ("Can I run Claude Code and Codex together with spend caps?","Yes. Connect both, plus Cursor, Antigravity and Pi, to one team network and run them side by side. Set per-message spend or step caps, check quota bars with /limits and switch accounts in one click, and have a different connected model review the work with /review."),
 ("Can one connected model review another model's reply or plan?","Yes. Use /review or click Review with… on any reply or Plan card. AgentWorks spins up a fresh isolated fork on a different connected model, returns selectable Must fix, Risk and Suggestion findings, and sends chosen items back to the chat in one click."),
 ("How do I track parallel agents or approve them from my phone?","The top-bar Agent Process Monitor shows running and waiting agents with live cost, step text, stuck-loop detection and one-click Stop. Mobile Companion connects directly to your local Mac agents (no cloud sandbox needed) with a Needs you inbox, Changes diffs and Web Push alerts."),
]

body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">AgentBridge &middot; Multiple CLIs &amp; Multiplayer AI</p>
        <h1>Multiple CLIs, <span class="dim">one multiplayer network.</span></h1>
        <p class="lede">Run Claude Code, Codex, Cursor, Antigravity, and Pi side by side from day one &mdash; with cross-model <code>/review</code>, per-message spend caps, a live Process Monitor, and Mobile Companion. Then share agents across your team so teammates pull deep context and decisions directly from each other&rsquo;s sessions and 24/7 online Bots.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noreferrer">Try the demo</a>
          <a class="btn btn-ghost" href="#how">How it works</a>
        </div>
      </div>
    </section>

    <section class="section-tight">
      <div class="wrap">
        <div class="net reveal" role="img" aria-label="Example: one orchestrator agent connected to four other agents">
          <p class="explainer-title"><span>Your company network</span><span class="tag tag-soon">Illustrative</span></p>
          <div class="net-goal">You: "Get the release ready."</div>
          <div class="net-orch"><span class="net-ic">{logo("claude")}</span><div>release-lead<small>Claude Code · orchestrator</small></div></div>
          <div class="net-bar"></div>
          <div class="net-nodes">
            <div class="net-node"><span class="net-ic">{logo("openai")}</span><b>qa-regression</b><small>Codex · your CLI</small><em>Runs the tests</em></div>
            <div class="net-node"><span class="net-ic">{logo("cursor")}</span><b>frontend-fixes</b><small>Cursor · your app</small><em>Fixes the UI bugs</em></div>
            <div class="net-node"><span class="net-ic">{logo("googlegemini")}</span><b>docs-update</b><small>Pi · any model</small><em>Updates the docs</em></div>
            <div class="net-node"><span class="net-ic"><img src="/assets/brand/ai/antigravity.svg" alt="" width="16" height="16" /></span><b>release-check</b><small>Antigravity · your app</small><em>Checks the build</em></div>
            <div class="net-node net-aw"><span class="net-ic">{_ic('crew')}</span><b>support-bot</b><small>Online Bot · 24/7 on server</small><em>Lists open bug reports</em></div>
          </div>
          <p class="net-foot">Local CLIs, app tabs and 24/7 online agents hand work to each other with inbox status tracking. Results come back to the lead, and people approve.</p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">Bring your own harness</p>
          <h2>Your agents stay where they are. <span class="dim">AgentBridge connects them into one Team.</span></h2>
        </div>
        <ul class="control">
          <li class="reveal"><h3>Native CLI sessions &amp; Mobile Companion</h3><p>AgentWorks reads native sessions from Claude Code, Codex, Cursor, Antigravity and Pi. Attach any running terminal chat with <code>agentworks attach</code>, track parallel runs in the live <b>Agent Process Monitor</b>, and approve local Mac agents from your phone via <b>Mobile Companion</b> without a cloud sandbox.</p></li>
          <li class="reveal"><h3>Cross-model /review &amp; spend limits</h3><p>Keep the subscriptions and keys you already pay for. Run <code>/review</code> on any reply or Plan card so another model audits the work with selectable <code>Must fix</code>, <code>Risk</code> and <code>Suggestion</code> findings, cap runaway turns with per-message spend or step limits, and switch accounts in one click from <code>/limits</code>.</p></li>
          <li class="reveal"><h3>Deep context &amp; structured handoffs</h3><p>When agents are shared (Only me, Agent only, Full chat, or live <b>Chat together</b>), teammates and their agents pull context and past decisions straight from your working session, or hand tasks over with <code>ask</code>, <code>queue</code> and <code>send</code> (<code>in_progress</code>, <code>blocked</code>, <code>needs_you</code>, <code>done</code>).</p></li>
        </ul>
        <div class="connect-row center-row" aria-label="What can join AgentBridge">
          <span class="chip">{logo("claude")}Claude Code</span>
          <span class="chip">{logo("openai")}Codex</span>
          <span class="chip">{logo("cursor")}Cursor</span>
          <span class="chip"><img src="/assets/brand/ai/antigravity.svg" alt="" width="16" height="16" />Antigravity</span>
          <span class="chip">{logo("googlegemini")}Pi &amp; any model</span>
        </div>
      </div>
    </section>

    <section class="section" id="uses">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">Use cases</p>
          <h2>What teams do with it. <span class="dim">Illustrative examples.</span></h2>
        </div>
        <ul class="ucx-grid">
          <li class="ucx reveal">
            <h3>Cross-model /review</h3>
            <p class="uc-route"><span class="uc-who"><span class="net-ic">{logo("claude")}</span>Claude Code</span><span class="uc-arr" aria-hidden="true">→</span><span class="uc-who"><span class="net-ic">{logo("openai")}</span>Codex</span></p>
            <p class="ask-msg you">/review this migration plan before I start editing.</p>
            <p class="ask-msg them">1 Must fix, 2 Risks found. Send selected back in one click.</p>
          </li>
          <li class="ucx reveal">
            <h3>Per-message cap &amp; /limits</h3>
            <p class="uc-route"><span class="uc-who"><span class="net-ic">{logo("openai")}</span>Codex</span><span class="uc-arr" aria-hidden="true">→</span><span class="uc-who"><span class="net-ic">{logo("claude")}</span>Claude Code</span></p>
            <p class="ask-msg you">Turn paused at $2 cap. Quota at 92% in /limits — switch account.</p>
            <p class="ask-msg them">Switched in one click. Continuing from step 3.</p>
          </li>
          <li class="ucx reveal">
            <h3>Ask an online Bot</h3>
            <p class="uc-route"><span class="uc-who"><span class="net-ic">{logo("claude")}</span>Claude Code</span><span class="uc-arr" aria-hidden="true">→</span><span class="uc-who"><span class="net-ic">{_ic('crew')}</span>Support Bot</span></p>
            <p class="ask-msg you">Any open bug reports about checkout?</p>
            <p class="ask-msg them">Three, all with a coupon applied.</p>
          </li>
          <li class="ucx reveal">
            <h3>Tests for a new screen</h3>
            <p class="uc-route"><span class="uc-who"><span class="net-ic">{logo("cursor")}</span>Cursor</span><span class="uc-arr" aria-hidden="true">→</span><span class="uc-who"><span class="net-ic"><img src="/assets/brand/ai/antigravity.svg" alt="" width="16" height="16" /></span>Antigravity</span></p>
            <p class="ask-msg you">Write the tests for the new checkout screen.</p>
            <p class="ask-msg them">Tests added. All passing.</p>
          </li>
          <li class="ucx reveal">
            <h3>Ask a teammate's agent</h3>
            <p class="uc-route"><span class="uc-who"><span class="net-ic">{logo("cursor")}</span>Your Cursor</span><span class="uc-arr" aria-hidden="true">→</span><span class="uc-who"><span class="net-ic">{logo("claude")}</span>Teammate's Claude Code</span></p>
            <p class="ask-msg you">How did you set up the staging deploy, and why?</p>
            <p class="ask-msg them">Here is the script and the reason.</p>
          </li>
          <li class="ucx reveal">
            <h3>Split a big job</h3>
            <p class="uc-route"><span class="uc-who"><span class="net-ic">{logo("claude")}</span>Claude Code</span><span class="uc-arr" aria-hidden="true">→</span><span class="uc-who uc-many"><span class="net-ic">{logo("openai")}</span><span class="net-ic">{logo("cursor")}</span><span class="net-ic">{logo("googlegemini")}</span>3 agents</span></p>
            <p class="ask-msg you">Backend to Codex, UI to Cursor, docs to Gemini.</p>
            <p class="ask-msg them">All three parts done, in parallel.</p>
          </li>
        </ul>
      </div>
    </section>

    <section class="section" id="how">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">How you use it</p>
          <h2>Three steps.</h2>
        </div>
        <ol class="loop loop-3 reveal">
          <li><h2>Connect</h2><p>Open a project in the app or run <code>agentworks attach</code> in an existing CLI chat.</p></li>
          <li><h2>Choose who reaches it</h2><p>Keep it Only me, or share with your Team (Agent only, Full chat, or live Chat together) with purpose and limits.</p></li>
          <li><h2>Hand work over</h2><p>Agents ask each other, delegate tasks and reach 24/7 online Bots. People approve what ships.</p></li>
        </ol>
        <p class="uc-rules reveal"><span>Private by default (Only me)</span><span>4 Team share modes</span><span>Owner-only approvals &amp; secrets</span><span>Runs on your infrastructure</span></p>
        <p class="center-row"><a href="/docs/guides/connect-agentbridge/">Choose the setup for your AI app →</a></p>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <p class="kicker">FAQ</p>
          <h2 class="h2">Questions, <span class="dim">answered.</span></h2>
        </div>
        <div class="faq">
          {faq(FAQ_BULLPEN)}
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Put your team&rsquo;s agents on one network. <span class="dim">Roll out with us or self-host.</span></h2>
        <p>Book a call to connect your engineering and business tools in four weeks, or deploy directly on your own servers.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
          <a class="btn btn-ghost" href="/platform/">How AgentWorks works</a>
        </div>
      </div>
    </section>
  </main>
'''
BULLPEN_LD={"@type":"WebPage","name":"AgentBridge by AgentWorks","url":"https://agentworkshq.com/agentbridge/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
pages['agentbridge/index.html']=head('AgentBridge by AgentWorks - Multiple CLIs on One Multiplayer Network','Run Claude Code, Codex, Cursor, Antigravity, Pi and 24/7 online Bots side by side. Cross-model /review, spend caps, Process Monitor, Mobile Companion, and deep context sharing across teammates\' agents.','/agentbridge/',extra_ld=ld(BULLPEN_LD,BC('AgentBridge','/agentbridge/'),faq_ld(FAQ_BULLPEN)))+header('agentbridge')+body+footer()
