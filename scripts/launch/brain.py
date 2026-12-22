# /brain/: GitHub-backed Knowledge Bases (product: panel-data references/brain/SKILL.md, DECISIONS 2026-12-18 to 12-22).
# Illustrative repositories and notes only; no customer or own data.
FAQ_BRAIN=[
 ("What goes in Brain?","The written knowledge your team already keeps: decisions, runbooks, policies, architecture notes and how-tos. Brain reads the Markdown and text files (.md, .mdx and .txt) in the GitHub repositories you attach. Use any folder layout you like."),
 ("Who can read and change it?","Whoever GitHub says can. Repository permissions on GitHub are the only access list, and each person's own GitHub access is checked. There is no second set of roles to manage in AgentWorks."),
 ("Can I undo a change?","Yes. Brain is a normal GitHub repository, so every edit is a commit or pull request with an author, a review and a history you can revert."),
 ("Where is it stored, and is it backed up?","In your own GitHub repositories. AgentWorks keeps a local copy in sync so agents can read and search it quickly, on a Mac or on your server."),
 ("Which agents can use it?","Your team's agents in AgentWorks, and Claude Code and Codex chats connected to it. Attach a repository to one project, to a Team, or to the whole organization, and agents there pick it up. You can also keep a private one for yourself."),
 ("How do I share knowledge for Claude Code across my team?","Put the notes in a GitHub repository and attach it to your Team. Every teammate's agent, including connected Claude Code chats, then reads the same files, so you explain something once. Reusable skills are shared separately, as skills and plugins."),
 ("Does it search by meaning?","No. Search matches words and ranks results by section, so clear headings help. Agents also open and read the files directly, the way they read code."),
 ("Do agents write to it on their own?","They ask first. An agent can draft a note or a fix, show you the exact text and the repository, and save it as a commit or pull request once you agree."),
 ("Can I edit it by hand?","Yes. Edit on GitHub, in your editor or through a pull request, as you do today. The change reaches your agents on the next sync."),
]
brain_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">Brain &middot; Shared company knowledge</p>
        <h1>Share what your team knows <span class="dim">with every agent you choose.</span></h1>
        <p class="lede">Each agent starts from zero while company know-how sits in heads, chat threads and laptops. Brain connects your agents to knowledge you keep in your own GitHub repositories. Attach a repository once, and your team&rsquo;s agents read and search the same decisions, runbooks and policies.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{SIGNUP}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="#uses">See use cases</a>
        </div>
      </div>
    </section>

    <section class="section-tight">
      <div class="wrap">
        <div class="goal-pair">
          <div class="explainer reveal" aria-label="Example Brain repository">
            <p class="explainer-title"><span>Brain</span><span>example-co / engineering-notes</span></p>
            <div class="row"><div class="grow">runbooks / checkout-deploy.md<small>How we deploy and roll back checkout</small></div><span class="tag tag-goal">Runbook</span></div>
            <div class="row"><div class="grow">architecture / checkout.md<small>Services and how they connect</small></div><span class="tag">Notes</span></div>
            <div class="row"><div class="grow">decisions / production-database.md<small>Why production uses PostgreSQL</small></div><span class="tag">Decision</span></div>
            <div class="row"><div class="grow">README.md<small>What this repository covers</small></div><span class="tag">Map</span></div>
          </div>
          <div class="explainer ask-demo reveal" aria-label="Example: an agent reading Brain">
            <p class="explainer-title"><span>In Claude Code</span><span>Reading from Brain</span></p>
            <p class="ask-msg you">How do we roll back a bad checkout deploy?</p>
            <p class="ask-tool">Read <b>runbooks / checkout-deploy.md</b> from Brain</p>
            <p class="ask-msg them"><b>Roll back to the last tagged release,</b> then check the payment queue before reopening traffic. The steps are in the team's checkout runbook.</p>
          </div>
        </div>
        <p class="muted center-row">Illustrative example.</p>
      </div>
    </section>

{uc_section([
 uc_chat("Onboarding",("claude","New hire's Claude Code"),("brain","Brain"),"How do I run the app locally?","Clone, copy the sample env file, run make dev. Ask for VPN first.",via="Read <b>onboarding / local-setup.md</b>"),
 uc_chat("Support answers",("crew","Support agent"),("brain","Brain"),"Can this customer get a refund after 40 days?","No. The policy is 30 days. Offer store credit instead.",via="Read <b>policies / refunds.md</b>"),
 uc_chat("Security policy",("crew","Ops agent"),("brain","Brain"),"Which tools are approved for customer data?","CRM and Helpdesk through Vault only. No exports to personal drives.",via="Read <b>policies / data-handling.md</b>"),
 uc_chat("Save what you learn",("code","Your agent"),("brain","Brain"),"Add to Brain: staging needs the VPN.","Here is the note. Save it to engineering-notes as a pull request?",via="Drafted <b>onboarding / staging-access.md</b>"),
 uc_chat("Past decisions",("cursor","Cursor"),("brain","Brain"),"Why did we move off the old queue?","Retries were lost during deploys. Decided in March; the note links the pull request.",via="Read <b>decisions / job-queue.md</b>"),
 uc_chat("Keep it tidy",("user","You"),("brain","Brain"),"Check the runbooks for anything out of date.","Two are stale. I drafted the fixes in one pull request for you to review."),
], h2='Write it once.', dim='Every agent reads it. Illustrative examples.')}

    <section class="section" id="how">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">How it works</p>
          <h2>Your GitHub repositories. <span class="dim">Read by every agent.</span></h2>
        </div>
        <ol class="loop reveal">
          <li><h3>Pick a repository</h3><p>Use one you already have, or start a new private one. Any folder layout works.</p></li>
          <li><h3>Attach it</h3><p>To one project, a Team or the whole organization. GitHub permissions decide who can read it.</p></li>
          <li><h3>Agents read and search</h3><p>A synced local copy lets agents open files and find the right section fast.</p></li>
          <li><h3>Improve it in the open</h3><p>Edits are commits and pull requests, with authors, review and history on GitHub.</p></li>
        </ol>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <p class="kicker">FAQ</p>
          <h2 class="h2">Brain, <span class="dim">answered.</span></h2>
        </div>
        <div class="faq">
          {faq(FAQ_BRAIN)}
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Start with what everyone keeps asking. <span class="dim">Put it in Brain.</span></h2>
        <p>We set up Brain with your team: pick the first repository, add the notes people ask about most, and connect your agents.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{SIGNUP}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="/platform/">How it works</a>
        </div>
      </div>
    </section>
  </main>
'''
BRAIN_LD={"@type":"WebPage","name":"AgentWorks Brain","url":"https://agentworkshq.com/brain/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
pages['brain/index.html']=head('AgentWorks Brain - Shared Company Knowledge for Every AI Agent','Brain connects your AI agents to the decisions, runbooks and policies in your own GitHub repositories. Attach once; every agent on the team reads the same knowledge.','/brain/',og='agentworks-product-og.jpg',extra_ld=ld(BRAIN_LD,BC('Brain','/brain/'),faq_ld(FAQ_BRAIN)))+header('brain')+brain_body+footer()
