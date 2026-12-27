# /pricing/ "Get started": install, one goal, online, shared. The address stays because it is linked from elsewhere. No amounts are published.
FAQ_PRICING=[
 FAQ_COST,
 FAQ_NEED,
 ("Which goal should we start with?","One that several teams work on, with a result you can count and one person who owns it."),
 ("Does everyone need to use the same AI tool?","No. One person can use Claude Code, another Codex, and a third just Slack or the web. They all work with the same agents."),
 FAQ_CARE,
 ("Do we have to change our tools?","No. Slack, Gmail, Google Docs, Sheets, Jira, Notion and your other tools stay where they are. The agents work inside them through connected tools and a real browser."),
 ("Can we add more goals later?","Yes. The next agent uses the same server, connected tools and company knowledge, so it is faster to set up."),
]

body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>Start with one goal. <span class="dim">Then share the agent with everyone.</span></h1>
        <p class="lede">Build an agent in the coding CLI you already use, put it on your own server and let the whole company work with it.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{INSTALL}">Install AgentWorks</a>
          <a class="btn btn-ghost" href="{CAL}">Book a call</a>
        </div>
      </div>
    </section>

{start_section()}
    <section class="join">
      <div class="wrap">
        <h2 class="hd">How to choose the first goal</h2>
        <ol class="is-three">
          <li><h3>It crosses teams</h3><p>Work that keeps waiting for somebody in another team has the most to gain.</p></li>
          <li><h3>You can count the result</h3><p>Days until a customer is live, services moved, hours until a fix. One number is enough.</p></li>
          <li><h3>One person owns it</h3><p>They teach the agent the exceptions, check the first results and own it afterwards.</p></li>
        </ol>
      </div>
    </section>

    <section class="plain">
      <div class="wrap">
        <h2 class="hd">What stays with your company</h2>
        <dl class="facts">
          <div><dt>The servers</dt><dd>The agents and their data stay on machines you control.</dd></div>
          <div><dt>The decisions</dt><dd>You choose which steps wait for a person. The agent asks and waits.</dd></div>
          <div><dt>The know-how</dt><dd>Skills, instructions and lessons are ordinary files on your server. Your team can read and change them.</dd></div>
          <div><dt>The record</dt><dd>Steps, tool calls, approvals and cost, by person and project. <a href="/vault/">Read the security details</a></dd></div>
        </dl>
      </div>
    </section>

    <section class="join" id="need">
      <div class="wrap">
        <h2 class="hd">What you need</h2>
        <ol class="is-three">
          <li><h3>A Mac to build on</h3><p>The app is for the people who build agents. It runs on Apple Silicon and Intel.</p></li>
          <li><h3>A server to run on</h3><p>One command on Ubuntu or Debian Linux, in your own cloud or office. Agents run there day and night.</p></li>
          <li><h3>The AI you already pay for</h3><p>Claude Code, Codex and other coding CLIs keep working as they do today.</p></li>
        </ol>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal"><h2 class="h2">Questions</h2></div>
        <div class="faq">
          {faq(FAQ_PRICING)}
        </div>
      </div>
    </section>

{cta()}  </main>
'''
PRICE_LD={"@type":"WebPage","name":"Get started with AgentWorks","url":"https://agentworkshq.com/pricing/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
BC=lambda name,path: {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"AgentWorks","item":"https://agentworkshq.com/"},{"@type":"ListItem","position":2,"name":name,"item":"https://agentworkshq.com"+path}]}
pages['pricing/index.html']=head('Get Started - One Goal, Then the Whole Company | AgentWorks','Install AgentWorks, give an agent one goal, put it on your own server and share it with your team. Works with Claude Code, Codex and other coding CLIs.','/pricing/',og='agentworks-pricing-og.jpg',extra_ld=ld(PRICE_LD,BC('Get started','/pricing/'),SOFT,faq_ld(FAQ_PRICING)))+header('pricing')+body+footer()
