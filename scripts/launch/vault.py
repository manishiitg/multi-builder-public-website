# /vault/: secrets, tool access (MCP gateway), 4-scope Vault isolation, browser secret typing & OS sandbox.
import html as _h
_e=_h.escape
VAULT_PAINS=[('Tool logins live on every laptop','Each person connects tools with their own keys, so access can\'t be reviewed or removed in one place.'),
             ('Anyone can call any tool','There is no way to say which team may use which tool, or what it may be asked to do.'),
             ('Shared keys get pasted into chats','API keys and portal passwords travel through chats, prompts and logs with no boundary between personal and company secrets.')]
VAULT_STEPS=[('Connect or import MCPs once','Connect remote MCP servers as an admin, or import existing MCP servers from Claude Code, Codex, Cursor, Antigravity and Claude Desktop with one click on your Mac. Connecting gives nobody access yet.'),
             ('Scope keys cleanly','Keys live in four clear places: Personal (only you), Team, Project, or Company. Server admins manage company keys only; personal, Team and project vaults stay isolated.'),
             ('Inject at run time—even in the browser','Selected keys are injected at run time as SECRET_<NAME> environment variables in shells and scripts—never into prompts, project files, or AgentWorks logs—and the browser tool substitutes $SECRET_NAME on the server so portal passwords stay out of prompts and tool arguments.'),
             ('Sandbox & record every call','On Linux servers, Landlock limits each agent to its granted folders; on macOS, sandbox-exec protects AgentWorks data folders and blocks app scripting while leaving the rest of your home folder reachable. Every tool call is checked and logged.')]
VAULT_INCLUDES=['One connection for Claude, ChatGPT, Cursor, Antigravity and your team\'s agents','4 secret scopes: Personal, Team, Project and Company','Tier 1 isolation: server admins manage company keys only; personal/Team vaults stay private','1-click import of existing MCP servers on Mac','Off-by-default tool access per group, server or single tool with input rules','New or changed tools held for admin review','$SECRET_NAME browser typing without exposing raw passwords in prompts or logs','OS-level sandboxing (Linux Landlock limits agents to granted folders; macOS sandbox-exec protects AgentWorks data and blocks app scripting) and no analytics or tracking in the app','A record of every tool call, with the person and the agent']
VAULT_FAQ=[('Is Vault included in self-hosted enterprise deployments?','Yes. 4-scope Vault, OS-level sandboxing, and company guardrails are built into AgentWorks—whether your team self-hosts inside your VPC or rolls out with us.'),
       ('Can server admins view or delete my personal or Team keys?','No. Server admins manage company keys only. Personal, Team and project vault secrets stay isolated to their owners and admitted members.'),
       ('How do agents log into websites without seeing passwords?','In the built-in browser tool, an agent types a selected Vault key using $SECRET_NAME syntax. The server substitutes the encrypted value at run time so the raw password stays out of prompts, tool arguments and logs.'),
       ('Can I bring MCP servers I already configured in Claude Code or Cursor?','Yes. On your Mac you can list MCP servers configured in Claude Code, Codex, Cursor, Antigravity and Claude Desktop and import the ones you pick into your Vault.'),
       ('Does the AgentWorks app send telemetry or login files home?','No. There are zero tracking or crash-reporting SDKs in the app, nothing is sent to agentworkshq.com, and login files stay on your machine unless you explicitly move them to your own server.')]
