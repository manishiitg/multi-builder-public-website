"""The homepage example: one shared chat per piece of work, switched with radio buttons (no script needed).
Every case crosses several teams and takes days or weeks; a job one person can finish in one chat does not belong here.
Shows Collaborate: people and the agent in the same AgentWorks chat, and the other agents it asks. All names and numbers are made up."""
from partials import logo
# work: (part, team, state, kind); kind is done, run, wait or you
# messages: (name, team, text); name '' is the agent; ('?', yes, no) shows the two answer buttons
TEAM=[
 dict(k='golive',tab='Customer go-live',agent='Go-live agent',goal='Harbor Foods live by 30 January',owner='Maya',cli=('claude','Claude Code'),first='Changing the date',
  work=[('Contract','Legal','Signed','done'),('Security review','Security','3 answers left','you'),('Data import','Engineering','Paused','wait'),('Sign-in setup','IT','Running','run'),('Training','Operations','22 January','run')],
  people=[('Maya','Owner'),('Tom','Engineering'),('Omar','Security')],agents=[('Security agent','Codex'),('Finance agent','Claude Code')],
  msgs=[('','','Two parts of the plan don&rsquo;t fit. The contract Legal signed on Friday keeps the customer&rsquo;s data in the EU. Tonight&rsquo;s import goes to the US server, so I paused it.'),
   ('Tom','Engineering','I can move it to the EU server. That takes two more days.'),
   ('','','Then training moves from 22 to 24 January, and the go-live date holds. I asked the Security agent too: the EU server settles two of the three open questions.'),
   ('Omar','Security','Correct. I will answer the last one today.'),
   ('?','Approve the new plan','Change it'),
   ('Maya','Owner','Approved. Tell the customer about the new training day.')]),
 dict(k='incident',tab='Production incident',agent='Incident agent',goal='Payments working, and nobody charged twice',owner='Nadia',cli=('openai','Codex'),first='Releases and refunds',
  work=[('Cause','Engineering','Found','done'),('Fix','Engineering','Tested','you'),('Customer replies','Support','64 drafted','run'),('Refunds','Finance','On hold','wait'),('Report','Operations','Being written','run')],
  people=[('Nadia','Owner'),('Tom','Engineering, London'),('Sara','Engineering, New York'),('Ana','Finance')],agents=[('Finance agent','Claude Code'),('Release agent','Codex')],
  msgs=[('','','Payments fail for 1 in 8 customers since 14:10. The cause is a currency change in today&rsquo;s release. The Finance agent also found 212 customers who were charged twice.'),
   ('Ana','Finance','Hold the refunds until the fix is live, or we will charge them again.'),
   ('','','On hold. Tom&rsquo;s fix passes every test. Replies to the 64 customers who wrote to us are drafted.'),
   ('Tom','Engineering, London','My day ends here. I gave Sara my Claude Code chat with my notes.'),
   ('Sara','Engineering, New York','I have it open in Codex. The fix is ready.'),
   ('?','Release the fix','Wait'),
   ('Nadia','Owner','Release it. Start the refunds an hour later.')]),
 dict(k='migration',tab='System migration',agent='Migration agent',goal='All 46 services off the old billing system by March',owner='Sara',cli=('claude','Claude Code'),first='Every merge',
  work=[('Orders','14 services','All moved','done'),('Payments','12 services','9 moved','run'),('Mobile app','11 services','6 moved','run'),('Reports','9 services','3 moved','you')],
  people=[('Sara','Owner'),('Priya','Finance'),('Ben','Mobile')],agents=[('Review agent','Codex'),('Finance agent','Claude Code')],
  msgs=[('','','I moved five services overnight. Four pass every test. Reports doesn&rsquo;t: the old system counts a refunded order as revenue, and the new one does not.'),
   ('Priya','Finance','The new one is right. The old report was wrong.'),
   ('','','I saved that as a rule and checked the other teams. The mobile app makes the same mistake in two places.'),
   ('Ben','Mobile','Send me the rule. I will fix both in Codex today.'),
   ('','','Sent. The Review agent read the four finished ones. Three are ready, and one needs a test.'),
   ('?','Open the three','Ask a question'),
   ('Sara','Owner','Merged. Start on the payments team tonight.')]),
 dict(k='quality',tab='Quality problem',agent='Quality agent',goal='Cracked part found, fixed and proven in 10 days',owner='Elena',cli=('openai','Codex'),first='Supplier claims',
  work=[('Stop bad parts','Warehouse','380 blocked','done'),('Cause','Quality','One batch','done'),('Replacements','Sales','1 of 2 decided','run'),('Supplier claim','Purchasing','Ready to send','you'),('Proof it works','Production','Next week','wait')],
  people=[('Elena','Owner'),('Jonas','Warehouse'),('Nina','Sales')],agents=[('Orders agent','Claude Code'),('Supplier agent','Codex')],
  msgs=[('','','Three customers in two countries reported the same cracked part. All of them come from one supplier batch, and 380 more from that batch are in our warehouse.'),
   ('Jonas','Warehouse','All 380 are blocked. 60 were already packed for tomorrow.'),
   ('','','I asked the Orders agent. Those 60 are for two customers. One can wait a week. The other stops production without them.'),
   ('Nina','Sales','Send that one from the older batch.'),
   ('','','The older batch has 75 good parts, so that works. The supplier claim is ready, with photos and test results.'),
   ('?','Send the claim','Change it'),
   ('Elena','Owner','Send it. Check their next three deliveries before we use them.')]),
]
def _av(n,owner): return f'<span class="mc-av mc-av-{"terra" if n==owner else "cobalt"}" aria-hidden="true">{n[0]}</span>'
def _msg(m,t):
    if m[0]=='?': return f'<p class="chat-acts" aria-hidden="true"><span>{m[1]}</span><span>{m[2]}</span></p>'
    who,role,text=m
    if who: return f'<p class="chat-msg">{_av(who,t["owner"])}<b>{who} <i>{role}</i></b>{text}</p>'
    return f'<p class="chat-msg is-ai"><span class="mc-av mc-av-mint" aria-hidden="true">AI</span><b>{t["agent"]}</b>{text}</p>'
