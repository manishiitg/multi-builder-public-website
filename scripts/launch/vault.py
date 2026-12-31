# /vault/: secrets, tool access (MCP gateway), 4-scope Vault isolation, browser secret typing & OS sandbox.
import html as _h
_e=_h.escape
VAULT_PAINS=[('Tool logins live on every laptop','Each person connects tools with their own keys, so access can\'t be reviewed or removed in one place.'),
             ('Anyone can call any tool','There is no way to say which team may use which tool, or what it may be asked to do.'),
             ('Shared keys get pasted into chats','API keys and portal passwords travel through chats, prompts and logs with no boundary between personal and company secrets.')]
VAULT_STEPS=[('Connect or import MCPs once','Connect remote MCP servers as an admin, or import existing MCP servers from Claude Code, Codex, Cursor, Antigravity and Claude Desktop with one click on your Mac. A company server an admin connects is closed until the admin gives a team access. One you import on your Mac works in that project right away.'),
             ('Scope keys cleanly','Keys live in four clear places: Personal (only you), Team, Project, or Company. Server admins manage company keys only; personal, Team and project vaults stay isolated.'),
             ('Inject at run time—even in the browser','Selected keys are injected at run time as SECRET_<NAME> environment variables in shells and scripts—never into prompts, project files, or AgentWorks logs—and the browser tool substitutes $SECRET_NAME on the server so portal passwords stay out of prompts and tool arguments.'),
             ('Limit folders & record every call','On your Linux server, Landlock limits each agent to its granted folders. On a person\'s own Mac, coding CLIs run with that person\'s own access, as they do in Terminal. Calls through Vault are checked and logged.')]
VAULT_INCLUDES=['Masked company keys: the real key stays on your server','One connection for Claude, ChatGPT, Cursor, Antigravity and your team\'s agents','4 secret scopes: Personal, Team, Project and Company','Tier 1 isolation: server admins manage company keys only; personal/Team vaults stay private','1-click import of existing MCP servers on Mac','Company tools start closed: admins decide which teams can use them, and can block single actions or limit an app to the tools it marks as read-only','Tool changes versioned and logged','$SECRET_NAME browser typing without exposing raw passwords in prompts or logs','Agents limited to their granted folders on your Linux server (Landlock)','No analytics or tracking in the app','Audit log: who used which company app or masked key, and what was blocked, for 30 days, with a CSV export','"What it can reach": the folders, apps and key names an agent can use now','A Slack message from your server that contains one of the agent\'s keys is not sent']
VAULT_FAQ=[('How do we share tools and keys across many agents safely?','Save each key once, let agents use it by name, and decide which teams can use each tool.','Read how it works','/blog/share-mcp-tools-api-secrets-ai-agents-safely/'),
       ('Can an agent use a key without seeing it?','Yes. An admin can mask a company key that signs in to a web service. The agent and the laptop get a stand-in, and your server adds the real key only for the websites on that key\'s list.'),
       ('Can we see who used a tool or a key?','Yes. In the audit log, admins see who used which company app or masked key, and what was blocked. It goes back 30 days and can be exported as a CSV file. What was sent and answered in a call is never in the export.'),
       ('Is Vault included in self-hosted enterprise deployments?','Yes. 4-scope Vault, folder limits for agents on your Linux server, and company rules are built into AgentWorks.'),
       ('Can server admins view or delete my personal or Team keys?','No. Server admins manage company keys only. Personal, Team and project vault secrets stay isolated to their owners and admitted members.'),
       ('How do agents log into websites without seeing passwords?','In the built-in browser tool, an agent types a selected Vault key using $SECRET_NAME syntax. The server substitutes the encrypted value at run time so the raw password stays out of prompts, tool arguments and logs.'),
       ('Can I bring MCP servers I already configured in Claude Code or Cursor?','Yes. On your Mac you can list MCP servers configured in Claude Code, Codex, Cursor, Antigravity and Claude Desktop and import the ones you pick into your Vault.'),
       ('Does the AgentWorks app send usage data or login files home?','No. There is no tracking or crash-reporting in the app, nothing is sent to agentworkshq.com, and login files stay on your machine unless you explicitly move them to your own server.')]
