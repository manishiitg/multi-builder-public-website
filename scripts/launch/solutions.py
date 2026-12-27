# One page per team: /solutions/<slug>/ (data in sol_data.py, processes in goals.py).
import html as _h
import tpl as _tpl
from sol_data import SOLUTIONS


def _sol_page(u):
    e=_h.escape
    pains=''.join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t,d in u['pains'])
    cards='\n'.join(_tpl.card(_tpl.by_name(n)) for n in u['agents'])
    others=''.join(f'<a class="uc-link" href="/solutions/{o["slug"]}/"><b>{e(o["nav"])}</b><span>{e(o["navdesc"])}</span></a>' for o in SOLUTIONS if o is not u)
    return f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>{e(u['h1'])} <span class="dim">{e(u['h1dim'])}</span></h1>
        <p class="lede">{e(u['lede'])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{INSTALL}">Install AgentWorks</a>
          <a class="btn btn-ghost" href="{SIGNUP}">Book a call</a>
        </div>
      </div>
    </section>

{process_section(u['proc'])}
    <section class="join">
      <div class="wrap">
        <h2 class="hd">What it looks like today</h2>
        <ol class="is-three">{pains}</ol>
      </div>
    </section>

    <section class="section" id="agents">
      <div class="wrap">
        <div class="section-head">
          <h2>Start from a premade agent</h2>
          <p class="lede">These already know the job. Each one comes with its tools and the steps where it asks first.</p>
        </div>
        <div class="tpl-grid">
          {cards}
        </div>
        <p class="conn-more">Works with {e(u['connectors'])} <a href="/agents/">See all premade agents</a></p>
      </div>
    </section>

{start_section()}
    <section class="section">
      <div class="wrap faq-grid">
        <div><h2 class="h2">Questions</h2></div>
        <div class="faq">
          {faq(u['faq']+[FAQ_COST,FAQ_NEED])}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head"><h2>Other teams</h2></div>
        <div class="uc-grid">{others}</div>
      </div>
    </section>

{cta()}  </main>
'''

for u in SOLUTIONS:
    path=f'/solutions/{u["slug"]}/'
    LD={"@type":"WebPage","name":u['title'],"url":"https://agentworkshq.com"+path,"isPartOf":{"@id":"https://agentworkshq.com/#website"}}
    BCL={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"AgentWorks","item":"https://agentworkshq.com/"},{"@type":"ListItem","position":2,"name":"Premade agents","item":"https://agentworkshq.com/agents/"},{"@type":"ListItem","position":3,"name":u['nav'],"item":"https://agentworkshq.com"+path}]}
    pages[f'solutions/{u["slug"]}/index.html']=head(u['title'],u['desc'],path,og='agentworks-agents-og.jpg',extra_ld=ld(LD,BCL,SOFT,faq_ld(u['faq']+[FAQ_COST,FAQ_NEED])))+header('solutions')+_sol_page(u)+footer()