def _side(t):
    ps=''.join(f'<li>{_av(n,t["owner"])}<b>{n}</b>{r}</li>' for n,r in t['people'])
    ag=''.join(f'<li><span class="mc-av mc-av-mint" aria-hidden="true">AI</span><b>{n}</b>Runs on {c}</li>' for n,c in t['agents'])
    return f'<aside class="chat-people"><h3>In this chat</h3><ul>{ps}</ul><h3>Agents it asks</h3><ul>{ag}</ul><h3>Can ask it</h3><p>Everyone in the company, from Slack, the web, Claude Code or Codex</p></aside>'
def team_demo():
    radios=''.join(f'<input type="radio" name="team" id="t-{t["k"]}"{" checked" if i==0 else ""}>' for i,t in enumerate(TEAM))
    tabs=''.join(f'<label class="pd-lens-tab" for="t-{t["k"]}">{t["tab"]}</label>' for t in TEAM)
    panels=''
    for t in TEAM:
        lg,cli=t['cli']
        work=''.join(f'<li class="is-{k}"><b>{p}</b><span>{w}</span><em>{s}</em></li>' for p,w,s,k in t['work'])
        panels+=f'''
          <section class="chat" id="chat-{t["k"]}" aria-label="{t["tab"]}">
            <header><p><b>Goal</b> {t["goal"]}</p><p><b>Owner</b> {t["owner"]}</p><p><b>Runs on</b> {logo(lg)}{cli}</p><p><b>Asks before</b> {t["first"]}</p></header>
            <ul class="work" aria-label="Where the work stands">{work}</ul>
            <div class="chat-body"><div>{"".join(_msg(m,t) for m in t["msgs"])}</div>{_side(t)}</div>
          </section>'''
    return f'''<div class="pd-window team" role="group" aria-label="Example: one shared chat for each piece of work">
          {radios}
          <span class="mc-cursor mc-cur-1" aria-hidden="true">The owner</span>
          <span class="mc-cursor mc-cur-2" aria-hidden="true">A colleague, from Slack</span>
          <span class="mc-cursor mc-cur-3" aria-hidden="true">The agent, online</span>
          <div class="pd-win-head"><p class="team-title"><span class="pd-win-dots" aria-hidden="true"><i></i><i></i><i></i></span>Your AI team</p><div class="pd-lens-tabs">{tabs}</div></div>{panels}
        </div>
        <p class="team-note">People, companies and numbers in these examples are made up.</p>'''