_USES_V=uc_section([
 uc_pipe("Allowed call",("claude","Claude"),[("det","github · create_issue"),("ok","Engineering may use it")],"Call made and recorded"),
 uc_pipe("Blocked tool",("cursor","Cursor"),[("det","database · run_query"),("no","Not given to Marketing")],"Refused and recorded"),
 uc_pipe("Shared agent, hidden key",("openai","ChatGPT"),[("det","Asks a shared agent for a sales report"),("ok","It uses the CRM key its owner connected")],"Report returned; the key is never shown"),
 uc_pipe("Browser secret typing",("web","Browser agent"),[("det","fill password with $SECRET_PORTAL_PASS"),("ok","Resolved on server at run time")],"Signed in; raw password never in prompts or logs"),
 uc_pipe("A tool changes",("vault","Server update"),[("det","github · create_issue gets a new field"),("ok","New version saved")],"The change is on record for admins"),
 uc_pipe("Isolated personal vault",("user","Server admin"),[("det","Manages company keys only"),("no","Personal & Team vaults stay private")],"Company keys managed; private vaults untouched"),
], h2='Every call and secret goes through one door.', dim='Illustrative examples.')
_pains=''.join(f'<li class="reveal"><span class="num">0{i+1}</span><div><b>{_e(t)}</b><span>{_e(d)}</span></div></li>' for i,(t,d) in enumerate(VAULT_PAINS))
_steps=''.join(f'<li><h3>{_e(t)}</h3><p>{_e(d)}</p></li>' for t,d in VAULT_STEPS)
_incl=''.join(f'<li>{_e(p)}</li>' for p in VAULT_INCLUDES)
_others=''.join(f'<a class="uc-link" href="{h}"><b>{t}</b><span>{_e(d)}</span></a>' for h,t,d in PRODUCT_PAGES if h!='/vault/')
vault_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>Control every tool, secret and folder <span class="dim">your team&rsquo;s agents touch.</span></h1>
        <p class="lede">Agents need keys and tools to do real work. Vault keeps both in one place: who may use which tool, which key an agent gets, and a record of each call. Company keys can be masked, so an agent uses a key it never sees.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{INSTALL}">Install AgentWorks</a>
          <a class="btn btn-ghost" href="{CAL}">Book a call</a>
          <a class="pd-text-link" href="#uses">See examples</a>
        </div>
      </div>
    </section>

{masked_keys('<p class="pd-sec-foot"><a href="/security/">Everything for your security team</a></p>')}
    <section class="section-tight">
      <div class="wrap">
        <ul class="pain">{_pains}</ul>
      </div>
    </section>

{_USES_V}    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <h2>Connect once. <span class="dim">Check and log every call.</span></h2>
        </div>
        <ol class="loop reveal">{_steps}</ol>
      </div>
    </section>

    <section class="section" id="includes">
      <div class="wrap split">
        <div class="reveal">
          <h2>Built for your security review</h2>
          <p class="lede">Book a call to go through it with your security team.</p>
        </div>
        <ul class="pb-list reveal">{_incl}</ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <h2 class="h2">Questions</h2>
        </div>
        <div class="faq">
          {faq(VAULT_FAQ)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal"><h2>The rest of the platform.</h2></div>
        <div class="uc-grid">{_others}</div>
      </div>
    </section>

{cta()}  </main>
'''
_VLD={"@type":"WebPage","name":"AgentWorks Vault & Security","url":"https://agentworkshq.com/vault/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
_VBC={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"AgentWorks","item":"https://agentworkshq.com/"},{"@type":"ListItem","position":2,"name":"How it works","item":"https://agentworkshq.com/platform/"},{"@type":"ListItem","position":3,"name":"Vault","item":"https://agentworkshq.com/vault/"}]}
pages['vault/index.html']=head('AgentWorks Vault & Security - Control Every Tool, Secret and Folder','4-scope Vault secrets (Personal, Team, Project, Company), MCP access rules, $SECRET browser typing, folder limits for agents on your Linux server, and no analytics or tracking in the app.','/vault/',og='agentworks-product-og.jpg',extra_ld=ld(_VLD,_VBC,faq_ld(VAULT_FAQ)))+header('vault')+vault_body+footer()
