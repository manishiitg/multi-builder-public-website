import tpl as _tpl
TABS='\n          '.join(f'<button type="button" data-filter="{k}" aria-pressed="false">{v}</button>' for k,v in _tpl.TEAMS)
def _section(k,label):
    crew=[t for t in _tpl.CREW if t['team']==k]
    parts=[f'<div class="tpl-section" id="team-{k}" data-tpl-section>',
           f'  <div class="tpl-section-head"><h2>{label}</h2><p>{len(crew)} agents</p></div>']
    if crew: parts+=['  <div class="tpl-grid">',_tpl.cards(crew),'  </div>']
    parts.append('</div>')
    return '\n        '.join(parts)
SECTIONS='\n\n        '.join(_section(k,v) for k,v in _tpl.TEAMS)
body=f'''  <main id="main" data-tpl-filter>
    <section class="page-hero">
      <div class="wrap">
        <h1>Premade agents, ready to start today. <span class="dim">{_tpl.N_CREW} of them.</span></h1>
        <p class="lede">Each one knows its job, lists the tools it needs and asks before anything reaches a customer. Change it to fit your work.</p>
        <label class="search"><span class="sr-only">Search agents</span>
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
          <input type="search" placeholder="Search: invoices, refunds, Shopify, SEO, incidents…" data-tpl-search>
        </label>
      </div>
    </section>

    <section class="section-tight">
      <div class="wrap">
        <div class="tabs" role="group" aria-label="Filter agents">
          <button type="button" data-filter="all" aria-pressed="true">All</button>
          {TABS}
        </div>

        {SECTIONS}
        <p class="empty" data-tpl-empty>No agents match that search. Try another word, or <a href="/pricing/">build your own</a>.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <h2>Inspect every agent before you deploy it.</h2>
          <p class="lede">Each agent is a versioned, plain-Markdown skill package with its setup checks, required tools and guardrails. Each is a starting point: your people can read it and change it to fit your tools and rules.</p>
        </div>
      </div>
    </section>

{cta('Your work not here?','Build your own agent in the coding CLI you already use, or change one of these.')}  </main>
'''
ITEMS={"@type":"ItemList","name":"AgentWorks premade agents","numberOfItems":len(_tpl.ALL),"itemListElement":[{"@type":"ListItem","position":i+1,"name":t['name'],"description":t['purpose']} for i,t in enumerate(_tpl.ALL)]}
TPL_LD={"@type":"CollectionPage","name":"AgentWorks Premade Agents","url":"https://agentworkshq.com/agents/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
pages['agents/index.html']=head('AgentWorks Premade Agents - Ready-Made AI Agents for Every Team',f'{_tpl.N_CREW} premade AI agents for sales, support, finance, Shopify, marketing, operations, product and engineering: your team asks them, hands them work and lets routine jobs run.','/agents/',og='agentworks-agents-og.jpg',extra_ld=ld(TPL_LD,BC('Premade agents','/agents/'),ITEMS))+header('agents')+body+footer()
