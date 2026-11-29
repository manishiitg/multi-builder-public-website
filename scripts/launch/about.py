# /about/: who is behind AgentWorks. Facts only: the operating company, where it is, when it started, how to reach it.
about_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">About AgentWorks</p>
        <h1>Built by XTECH. <span class="dim">Engineering company-wide AI infrastructure.</span></h1>
        <p class="lede">Companies already pay for AI across engineering and business teams, yet handoffs still move by hand and working setups stay locked on individual laptops. We build AgentWorks so every team&rsquo;s AI agents operate on one governed company network inside your own infrastructure.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="/platform/">Explore the platform</a>
          <a class="pd-text-link" href="{GH}" target="_blank" rel="noreferrer">Inspect on GitHub (MIT) &rarr;</a>
        </div>
      </div>
    </section>

    <section class="pd-section pd-section-alt">
      <div class="wrap">
        <div class="pd-sec-head reveal">
          <p class="kicker">Company Profile</p>
          <h2>Direct engineering ownership. <span class="dim">Built for long-term company deployment.</span></h2>
        </div>
        <div class="pd-sec-matrix reveal">
          <div class="pd-sec-cell">
            <div class="pd-sec-label">01 &middot; Operating Company</div>
            <h3>XTECH (India)</h3>
            <p>AgentWorks is built and operated by <b>XTECH</b>, a partnership firm in India founded in December 2025. XTECH leads core platform engineering and done-with-you enterprise rollouts.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">02 &middot; Leadership</div>
            <h3>Founded by Manish Prakash</h3>
            <p>Led directly by founder Manish Prakash alongside the product engineering team. Connect on <a href="https://in.linkedin.com/in/manishiitg" target="_blank" rel="noreferrer">LinkedIn</a> or <a href="https://x.com/manish_iitg" target="_blank" rel="noreferrer">X</a>.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">03 &middot; How We Partner</div>
            <h3>Four-week team rollouts &amp; self-hosting</h3>
            <p>We deploy AgentWorks inside your servers with your first team in four weeks and hand over a system your company owns &mdash; or your team can self-host directly under the MIT License. <a href="/pricing/">See how we work</a>.</p>
          </div>
          <div class="pd-sec-cell">
            <div class="pd-sec-label">04 &middot; Contact &amp; Source</div>
            <h3>Talk directly with engineering</h3>
            <p>Reach us at <a href="mailto:manish@agentworkshq.com">manish@agentworkshq.com</a>, <a href="{CAL}" target="_blank" rel="noreferrer">book a 30-minute architecture call</a>, or inspect the full source at <a href="{GH}" target="_blank" rel="noreferrer">github.com/manishiitg/agentworks</a>.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Bring your team and their AI agents <span class="dim">onto one network.</span></h2>
        <p>Book a 30-minute call to scope your first team rollout, or deploy directly on your own servers.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="/pricing/">How we work</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
        </div>
      </div>
    </section>
  </main>
'''
ABOUT_LD={"@type":"AboutPage","name":"About AgentWorks","url":"https://agentworkshq.com/about/","isPartOf":{"@id":"https://agentworkshq.com/#website"},"about":{"@id":"https://agentworkshq.com/#organization"}}
pages['about/index.html']=head('About AgentWorks - Built by XTECH, India','AgentWorks is built by XTECH in India to connect engineering and business AI agents on one governed company network inside your own infrastructure.','/about/',extra_ld=ld(ABOUT_LD,BC('About','/about/')))+header()+about_body+footer()
