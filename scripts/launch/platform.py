# /platform/: how AgentWorks works, on one page. The product overview.
# Goals, Flows, LLM Gateway, Crews and Studio pages are retired and redirect here.
PLATFORM_PARTS=[
  ('Online agents','Each has a job, an owner and a place on your server. It keeps its files, skills, memory and schedules.',None),
  ('Ask or Collaborate','People you choose can ask an agent and get answers, without seeing the owner&rsquo;s chat. Or they join the same chat and work in it together.',None),
  ('Goals and tasks','Give a result to an agent, with a number or a finish line. It splits the work into tasks, checks progress every day and asks when it is stuck.',None),
  ('Schedules and Watchers','Work starts at a set time, or when something happens: a Slack message, an email, a pull request.',None),
  ('Workflows and dashboards','Steps that never change run as a saved Python workflow. Results go on a page you share by link.',None),
  ('Memory, skills and Brain','A correction is saved and used next time. Company knowledge stays in your own GitHub repositories.','/brain/'),
  ('Your own AI tools','Claude Code, Codex, Cursor, Antigravity and Pi work side by side, on the plans you already pay for. One model can review another&rsquo;s work.','/agentbridge/'),
  ('Vault','Keys, tool access and records in one place. People who ask an agent never see the values.','/vault/'),
]
PLATFORM_FAQ=[
  ("Is the platform only for engineering teams?","No. Sales, support, finance and operations ask agents from Slack or the web. The people who build agents work in the app or in their own coding tool."),
  ("How is an online agent different from sharing a CLAUDE.md file?","A file can only be read. An online agent runs day and night, uses the tools it is given, answers in Slack, asks before the steps you choose and remembers corrections."),
  ("Do we have to replace Jira, Notion or Slack?","No. Your tools stay where they are. Agents work inside them through connected tools and a real browser."),
  ("Which AI tools and models does it support?","Claude Code, Codex, Cursor, Antigravity, Pi, Claude Cowork and our own agent with any model (OpenAI, Anthropic, Gemini, open or self-hosted models)."),
  ("Can one AI model review another model's work?","Yes. Use /review on any reply or plan. A different connected model reads it and lists what must be fixed, what is a risk and what is a suggestion. You choose which ones to send back."),
  ("How do we control what agents spend?","Set a limit per message in an AgentWorks chat and a long turn pauses by itself: dollars or steps on API billing, steps on a subscription plan. You can see quota and switch accounts with /limits."),
  ("Can I approve work from my phone?","Yes. Open AgentWorks on your phone to see what needs you, read the changes and answer. It works with agents on your Mac and on your server."),
  ("Can an agent send something or merge code on its own?","You decide. Gmail replies start as drafts for you to send, and Slack replies are drafted for approval unless you switch that chat to automatic. An agent can make a pull request ready, and then it stops for a person to merge."),
  ("Where does it run?","On your own Ubuntu or Debian Linux server, in your cloud or your office, installed with one command. The Mac app is for the people who build agents. There is no analytics or tracking in the app."),
]
def _parts(items):
    return '\n'.join(f'          <div><dt>{t}</dt><dd>{d}{f" <a href={chr(34)}{h}{chr(34)}>Read more</a>" if h else ""}</dd></div>' for t,d,h in items)
platform_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>From an agent on one laptop <span class="dim">to one the whole company uses.</span></h1>
        <p class="lede">Your team builds an agent in Claude Code, Codex or another coding CLI. AgentWorks runs it on your own server and lets everyone else work with it.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{INSTALL}">Install AgentWorks</a>
          <a class="btn btn-ghost" href="{CAL}">Book a call</a>
        </div>
      </div>
    </section>

    <section class="join is-first" id="how">
      <div class="wrap">
        <h2 class="hd">How an agent gets there</h2>
        <ol>
          <li><h3>Teach it</h3><p>An expert builds the agent on their own laptop, in the tool they already use.</p></li>
          <li><h3>Put it online</h3><p>One click on Run Online moves it to your server, with its files, skills, memory and schedules.</p></li>
          <li><h3>Share it</h3><p>People ask it from the web, Slack or their own coding tool. The expert&rsquo;s chat stays private.</p></li>
          <li><h3>Keep it learning</h3><p>Corrections are saved as they happen. Once a week you review what to keep.</p></li>
        </ol>
      </div>
    </section>

    <section class="join" id="walkthroughs">
      <div class="wrap">
        <h2 class="hd">See it work</h2>
        <p class="lede">28 seconds in a software project: switch coding tools, let another model review the plan, comment on the changes and open the preview.</p>
        <div class="pd-video-frame">
          <video controls playsinline preload="metadata" width="1920" height="1080" poster="/assets/video/agentworks-dev-walkthrough-poster.jpg?v=hf2" aria-label="AgentWorks walkthrough video">
            <source src="/assets/video/agentworks-dev-walkthrough.mp4?v=hf3" type="video/mp4">
          </video>
        </div>
      </div>
    </section>

    <section class="plain" id="parts">
      <div class="wrap">
        <h2 class="hd">What is in it</h2>
        <dl class="facts">
{_parts(PLATFORM_PARTS)}
        </dl>
      </div>
    </section>

    <section class="join" id="build-and-ship">
      <div class="wrap">
        <h2 class="hd">Safe for people who don&rsquo;t code</h2>
        <ol class="is-three">
          <li><h3>Rules written once</h3><p>Company rules live in one file, <code>TEAM_INSTRUCTIONS.md</code>. Every agent in the Team reads it.</p></li>
          <li><h3>No keys passed around</h3><p>Agents use approved tools and keys from Vault. Nobody handles a cloud password.</p></li>
          <li><h3>A person before going live</h3><p>An agent can deploy through the pipeline you already have, and ask a lead first.</p></li>
        </ol>
      </div>
    </section>

    <section class="plain" id="readiness">
      <div class="wrap">
        <h2 class="hd">For your security team</h2>
        <dl class="facts">
          <div><dt>Company tools</dt><dd>When an admin connects a company tool, nobody can use it until the admin gives a team access. Tools a person imports on their own Mac work in that project right away.</dd></div>
          <div><dt>Secrets</dt><dd>Keys are kept as Personal, Team, Project or Company. A shared agent can use what its owner connected, without showing the values.</dd></div>
          <div><dt>Folders</dt><dd>On your Linux server, each agent is limited to the folders its project is given.</dd></div>
          <div><dt>Records</dt><dd>Steps, tool calls, approvals and cost are logged in your own database. <a href="/vault/">Read the security details</a></dd></div>
        </dl>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div><h2 class="h2">Questions</h2></div>
        <div class="faq">
          {faq(PLATFORM_FAQ)}
        </div>
      </div>
    </section>

{cta()}  </main>
'''
pages['platform/index.html']=head('How AgentWorks Works - Self-Hosted Platform for AI Agents','Teach an agent on your laptop, move it to your own server in one click and let the whole company ask it. With approvals, Vault for keys, and the AI tools you already use.','/platform/',og='agentworks-product-og.jpg',extra_ld=ld(SOFT,faq_ld(PLATFORM_FAQ),BC('How it works','/platform/')))+header('platform')+platform_body+footer()
SITEMAP_EXTRA=globals().get('SITEMAP_EXTRA',[])+[('/platform/','2026-12-27')]
