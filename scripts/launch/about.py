# /about/: who is behind AgentWorks. Facts only: the operating company, where it is, when it started, how to reach it.
about_body=f'''  <main id="main">
    <section class="page-hero">
      <div class="wrap">
        <p class="kicker">About</p>
        <h1>AgentWorks is built by XTECH. <span class="dim">A small team in India.</span></h1>
        <p class="lede">AI in companies is scattered&mdash;everyone has their own chat, and work between people still moves by hand. We build AgentWorks so everyone&rsquo;s AI agents work on one company network: any AI tool or model, OS-sandboxed, zero app telemetry, and open source under the MIT License.</p>
        <div class="hero-actions">
          <a class="btn btn-amber" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{GH}" target="_blank" rel="noreferrer">See the code on GitHub</a>
        </div>
      </div>
    </section>

    <section class="section-tight">
      <div class="wrap">
        <ul class="control">
          <li class="reveal"><h3>Company</h3><p>AgentWorks is a product of <b>XTECH</b>, a partnership firm in India, founded in December 2025. XTECH operates agentworkshq.com and leads AgentWorks development and company rollouts.</p></li>
          <li class="reveal"><h3>Founder</h3><p>Founded and run by Manish Prakash. You can find him on <a href="https://in.linkedin.com/in/manishiitg" target="_blank" rel="noreferrer">LinkedIn</a> and <a href="https://x.com/manish_iitg" target="_blank" rel="noreferrer">X</a>.</p></li>
          <li class="reveal"><h3>What we build</h3><p>An MIT open-source company network for everyone&rsquo;s AI agents&mdash;bridging engineering&rsquo;s coding agents with product, QA, ops and business teams. <a href="/platform/">See how it works</a>.</p></li>
          <li class="reveal"><h3>How we work with companies</h3><p>Self-host free on Mac or your own Linux server, or work with us for a four-week rollout with your first team on your servers. <a href="/pricing/">See how we work</a>.</p></li>
          <li class="reveal"><h3>Open source (MIT)</h3><p>The full source code is open under the MIT License at <a href="{GH}" target="_blank" rel="noreferrer">github.com/manishiitg/agentworks</a>. Use it, change it, self-host it and build on it, for any purpose.</p></li>
          <li class="reveal"><h3>Contact</h3><p>Email <a href="mailto:manish@agentworkshq.com">manish@agentworkshq.com</a> or <a href="{CAL}" target="_blank" rel="noreferrer">book a 30-minute call</a>.</p></li>
        </ul>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Bring your team&rsquo;s AI agents onto one network. <span class="dim">Start free or set it up with us.</span></h2>
        <p>Install under the MIT License in one command, or book a short call to scope your first team.</p>
        <div class="cta-actions">
          <a class="btn btn-amber" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
          <a class="btn btn-ghost" href="/pricing/">How we work</a>
        </div>
      </div>
    </section>
  </main>
'''
ABOUT_LD={"@type":"AboutPage","name":"About AgentWorks","url":"https://agentworkshq.com/about/","isPartOf":{"@id":"https://agentworkshq.com/#website"},"about":{"@id":"https://agentworkshq.com/#organization"}}
pages['about/index.html']=head('About AgentWorks - Built by XTECH, India','AgentWorks is an MIT open-source company network for AI agents, built by XTECH in India (founded December 2025). Self-host free or roll out with your team on your own servers.','/about/',extra_ld=ld(ABOUT_LD,BC('About','/about/')))+header()+about_body+footer()
