# /about/: what we believe first, then the company facts: who runs it, where, and how to reach it.
about_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>People and AI agents, <span class="dim">working as one company.</span></h1>
        <p class="lede">AI made individuals faster. The work between them did not change: it still waits for the next team, the right person and the missing detail. AgentWorks exists to change how a whole company works, not only one person at a keyboard.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="/platform/">See how it works</a>
          <a class="btn btn-ghost" href="{CAL}">Book a call</a>
        </div>
      </div>
    </section>

    <section class="join is-first">
      <div class="wrap">
        <h2 class="hd">What we believe</h2>
        <ol>
          <li><h3>Agents belong to the company</h3><p>What one person teaches an agent should help everyone, and stay when that person leaves.</p></li>
          <li><h3>People decide</h3><p>Agents do the work and bring the facts. Taste, judgement and the final yes stay with people.</p></li>
          <li><h3>Everyone keeps their tools</h3><p>Claude Code, Codex or just Slack: people should work together without all using the same AI.</p></li>
          <li><h3>Your data stays yours</h3><p>Agents, instructions and records run on your own servers, in files you can read and take with you.</p></li>
        </ol>
      </div>
    </section>

    <section class="plain">
      <div class="wrap">
        <h2 class="hd">The company</h2>
        <dl class="facts">
          <div><dt>Founder</dt><dd>Manish Prakash, on <a href="https://in.linkedin.com/in/manishiitg" target="_blank" rel="noreferrer">LinkedIn</a> and <a href="https://x.com/manish_iitg" target="_blank" rel="noreferrer">X</a></dd></div>
          <div><dt>Contact</dt><dd><a href="mailto:manish@agentworkshq.com">manish@agentworkshq.com</a></dd></div>
          <div><dt>Legal name</dt><dd>XTECH, a partnership firm in India, founded in December 2025</dd></div>
        </dl>
      </div>
    </section>

{cta()}  </main>
'''
ABOUT_LD={"@type":"AboutPage","name":"About AgentWorks","url":"https://agentworkshq.com/about/","isPartOf":{"@id":"https://agentworkshq.com/#website"},"about":{"@id":"https://agentworkshq.com/#organization"}}
pages['about/index.html']=head('About AgentWorks - People and AI Agents, Working as One Company','Why AgentWorks exists: AI made individuals faster, not companies. What we believe, who is behind it and how to reach us.','/about/',extra_ld=ld(ABOUT_LD,BC('About','/about/')))+header()+about_body+footer()
