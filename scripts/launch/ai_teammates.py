# /ai-teammates/: why we build agents around people. The problem, six principles, and what stays under control.
# Original AgentWorks narrative; no competitor names, no retired terms, no inline styles.

MF_FAQ=[
  ("What is an AI-native company?","A company where AI does routine work for everyone, not only for the person at the keyboard. Agents run whole pieces of work day and night, and people make the decisions."),
  ("Why aren't shared CLAUDE.md files or chat seats enough?","A file can only be read, and it goes out of date. Chat seats help one person at a time. Neither runs at night, uses company tools safely or answers a colleague in Slack."),
  ("Do people have to stop using Claude Code, Codex or other AI apps?","No. They keep the AI they use today. It can ask your company's agents and hand work to them, from the same window."),
  ("How are your agents different from an autonomous bot?","Each one has an owner in your company, a goal and a list of things it must ask about first. You can watch it, stop it and see what it did."),
  ("Who builds them?","Your own people, in the AI tool they already use. Someone who knows the work teaches the agent, puts it online and stays its owner."),
]

PRINCIPLES=[
  ('Build where you work, run it online','An expert teaches the agent on their own laptop. One click moves it to your server, where it no longer depends on that laptop.'),
  ('Bring your own agent','People keep Claude Code, Codex, Cursor or ChatGPT. AgentWorks connects them, so changing the tool or the model never means starting again.'),
  ('One goal, clear owners','Several agents can work on the same goal. Each goal has one agent that looks after it and one person who answers for it.'),
  ('Don&rsquo;t interrupt the expert','Colleagues ask the agent, not the person. The expert sees a short summary afterwards.'),
  ('People decide','You choose the steps that wait for a person, such as a refund, a discount or a release. The agent asks and waits.'),
  ('Learn in the open','A correction is saved and used next time. You can see every change and undo it.'),
]
_principles=chr(10).join(f'          <li><h3>{i+1}. {t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(PRINCIPLES))

ai_teammates_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>Your people use AI. <span class="dim">Your company still doesn&rsquo;t.</span></h1>
        <p class="lede">Each person got faster. The work between them did not. AgentWorks gives you AI agents that belong to the company: each one runs one piece of work, day and night, and a person is responsible for it.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{INSTALL}">Install AgentWorks</a>
          <a class="btn btn-ghost" href="{CAL}">Book a call</a>
          <a class="pd-text-link" href="#principles">See the six principles</a>
        </div>
      </div>
    </section>

    <section class="join is-first" id="why">
      <div class="wrap">
        <h2 class="hd">Why buying AI seats is not enough</h2>
        <ol class="is-four">
          <li><h3>It stays on one laptop</h3><p>What one person teaches their AI helps nobody else, and it stops when the laptop closes.</p></li>
          <li><h3>Experts answer all day</h3><p>Colleagues still ask the same person, because only that person&rsquo;s AI knows how the work is done.</p></li>
          <li><h3>Handoffs lose the reasons</h3><p>A short summary goes into Slack. The next person starts again without the details.</p></li>
          <li><h3>Nobody can check it</h3><p>Personal logins and pasted keys leave no record of what an agent did, or who allowed it.</p></li>
        </ol>
      </div>
    </section>

    <section class="join" id="principles">
      <div class="wrap">
        <h2 class="hd">Six principles behind it</h2>
        <ol class="is-three">
{_principles}
        </ol>
      </div>
    </section>

    <section class="plain" id="governance">
      <div class="wrap">
        <h2 class="hd">What you can always answer</h2>
        <dl class="facts">
          <div><dt>Which agent did it?</dt><dd>Every run is recorded, with its steps and tool calls.</dd></div>
          <div><dt>Who asked, who approved?</dt><dd>Both names are kept with the run.</dd></div>
          <div><dt>What could it use?</dt><dd>Only the tools and keys it was given. The people who ask it never see the values. <a href="/vault/">Read about Vault</a></dd></div>
          <div><dt>What did it cost?</dt><dd>Cost is shown by person and project.</dd></div>
          <div><dt>Where is the data?</dt><dd>On your own server. There is no analytics or tracking in the app.</dd></div>
        </dl>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div><h2 class="h2">Questions</h2></div>
        <div class="faq">
          {faq(MF_FAQ)}
        </div>
      </div>
    </section>

{cta()}  </main>
'''

_MF_ART={
  "@type":"Article",
  "headline":"Why AgentWorks: AI agents that belong to your company",
  "description":"Why AI seats speed up people but not companies, six principles for building agents around people, and what stays under control.",
  "datePublished":"2026-12-20",
  "dateModified":"2026-12-27",
  "url":"https://agentworkshq.com/ai-teammates/",
  "author":{"@id":"https://agentworkshq.com/#organization"},
  "publisher":{"@id":"https://agentworkshq.com/#organization"},
  "isPartOf":{"@id":"https://agentworkshq.com/#website"}
}
pages['ai-teammates/index.html']=head(
  'Why AgentWorks - AI Agents That Belong to Your Company',
  'Buying AI seats speeds up people, not the company. Six principles for agents that run whole pieces of work, with a person responsible for each one.',
  '/ai-teammates/',
  og='agentworks-home-og.jpg',
  extra_ld=ld(_MF_ART,BC('Why AgentWorks','/ai-teammates/'),faq_ld(MF_FAQ))
)+header('ai-teammates')+ai_teammates_body+footer()
SITEMAP_EXTRA=globals().get('SITEMAP_EXTRA',[])+[('/ai-teammates/','2026-12-27')]
