import subprocess, json, sys, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from partials import *
from blocks import *
OUT=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
def tpl(mode): return subprocess.check_output([sys.executable,'tpl.py',mode],text=True).rstrip()
import tpl as _T
def fill(s, **kw):
    s=s.replace('{{SIGNUP}}',SIGNUP).replace('{{CAL}}',CAL).replace('{{GH}}',GH).replace('{{INSTALL}}',INSTALL).replace('{{DEMO}}',DEMO)
    for k,v in kw.items(): s=s.replace('{{'+k+'}}',v)
    import re
    s=re.sub(r'\{\{LOGO:(\w+)\}\}',lambda m: logo(m.group(1)),s)
    s=re.sub(r'\{\{TOOL:(\w+)\}\}',lambda m: tool(m.group(1)),s)
    s=re.sub(r'\{\{SHOT:([^|}]+)\|([^|}]+)\|([^|}]+)\|([^}]*)\}\}',lambda m: shot(*m.groups()),s)
    assert '{{' not in s, s[s.index('{{'):s.index('{{')+40]
    return s
def ld(*nodes):
    graph=[json.loads(n) if isinstance(n,str) else n for n in nodes]
    return '  <script type="application/ld+json">\n'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False,indent=2)+'\n  </script>\n'
ORG={"@type":"Organization","@id":"https://agentworkshq.com/#organization","name":"AgentWorks","legalName":"XTECH","description":"AgentWorks is a product of XTECH, a partnership firm in India.","foundingDate":"2025-12","address":{"@type":"PostalAddress","addressCountry":"IN"},"founder":{"@type":"Person","name":"Manish Prakash","sameAs":"https://in.linkedin.com/in/manishiitg"},"email":"manish@agentworkshq.com","url":"https://agentworkshq.com/","logo":"https://agentworkshq.com/assets/brand/agentworks-logo.svg","sameAs":[GH,"https://x.com/manish_iitg","https://in.linkedin.com/in/manishiitg"]}
SOFT={"@type":"SoftwareApplication","@id":"https://agentworkshq.com/#software","name":"AgentWorks","applicationCategory":"BusinessApplication","operatingSystem":"Web, macOS, Linux","license":"https://opensource.org/licenses/MIT","description":"Multiplayer AI for your company across multiple coding CLIs (Claude Code, Codex, Cursor, Antigravity, Pi, or any model). Share live context and decisions from working agents, pair in Chat together, get Catch me up digests, cap runaway spend, and keep company agents running 24/7 on your own servers.","url":"https://agentworkshq.com/","codeRepository":GH,"offers":[{"@type":"Offer","name":"Open source self-host (MIT)","price":"0","priceCurrency":"USD"},{"@type":"Offer","name":"Done-with-you setup and rollout with your team"}]}