_USES_V=uc_section([
 uc_pipe("Allowed call",("claude","Claude"),[("det","github · create_issue"),("ok","Engineering may use it")],"Call made and recorded"),
 uc_pipe("Blocked tool",("cursor","Cursor"),[("det","database · run_query"),("no","Not given to Marketing")],"Refused and recorded"),
 uc_pipe("Rule on inputs",("openai","ChatGPT"),[("det","jira · create_ticket, project FIN"),("cond","Rule: project must be SUP"),("no","Input not allowed")],"Refused, with the reason"),
 uc_pipe("Browser secret typing",("web","Browser agent"),[("det","fill password with $SECRET_PORTAL_PASS"),("ok","Resolved on server at run time")],"Signed in; raw password never in prompts or logs"),
 uc_pipe("New tool appears",("vault","Server update"),[("det","Server adds delete_repo"),("cond","Held for admin review")],"Nobody can call it until approved"),
 uc_pipe("Isolated personal vault",("user","Server admin"),[("det","Manages company keys only"),("no","Personal & Team vaults stay private")],"Company keys managed; private vaults untouched"),
], h2='Every call and secret goes through one door.', dim='Illustrative examples.')
_pains=''.join(f'<li class="reveal"><span class="num">0{i+1}</span><div><b>{_e(t)}</b><span>{_e(d)}</span></div></li>' for i,(t,d) in enumerate(VAULT_PAINS))
_steps=''.join(f'<li><h3>{_e(t)}</h3><p>{_e(d)}</p></li>' for t,d in VAULT_STEPS)
_incl=''.join(f'<li>{_e(p)}</li>' for p in VAULT_INCLUDES)
_others=''.join(f'<a class="uc-link" href="{h}"><b>{t}</b><span>{_e(d)}</span></a>' for h,t,d in PRODUCT_PAGES if h!='/vault/')
vault_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">Vault &amp; Security &middot; Tool access, secrets &amp; isolation</p>
        <h1>Control every tool, secret and folder <span class="dim">your team&rsquo;s agents touch.</span></h1>
        <p class="lede">When everyone&rsquo;s agents work on one company network, security has to be built in from day one. Vault governs MCP tools and 4-scope secrets (Personal, Team, Project, Company), OS-level sandboxing enforces granted-folder limits on Linux servers and protects AgentWorks data and app scripting on macOS, and there is no analytics or tracking in the app.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
          <a class="btn btn-ghost" href="#uses">See examples</a>
        </div>
      </div>
    </section>

    <section class="section-tight">
      <div class="wrap">
        <ul class="pain">{_pains}</ul>
      </div>
    </section>

{_USES_V}    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">How it works</p>
          <h2>Connect once. <span class="dim">Sandbox and check every call.</span></h2>
        </div>
        <ol class="loop reveal">{_steps}</ol>
      </div>
    </section>

    <section class="section" id="includes">
      <div class="wrap split">
        <div class="reveal">
          <p class="kicker">What it includes</p>
          <h2>Built for your security review. <span class="dim">From day one.</span></h2>
          <p class="lede">Book an architecture call to review Vault, MCP access rules, and VPC deployment with your security team.</p>
        </div>
        <ul class="pb-list reveal">{_incl}</ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <p class="kicker">FAQ</p>
          <h2 class="h2">Questions, <span class="dim">answered.</span></h2>
        </div>
        <div class="faq">
          {faq(VAULT_FAQ)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal"><p class="kicker">Also in AgentWorks</p><h2>The rest of the platform.</h2></div>
        <div class="uc-grid">{_others}</div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Share tools and keys safely across the team. <span class="dim">Self-host in your VPC or roll out with us.</span></h2>
        <p>Deploy inside your own infrastructure or book a call to review which tools your teams connect.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{CAL}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="{INSTALL}">Download &amp; self-host</a>
          <a class="btn btn-ghost" href="/platform/">How it works</a>
        </div>
      </div>
    </section>
  </main>
'''
_VLD={"@type":"WebPage","name":"AgentWorks Vault & Sandbox","url":"https://agentworkshq.com/vault/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
_VBC={"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"AgentWorks","item":"https://agentworkshq.com/"},{"@type":"ListItem","position":2,"name":"How it works","item":"https://agentworkshq.com/platform/"},{"@type":"ListItem","position":3,"name":"Vault","item":"https://agentworkshq.com/vault/"}]}
pages['vault/index.html']=head('AgentWorks Vault & Sandbox - Control Every Tool, Secret and Folder','4-scope Vault secrets (Personal, Team, Project, Company), MCP access rules, $SECRET browser typing, OS-level sandboxing, and no analytics or tracking in the app.','/vault/',og='agentworks-product-og.jpg',extra_ld=ld(_VLD,_VBC,faq_ld(VAULT_FAQ)))+header('vault')+vault_body+footer()
