"""Goals an agent can work toward, how to start, and the closing section. Shared by the homepage, Get started and the team pages."""

# teams involved, what the agents do, the goal, what people decide, an example message from the agent.
# Every one crosses several teams and takes days or weeks. A small job for one person does not belong here.
PROCESSES={
 'golive':('Sales, legal, security, engineering, operations','Follow every part, compare the plans and chase what is missing','Big customers live on the agreed date','Dates, contract changes and exceptions','The contract says the data stays in the EU. Tonight&rsquo;s import goes to the US server, so I paused it.'),
 'incident':('Engineering, support, finance, operations','Find the cause, prepare the fix, draft the replies and list who was affected','Incidents closed, with every customer answered','Releases, refunds and what customers are told','The fix is tested. 212 customers were charged twice, and Finance wants the refunds to wait until it is live.'),
 'migration':('Every engineering team, finance','Move one service after another, test it and tell the other teams what was learned','Off the old system by the agreed date','Every merge, and what the right number is','Reports fails because the old system counted refunds as revenue. The mobile app makes the same mistake.'),
 'quality':('Quality, warehouse, purchasing, sales, production','Trace the bad batch, find who has it and prepare the supplier claim','Quality problems fixed and proven in 10 days','What ships, what stops and what we claim','60 of the blocked parts were packed for tomorrow. One of the two customers can&rsquo;t wait, so I looked for good parts.'),
 'countries':('Product, legal, marketing, support, finance','Keep every country&rsquo;s texts, prices and rules in step','A launch in five countries on one day','Prices, legal texts and the launch day','Legal changed the return period for Germany. The shop page, two emails and the support answers still show the old one.'),
 'audit':('Security, IT, HR, engineering','Collect the evidence, compare it with the rules and chase what is missing','Ready for the security audit, all year','What is an exception, and who fixes it','Four people who left in November can still open the code. I listed the access and asked IT to close it.'),
 # Sales
 'tender':('Sales, security, legal, finance, product','Collect every team&rsquo;s answers, compare them and chase the missing ones','A 300-question tender sent on time','The price, the contract terms and what we promise','281 of 300 answers are ready. Product plans the export for March, but Legal&rsquo;s draft says we have it today. Which one is right?'),
 'renewal':('Sales, customer success, product, finance','Follow usage, open problems and payments, and prepare each renewal three months ahead','No big customer lost by surprise','Discounts, and who talks to the customer','Usage fell by a third when their main user left in October. Two of their three open bugs are fixed in next week&rsquo;s release. I suggest calling after it.'),
 # Shopify
 'saleday':('Store, warehouse, marketing, support, finance','Compare the campaign, the stock and the delivery times every hour','A sale weekend with nothing sold twice','What to stop, what to reorder and the discounts','Tomorrow&rsquo;s email promotes a jacket with 40 left. The last email sold 210. I drafted a version with the one we have 900 of.'),
 'newcountry':('Store, legal, finance, support, suppliers','Prepare products, taxes, texts and delivery for the new country','A new country open on the agreed day','Prices, legal texts and the opening day','38 products need another label in France. The supplier needs two weeks for it. Open without them, or move the day?'),
 'faulty':('Support, warehouse, purchasing, finance','Link the complaints to a delivery, stop the stock and prepare the refunds','A faulty product stopped within a day','Refunds, the recall and the supplier claim','Nine customers wrote about the same broken zip. All nine come from the October delivery, and 130 more are still in the warehouse.'),
 # Support
 'bigcustomer':('Support, engineering, sales, finance','Put one customer&rsquo;s open problems together, find the cause and follow each fix','Every problem of a big customer solved in a week','Credits, and what the customer is told','Their four tickets have one cause: last month&rsquo;s import. The fix is in review. Sales meets them on Thursday, so I put the facts on one page.'),
 'rootcause':('Support, product, engineering','Group complaints by cause, count who is affected and follow the fix until it works','The top five causes of complaints gone each quarter','What gets fixed first','62 tickets this month are about the same step on the invoice page. Product planned a change for spring. With this number, do you want it sooner?'),
 # Finance
 'close':('Finance, sales, purchasing, every department','Match the records, find what is missing and chase the person who has it','The month closed in three days','Corrections, estimates and the sign-off','Sales reports 48 new contracts and we invoiced 46. The other two start in February, so they belong to next month. Do you agree?'),
 'disputed':('Finance, purchasing, warehouse, suppliers','Compare the order, the delivery and the invoice, and ask whoever can explain the gap','Every disputed invoice settled in a week','What we pay, and what we claim back','The invoice says 500 units and the warehouse counted 460. The other 40 arrived two days later at the second site. The invoice is right.'),
 'budget':('Finance, HR, every department, leadership','Collect each plan, compare them and show where they don&rsquo;t fit','Next year&rsquo;s budget agreed in four weeks','Priorities and the final numbers','Sales plans to grow with five new people. HR planned two. One of the plans has to change before Thursday.'),
 # Marketing
 'rename':('Marketing, product, sales, support, legal','Find every place that shows the old name and follow each change','A new name everywhere on the same day','The final texts and the launch day','The website and the app are ready. 14 sales decks, three help pages and the invoice still show the old name. I drafted the changes.'),
 'promises':('Marketing, product, operations, legal','Compare every page and ad with what the company does today','No page that promises something untrue','Which promise stays, and the final text','The new page promises delivery in 24 hours. Operations changed that to 48 last week. I drafted the correction for three pages and two ads.'),
 # Growth
 'bigdrop':('Product, engineering, marketing, support, finance','Compare releases, campaigns, payments and tickets to find the cause','Every big drop explained the same day','The fix, and who does it','Orders fell 12% since Monday, and it is not the new checkout. A bank began refusing cards from one country on the day our campaign there started.'),
 'newprice':('Product, finance, sales, support','Follow a price change through upgrades, tickets and cancellations','A new price tested without losing good customers','Keep it, change it or take it back','Upgrades are up. Cancellations are up too, but only in teams of three to five people. Sales already gives some of them the old price by hand.'),
 'active':('Product, engineering, sales, customer success','Find where new customers stop, test a change and check the result','More new customers active within 30 days','What to test next','Half of the new customers never import their data, because the file has to come from their IT team. I drafted a request they can forward.'),
}

