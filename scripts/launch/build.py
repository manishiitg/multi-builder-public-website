import subprocess, json, sys, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from partials import *
from blocks import *
from goals import *
from team_demo import team_demo
OUT=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
import tpl as _T
def fill(s, **kw):
    s=s.replace('{{SIGNUP}}',SIGNUP).replace('{{CAL}}',CAL).replace('{{GH}}',GH).replace('{{INSTALL}}',INSTALL)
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
ORG={"@type":"Organization","@id":"https://agentworkshq.com/#organization","name":"AgentWorks","legalName":"XTECH","description":"AgentWorks is a self-hosted platform for AI agents that a whole team shares, across Claude Code, Codex and other coding CLIs. A product of XTECH, a partnership firm in India.","foundingDate":"2025-12","address":{"@type":"PostalAddress","addressCountry":"IN"},"founder":{"@type":"Person","name":"Manish Prakash","sameAs":"https://in.linkedin.com/in/manishiitg"},"email":"manish@agentworkshq.com","url":"https://agentworkshq.com/","logo":"https://agentworkshq.com/assets/brand/agentworks-logo.svg","sameAs":[GH,"https://x.com/manish_iitg","https://in.linkedin.com/in/manishiitg"]}
SOFT={"@type":"SoftwareApplication","@id":"https://agentworkshq.com/#software","name":"AgentWorks","applicationCategory":"BusinessApplication","operatingSystem":"Web, macOS, Windows, Linux","description":"Self-hosted platform for AI agents. Build an agent with Claude Code, Codex or another AI tool, run it on your own server day and night, and let your team ask it, with approvals and Vault for keys.","url":"https://agentworkshq.com/","offers":[{"@type":"Offer","name":"Self-hosted installation"}]}

FAQ_HOME_TEAM=[
 ("What does AgentWorks do for our company?","It gives your company AI agents that a whole team shares. They carry long pieces of work that cross several teams, such as taking a big customer live, moving off an old system or closing an incident. They run day and night on your own servers. Each agent has one job, a goal and an owner in your company, and your people make the decisions."),
 ("Can't we do this with Claude Code or ChatGPT alone?","For work one person can finish in one chat, yes. AgentWorks is for work that takes days or weeks and crosses teams. The agent keeps the whole history, works when people are away, notices when one team&rsquo;s change breaks another team&rsquo;s plan, and asks the right person."),
 ("Which goal should we start with?","One that several teams work on, with a result you can count and one person who owns it. A big customer live on the agreed date, or every service off an old system by March, are good examples."),
 FAQ_NEED,
 FAQ_COST,
 FAQ_CARE,
 ("Do we have to change our tools?","No. Slack, Gmail, Google Docs, Sheets, Jira, Notion and your other tools stay where they are. The agents work inside them through connected tools and a real browser."),
 ("Can an agent send something without approval?","You decide. Gmail replies start as drafts for you to send, and Slack replies are drafted for you to approve unless you switch that chat to automatic. For anything else, such as a refund or a discount, you choose which steps need a person, and the agent asks and waits."),
 ("How do you handle security and privacy?","On your company's Linux server, Landlock and namespaces limit each agent to the folders its project is granted. On a person's own Mac, coding CLIs run with that person's own access, just as they do in Terminal. Admins decide which teams can use which tools, secrets live in Vault (Personal, Team, Project or Company), and there is no analytics or tracking in the app—nothing is sent to agentworkshq.com."),
 ("Which AI tools and models can we use?","Any AI tool or model your people already pay for: Claude Code, Codex, Cursor, Antigravity, Pi, Claude Cowork, or our own agent with any model (OpenAI, Anthropic, Gemini, open or self-hosted models). You can also run cross-model /review so one model audits another model's plan or reply before work moves forward."),
 ("How do we stop runaway agent loops and control spend?","Set a limit per message in an AgentWorks chat and a runaway turn pauses by itself: dollars or steps on API billing, steps on a subscription plan. Check quota bars and switch accounts in one click with /limits, and see every running thread in one Threads list, grouped into Your turn, Working and Earlier, with stuck ones flagged."),
]
HOME_PROCESSES=['golive','incident','migration','quality','countries','audit']
HOME_LINKS={'incident':('/solutions/engineering/','engineering'),'migration':('/solutions/engineering/','engineering'),'countries':('/solutions/marketing/','marketing')}
pages={}
body=open('home.body.html').read()
def home_look(h):
    """The homepage has its own look: home.css, after launch.css."""
    h=h.replace('<body>','<body class="home">')
    css=f'  <link rel="stylesheet" href="/launch.css?v={V}">\n'
    assert css in h
    return h.replace(css,css+f'  <link rel="stylesheet" href="/home.css?v={V}">\n')
pages['index.html']=home_look(head('AgentWorks - An AI Team for Your Company, on Your Own Servers','Online AI agents your team maintains and the whole company uses, from Slack, the web, Claude Code or Codex. They work across coding CLIs, day and night, on your own servers.','/',extra_ld=ld(ORG,{"@type":"WebSite","@id":"https://agentworkshq.com/#website","name":"AgentWorks","url":"https://agentworkshq.com/"},SOFT,faq_ld(FAQ_HOME_TEAM))))+header()+fill(body,FAQ=faq(FAQ_HOME_TEAM),PROCESSES=process_section(HOME_PROCESSES,links=HOME_LINKS),TEAM=team_demo(),CTA=cta())+footer()
for name in ['pricing.py', 'agents.py', 'notfound.py', 'brain.py', 'download.py', 'about.py', 'book.py', 'bullpen.py', 'vault.py', 'security.py', 'solutions.py', 'legal.py', 'harness.py', 'platform.py', 'ai_teammates.py', 'blog.py']:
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