FAQ_HOME_TEAM=[
 ("Do we have to change our tools?","No. Jira, Notion, Google Docs, Sheets, Slack, WhatsApp and your other tools stay where they are. Agents work inside them through MCP servers and a real browser, connected once in the Team kit."),
 ("Is AgentWorks only for engineering teams?","No. That is the whole point: developers bring their coding agents (with worktrees, pull requests and terminals) and sales, support, finance, QA, ops and product work in plain chat, Slack and WhatsApp—on the same company network."),
 ("Which AI tools and models can we use?","Any AI tool or model your people already pay for: Claude Code, Codex, Cursor, Antigravity, Pi, Claude Cowork, or our own agent with any model (OpenAI, Anthropic, Gemini, open or self-hosted models). You can also run cross-model /review so one model audits another model's plan or reply before work moves forward."),
 ("How do we stop runaway agent loops and control spend?","Set a per-message dollar or step limit so runaway turns pause automatically, check tightest quota bars and switch accounts in one click with /limits, and watch all parallel agents live in the Agent Process Monitor with cost, turn count, stuck-loop alerts, and one-click Stop."),
 ("Can I monitor and approve local Mac agents from my phone?","Yes. Mobile Companion connects directly to your local Mac agents (as well as server agents) without needing a cloud sandbox. Review your cross-project Needs you inbox, inspect code diffs, see recently finished turns, and get Web Push notifications from your phone."),
 ("How does sharing an agent work?","Each agent has four clear modes: Only me, Agent only (teammates and their agents pull context, answers and decisions from it without seeing your history), Full chat (teammates read history and fork from your live context), or Chat together (live multiplayer pairing in the same chat). Daily Catch me up digests and Ask the team give everyone visibility without status meetings, while approvals, Vault secrets and settings stay owner-only."),
 ("How do you handle security and privacy?","On Linux servers, Landlock/namespaces limit each agent to the folders its project is granted. On macOS, sandbox-exec protects AgentWorks' own data folders and blocks app scripting (open, osascript, Apple Events) while leaving the rest of your home folder reachable. Tool access is scoped per project on both, secrets live in Vault (Personal, Team, Project or Company), and there is no analytics or tracking in the app—nothing is sent to agentworkshq.com."),
 ("Can we self-host it for free?","Yes. AgentWorks is open source under the MIT License. Install the Mac app (Apple Silicon or Intel) or set up your own Linux server with one command. If you want us to set up your first team and connect your tools with you in four weeks, book a call."),
 ("Can an agent send something without approval?","Not unless you allow it. Outward emails, messages, payments and pull-request merges wait for a person by default. You can raise limits per agent once you trust it."),
]
pages={}
def sol_cards():
    from sol_data import SOLUTIONS
    by={u['slug']:u for u in SOLUTIONS}
    return '\n'.join(f'''          <a class="sol-card" href="/solutions/{k}/"><span class="sol-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{by[k]['icon']}</svg></span><b>{by[k]['nav']}</b><span>{by[k]['navdesc']}</span></a>''' for k in SOL_ORDER if k in by)
body=open('home.body.html').read()
pages['index.html']=head('AgentWorks - Multiplayer AI Across Every CLI and Team','Multiplayer AI for your company across Claude Code, Codex, Cursor, Antigravity, Pi, and any model. Share live context and decisions from teammates\' agents, cut cross-team handoffs, and run 24/7 agents on your own servers.','/',extra_ld=ld(ORG,{"@type":"WebSite","@id":"https://agentworkshq.com/#website","name":"AgentWorks","url":"https://agentworkshq.com/"},SOFT,faq_ld(FAQ_HOME_TEAM)))+header()+fill(body,TEMPLATES=tpl('home'),AGENT_TOTAL=str(_T.N_CREW),AGENT_SPLIT=f'{_T.N_CREW} agents',FAQ=faq(FAQ_HOME_TEAM),SOLCARDS=sol_cards())+footer()
for name in ['pricing.py', 'agents.py', 'notfound.py', 'brain.py', 'download.py', 'about.py', 'bullpen.py', 'vault.py', 'solutions.py', 'legal.py', 'harness.py', 'platform.py', 'blog.py']:
    exec(open(name).read())
for path,content in pages.items():
    import os
    full=os.path.join(OUT,path); os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,'w').write(content); print('wrote',path,len(content))

# Shared header for pages outside the launch generator (Docs front door + generated doc articles).
_frag=header('docs')
open(os.path.join(OUT,'scripts','launch','site-header.fragment.html'),'w').write(_frag)
_dp=os.path.join(OUT,'docs','index.html')
if os.path.exists(_dp):
    _d=open(_dp).read()
    _d=re.sub(r'<!-- site-header:start -->.*?<!-- site-header:end -->','<!-- site-header:start -->\n'+_frag+'<!-- site-header:end -->',_d,flags=re.S)
    open(_dp,'w').write(_d); print('wrote docs/index.html header')

# Keep the catalog on the shared marketing layout whenever navigation changes.
subprocess.check_call([sys.executable, os.path.join(OUT, 'scripts', 'render-free-tools.py')])