def process_rows(keys, links=None):
    """The list of goals. The first one is open. `links` adds a "More for <team>" link per goal."""
    out=''
    for i,k in enumerate(keys):
        teams,do,goal,dec,say=PROCESSES[k]
        more=''
        if links and k in links:
            href,team=links[k]; more=f'<br><a href="{href}">More for {team}</a>'
        out+=f'''          <details{" open" if i==0 else ""}>
            <summary class="dir-row"><span class="hd">{goal}</span><span>{do}</span><span><b class="dir-goal">Teams: </b>{teams}</span><i aria-hidden="true">+</i></summary>
            <div class="dir-more"><div><b>Your people decide</b><br>{dec}{more}</div><div class="dir-talk"><p><b>Agent:</b> {say}</p></div></div>
          </details>
'''
    return out

def process_section(keys, h2='Goals to start with', links=None):
    return f'''    <section class="dir" id="process">
      <div class="wrap">
        <h2 class="hd">{h2}</h2>
        <div class="dir-row dir-head" aria-hidden="true"><span>Goal</span><span>What the agents do</span><span>Teams involved</span></div>
        <div class="dir-team">
{process_rows(keys,links)}        </div>
        <p class="dir-note">These are examples. Yours can be any goal that several teams work on.</p>
      </div>
    </section>
'''

def start_section(h2='How to start'):
    return f'''    <section class="join" id="start">
      <div class="wrap">
        <h2 class="hd">{h2}</h2>
        <ol>
          <li><h3>Install it</h3><p>Put the Mac app on the laptop of someone who knows the work. It finds Claude Code, Codex and other coding CLIs already there.</p></li>
          <li><h3>Set one goal</h3><p>Give the agent a result you can count, the tools it may use and the steps it must ask about first.</p></li>
          <li><h3>Put it online</h3><p>One click on Run Online moves it to your own server, where it works day and night.</p></li>
          <li><h3>Share it</h3><p>Everyone asks it from Slack, the web or their own coding CLI. The people you choose can change it.</p></li>
        </ol>
      </div>
    </section>
'''

FAQ_COST=("What does it cost?","You can install AgentWorks yourself and start without a call. Your people keep the AI plans they already pay for, and we add nothing to model costs. To use it across your whole company, book a call and we agree the price.")
FAQ_NEED=("What do we need to start?","A Mac for the person who builds the agent, and an AI plan you already use, such as Claude Code or Codex. To run agents day and night, add an Ubuntu or Debian Linux server in your own cloud or office.")
FAQ_CARE=("Who looks after the agents once they run?","Your team. Every agent has an owner, and the people the owner chooses can change it. Everyone else can ask it and get answers.")

def cta(h2='Start with one goal', text='Install AgentWorks, give an agent one goal and share it with your team.', install=True):
    """Closing section."""
    from partials import CAL, INSTALL
    call=f'href="{CAL}">Book a call</a>'
    acts=f'<a class="btn btn-primary" href="{INSTALL}">Install AgentWorks</a>\n          <a class="btn btn-ghost" {call}' if install else f'<a class="btn btn-primary" {call}'
    return f'''    <section class="cta">
      <div class="wrap">
        <h2>{h2}</h2>
        <p>{text}</p>
        <div class="cta-actions">
          {acts}
        </div>
      </div>
    </section>
'''
