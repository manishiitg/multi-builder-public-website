"""Generate 1200x630 social images for the launch pages: python3 scripts/launch/og.py (needs Playwright via NODE_PATH)."""
import os, subprocess, json, tempfile, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
_CAT=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'catalog.json')))
N_AGENTS=len(_CAT['crew'])
CARDS=[  # file, line 1, line 2, rows (what, state); a row starting with * is the agent asking a person
 ('agentworks-home-og.jpg','An AI team','for your company.',[('Customer go-live','5 teams'),('System migration','32 of 46 moved'),('Quality problem','Cause found'),('*Incident','Needs your yes')]),
 ('agentworks-product-og.jpg','From one laptop','to the whole company.',[('Teach it','On your laptop'),('Run it','On your server'),('Share it','Web and Slack'),('*Decide','Your people')]),
 ('agentworks-agents-og.jpg',f'{N_AGENTS} premade agents','to start from.',[('Invoice chasing','Finance'),('Sales follow-up','Sales'),('Support replies','Support'),('Store operations','Shopify')]),
 ('agentworks-pricing-og.jpg','Start with','one goal.',[('Install it','On your laptop'),('Set one goal','You choose'),('Put it online','On your server'),('Share it','Whole company')]),
 ('agentworks-404-og.jpg','This page isn&rsquo;t here.','',[]),
]
CSS=open(os.path.join(ROOT,'assets','fonts','fonts.css')).read().replace('url("','url("file://'+os.path.join(ROOT,'assets','fonts')+'/')
TPL='''<!doctype html><html><head><meta charset="utf-8"><style>{css}
*{{box-sizing:border-box;margin:0}} body{{width:1200px;height:630px;background:#f4f1ea;font-family:"Space Grotesk";color:#181715;position:relative;overflow:hidden}}
.brand{{position:absolute;left:60px;top:48px;display:flex;align-items:center;gap:14px;font-weight:700;font-size:30px}} .brand img{{width:44px;height:44px}}
h1{{position:absolute;left:60px;top:150px;width:{cw}px;font-size:{fs}px;line-height:1.02;letter-spacing:-.045em;font-weight:700}}
.foot{{position:absolute;left:60px;bottom:48px;font-size:24px}}
.art{{position:absolute;right:56px;top:112px;width:440px;display:grid;gap:14px}}
.art p{{display:flex;justify-content:space-between;align-items:center;padding:24px 24px;background:#fffdf8;border:1.5px solid rgba(24,23,21,.18);border-radius:18px;font-size:21px}}
.art b{{font-weight:700}} .art p.ai{{background:#fde8e2;border-color:#e85d3f;color:#c24124}}
</style></head><body><div class="brand"><img src="file://{logo}">AgentWorks</div><h1>{t}</h1>{art}<p class="foot">agentworkshq.com</p></body></html>'''
tmp=tempfile.mkdtemp(); jobs=[]
for f,t1,t2,rows in CARDS:
    art='<div class="art">'+''.join(f'<p{" class=ai" if n[0]=="*" else ""}><b>{n.lstrip("*")}</b><span>{s}</span></p>' for n,s in rows)+'</div>' if rows else ''
    html=TPL.format(css=CSS,logo=os.path.join(ROOT,'assets','brand','agentworks-logo.svg'),t=f'{t1} {t2}',art=art,cw=(610 if rows else 1072),fs=78)
    hp=os.path.join(tmp,f+'.html'); open(hp,'w').write(html); jobs.append([hp,os.path.join(ROOT,'assets','og',f)])
js='''const {launchHeadlessChromium}=require(%s);(async()=>{const b=await launchHeadlessChromium();const p=await b.newPage({viewport:{width:1200,height:630}});for(const [h,o] of %s){await p.goto('file://'+h);await p.waitForTimeout(300);await p.screenshot({path:o,type:'jpeg',quality:86});console.log('og',o.split('/').pop())}await b.close()})();'''%(json.dumps(os.path.join(ROOT,'scripts','playwright-launch.js')),json.dumps(jobs))
jp=os.path.join(tmp,'og.cjs'); open(jp,'w').write(js)
subprocess.run(['node',jp],check=True)
