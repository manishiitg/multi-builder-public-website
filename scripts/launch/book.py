# /book/: every "Book a call" button on the site leads here. What the call is, who should join, then the calendar.
_time=f'<a class="btn btn-primary" href="{CAL_URL}" target="_blank" rel="noreferrer">Choose a time</a>'
book_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>See AgentWorks <span class="dim">on your own work.</span></h1>
        <p class="lede">Thirty minutes, online. Bring one goal that several teams work on, and see how people and agents would share it.</p>
        <div class="hero-actions">
          {_time}
          <a class="btn btn-ghost" href="{INSTALL}">Install it first</a>
        </div>
      </div>
    </section>

    <section class="join is-first">
      <div class="wrap">
        <h2 class="hd">What happens on the call</h2>
        <ol class="is-three">
          <li><h3>Your goal</h3><p>Tell us what has to be reached, which teams are involved and where it gets stuck today.</p></li>
          <li><h3>The product</h3><p>See a shared agent at work: people in one chat, other agents it asks, and the steps that wait for a yes.</p></li>
          <li><h3>Your setup</h3><p>Ask about servers, sign-in, keys and the tools you use. You leave knowing what the first goal needs.</p></li>
        </ol>
      </div>
    </section>

    <section class="plain">
      <div class="wrap">
        <h2 class="hd">Good to know</h2>
        <dl class="facts">
          <div><dt>Who should join</dt><dd>The person who owns the goal. Bring someone from IT or security if they will have questions.</dd></div>
          <div><dt>What to prepare</dt><dd>Nothing. One example of work that waits on another team is enough.</dd></div>
          <div><dt>For your security team</dt><dd>Agents run on your own servers. <a href="/vault/">Read the security details</a> before the call.</dd></div>
          <div><dt>Prefer email?</dt><dd>Write to <a href="mailto:manish@agentworkshq.com">manish@agentworkshq.com</a>.</dd></div>
        </dl>
        <div class="hd-actions">{_time}</div>
      </div>
    </section>
  </main>
'''
BOOK_LD={"@type":"ContactPage","name":"Book a call with AgentWorks","url":"https://agentworkshq.com/book/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
pages['book/index.html']=head('Book a Call - See AgentWorks on Your Own Work','Thirty minutes online: bring one goal that several teams work on and see how people and AI agents would share it.','/book/',extra_ld=ld(BOOK_LD,BC('Book a call','/book/')))+header()+book_body+footer()
