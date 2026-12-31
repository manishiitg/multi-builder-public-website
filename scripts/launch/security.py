# /security/: one page a buyer can forward to their security team. Check every line against a released build.
import html as _hs
SEC_FAQ=[
 ('Where is our data stored?','On your own Linux server: files, chats, keys and records. AgentWorks has no copy, and the app has no analytics or tracking.'),
 ('What leaves our server?','What an agent works on goes to the AI provider you choose, under your own contract with that provider. You can also use a model you host yourself. Agents also reach the tools and websites you connect.'),
 ('Can the AI model or an employee see a key?','Not a masked key: the real value stays on your server. An ordinary key is given to the agent while it works, so a command could print it. Mask the company keys that matter most.'),
 ('What happens when somebody leaves?','An admin switches off the account. The next request from that person is refused, in the app and in every AI tool connected to AgentWorks. Change any ordinary key they could use, as you would with a shared password.'),
 ('How do we stop an agent from deleting something?','Block that action, or limit the app to the tools it marks as read-only. If an app marks none, it stops working for everyone except the people you gave full access. A masked key can be limited to look-ups too. The server refuses a blocked action, whatever the agent was told.'),
 ('Can somebody reach a tool through a shared agent?','Yes, if you let them ask that agent. It works with the tools and keys its owner connected, so choose who may ask it. People who ask never see the keys.'),
 ('Can an agent post a key in Slack by mistake?','Your server checks each Slack message it sends for the keys that agent can use, and does not send one that contains such a key. Attached files and commands an agent runs in a terminal are not checked, so mask the keys that matter most.'),
 ('How does approval work?','The people who maintain an agent mark which of its actions need a yes. When somebody else asks for one, it waits until a maintainer approves it.'),
 ('What is recorded, and for how long?','Each call to a company app and each use of a masked key: who, when, which app or key, whether it was allowed, and why not. That is kept for 30 days. What was sent and answered in a call to an app is deleted after 24 hours, unless you set your server to keep it longer, and is never in the CSV export.'),
 ('What about agents on a laptop?','On a person’s own computer, Claude Code and Codex run with that person’s access, as they do without AgentWorks. Company tools and masked keys still go through your server and follow your rules.'),
]
_facts=[
 ('Where it runs','Your own Linux server: AWS, Google Cloud or on-premise.'),
 ('AI providers','You choose the provider and keep your own contract, or use a model you host yourself.'),
 ('Folders','On the server, each agent can open only the folders its project was given. Linux itself enforces this.'),
 ('Keys','Stored encrypted. Personal, Team, project and company keys are separate, and admins manage only the company keys.'),
 ('Company tools','A tool an admin connects is closed until a team gets access. Admins can block single actions, or limit an app to the tools it marks as read-only.'),
 ('Records','Who used which company app or masked key, and what was blocked: 30 days, with a CSV export.'),
 ('People','Access is checked at every request, so a change counts from the next one.'),
 ('Tracking','No analytics, tracking or crash reports in the app.'),
]
_fact_rows='\n'.join(f'          <div><dt>{_hs.escape(t)}</dt><dd>{_hs.escape(d)}</dd></div>' for t,d in _facts)
security_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>AI agents on your own server, <span class="dim">under your rules.</span></h1>
        <p class="lede">Where your data is, who can use which tool, what happens to your keys, and what is recorded. Send this page to your security team.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}">Book a call</a>
          <a class="pd-text-link" href="#questions">Questions security teams ask</a>
        </div>
      </div>
    </section>

    <section class="join">
      <div class="wrap">
        <h2 class="hd">What protects your company</h2>
        <ol>
          <li><h3>It runs on your server</h3><p>Files, chats, keys and records are stored on your own Linux server, not with us.</p></li>
          <li><h3>Keys can be masked</h3><p>An agent uses a company key without seeing it. The real key never reaches the AI model or a laptop.</p></li>
          <li><h3>You decide who uses what</h3><p>Give each team its tools, and block single actions. The same rules apply in Claude, ChatGPT, Codex and Cursor.</p></li>
          <li><h3>People approve, and it is recorded</h3><p>The actions you choose wait for a person. Calls to company tools are recorded.</p></li>
        </ol>
      </div>
    </section>

{masked_keys()}
    <section class="join" id="controls">
      <div class="wrap">
        <h2 class="hd">See and limit what agents can do</h2>
        <p class="lede">For your admins and the people who look after an agent.</p>
        <ol>
          <li><h3>See what an agent can reach</h3><p>Open &ldquo;What it can reach&rdquo; in the agent&rsquo;s menu: its folders, its apps and the names of its keys. Never the keys themselves.</p></li>
          <li><h3>Make an app read-only</h3><p>Limit a company app to the tools it marks as read-only. You see how many tools stay before you save.</p></li>
          <li><h3>Stop a key in a Slack message</h3><p>If an agent on your server writes a Slack message that contains one of its keys, the message is not sent.</p></li>
          <li><h3>Check who used what</h3><p>The audit log shows who used which company app or masked key, and what was blocked. It goes back 30 days, and you can export it.</p></li>
        </ol>
      </div>
    </section>

    <section class="pd-section">
      <div class="wrap">
        <h2 class="hd">The details</h2>
        <dl class="facts">
{_fact_rows}
        </dl>
        <p class="pd-sec-foot"><a href="/vault/">How Vault handles keys and tools</a></p>
      </div>
    </section>

    <section class="pd-section" id="questions">
      <div class="wrap faq-grid">
        <div><h2 class="hd">Questions security teams ask</h2></div>
        <div class="faq">
          {faq(SEC_FAQ)}
        </div>
      </div>
    </section>

{cta()}  </main>
'''
_SLD={"@type":"WebPage","name":"AgentWorks security","url":"https://agentworkshq.com/security/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
_SBC={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"AgentWorks","item":"https://agentworkshq.com/"},{"@type":"ListItem","position":2,"name":"Security","item":"https://agentworkshq.com/security/"}]}
pages['security/index.html']=head('AgentWorks Security - AI Agents on Your Own Server','Where your data is stored, masked keys, rules for each tool, approvals, a 30-day audit log, and what happens when somebody leaves. One page for your security team.','/security/',og='agentworks-product-og.jpg',extra_ld=ld(_SLD,_SBC,faq_ld(SEC_FAQ)))+header('security')+security_body+footer()
