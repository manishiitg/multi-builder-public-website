# Legal pages: /privacy/, /terms/, /refunds/. Plain-language drafts; have them reviewed before taking payments.
COMPANY='XTECH'
CONTACT='manish@agentworkshq.com'
UPDATED='6 December 2026'
from partials import PAYPAL_SUBSCRIBE
BILLING_DATA=('payments are processed by PayPal. We receive your name, email and payment status, never your card or bank details.' if PAYPAL_SUBSCRIBE
  else 'payments are handled by our payment provider, which acts as merchant of record. We do not store card numbers.')
BILLING_VIA=('through PayPal as a recurring subscription, in US dollars; any taxes that apply are shown at checkout. You can cancel from your PayPal account or by emailing us' if PAYPAL_SUBSCRIBE
  else 'through our payment provider, which acts as merchant of record and may add applicable taxes')
REFUND_VIA=('through PayPal' if PAYPAL_SUBSCRIBE else 'through our payment provider')

def _legal(title, intro, sections):
    body=''.join(f'<h2>{h}</h2>{b}' for h,b in sections)
    return f'''  <main id="main">
    <section class="page-hero left legal-hero">
      <div class="wrap">
        <p class="kicker">Legal</p>
        <h1>{title}</h1>
        <p class="lede">{intro}</p>
        <p class="muted">Last updated {UPDATED}</p>
      </div>
    </section>
    <section class="section-tight">
      <div class="wrap"><div class="legal">
{body}
        <p class="legal-nav"><a href="/privacy/">Privacy Policy</a> · <a href="/terms/">Terms of Service</a> · <a href="/refunds/">Refund Policy</a></p>
      </div></div>
    </section>
  </main>
'''

PRIVACY=[
 ('Who we are', f'<p>AgentWorks is operated by {COMPANY}, a partnership firm registered in India ("we", "us"). This policy explains what personal data we handle when you visit agentworkshq.com, book a call with us, or use AgentWorks. Questions: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>'),
 ('The website', '<p>The website has no sign-up forms. Only if you click Accept on our cookie banner do we load X&rsquo;s (Twitter&rsquo;s) advertising pixel, which sets cookies so X can tell us when people who clicked our ads visit the site or copy the install command. Nothing from X loads before you accept, and you can change your choice at any time under <button type="button" class="footer-link-btn" data-aw-cookie-settings>Cookie settings</button>. To understand which pages are useful, we also use PostHog (hosted in the US) and Cloudflare Web Analytics in cookieless mode: they record page views, clicks and general information such as browser, device, country and the page that referred you. Nothing is stored on your device by those analytics, we do not record your screen, and we do not identify you. Visits are counted with a hash that changes daily, so we cannot follow you across days or sites. Our hosting provider processes standard request data (such as IP address and browser type) to serve and protect the site.</p>'),
 ('Booking a call', '<p>When you book a call, you do it through the appointment booking in Google Calendar, and Google receives the details you enter (such as your name and email) under its own privacy policy. We use those details only to prepare for and follow up on the call.</p>'),
 ('The AgentWorks app', '<p>If you run the AgentWorks app on your own computer or server, your workspace, files, secrets, login files and conversations stay on your machine. The app contains no analytics, telemetry or crash-reporting SDKs and sends nothing to agentworkshq.com (it contacts GitHub only to check for app updates and to load the public free-tools catalog without cookies or referrer).</p>'),
 ('Hosted AgentWorks', '''<p>When we host or operate AgentWorks for you, we process:</p>
<ul><li><b>Account data:</b> names, email addresses and roles of the people you invite.</li>
<li><b>Workspace data:</b> the projects, files, memory, logs and connected-tool data your agents work with. You own this data. We process it only to provide the service to you, as your processor.</li>
<li><b>Billing data:</b> {BILLING_DATA}</li></ul>
<p>We do not sell personal data, and we do not use your workspace data to train AI models.</p>'''),
 ('AI providers', '<p>AgentWorks runs AI agents on your own AI plan (for example Anthropic, OpenAI, Google or Cursor). Prompts and content your agents send to those providers are handled under your agreement with them and their policies.</p>'),
 ('Other service providers', '<p>We use a small number of providers to run the service, such as cloud hosting, website analytics (PostHog), email delivery, payment processing and the connectors you choose to enable (for example Slack, WhatsApp or Gmail). They process data only as needed to provide their part of the service.</p>'),
 ('Retention and deletion', '<p>We keep account and workspace data for as long as your account is active. After you cancel, you can export your data, and we delete it within 30 days unless the law requires us to keep it longer. Call notes are kept for as long as they are useful for our relationship with you.</p>'),
 ('Security', '<p>Secrets are encrypted and injected only at run time, agents run inside an operating-system sandbox (Linux Landlock limits agents to granted folders; macOS sandbox-exec protects AgentWorks&rsquo; own data folders and blocks app scripting while leaving the rest of your home folder reachable), and every run is logged. No system is perfectly secure, and we will tell you promptly if a breach affects your data.</p>'),
 ('Your rights', f'<p>You can ask us to access, correct, export or delete your personal data, or object to how we use it, by writing to <a href="mailto:{CONTACT}">{CONTACT}</a>. We respond within 30 days. You may also complain to your local data protection authority. For India, this includes your rights under the Digital Personal Data Protection Act, 2023.</p>'),
 ('Changes', '<p>If we change this policy in a way that matters, we will update the date above and, for customers, tell you by email before the change takes effect.</p>'),
]

TERMS=[
 ('Agreement', f'<p>These terms are an agreement between you (or the organization you represent) and {COMPANY}, India ("we", "us"), for AgentWorks services that we host or operate for you. By using the service you accept them. Enterprise customers may have a separate written agreement, which takes precedence where it differs.</p>'),
 ('The source code', '<p>The AgentWorks source code is open source under the MIT License (see LICENSE in the repository). Your use of the source code on your own machines or servers is governed by the MIT License, not by these terms.</p>'),
 ('The service', '<p>AgentWorks lets your team&rsquo;s AI agents work together, hand work to each other and to people, and run routine jobs, using your connected tools and your own AI plan. We onboard customers by hand and may change or improve features over time. We will not remove a core feature you are paying for without reasonable notice.</p>'),
 ('Your account', '<p>You are responsible for the accounts you create, for keeping credentials safe, and for what happens under your workspace. Tell us promptly if you suspect unauthorized access.</p>'),
 ('Your AI plan and connected tools', '<p>Agents run on AI subscriptions and API keys you provide, and act through tools you connect (such as Slack, WhatsApp, Gmail, MCP servers or websites). Those providers bill you directly and their terms apply to your use of them. You are responsible for having the right to connect them and to let agents act in them.</p>'),
 ('Agent actions and approvals', '<p>AI agents can make mistakes. You choose how much each agent or workflow may do on its own, and outward actions such as sending messages ask for your approval by default. You are responsible for reviewing outputs and for actions you approve or allow agents to take automatically.</p>'),
 ('Acceptable use', '<p>You must not use the service to break the law, infringe others\' rights, send spam, access systems without authorization, run security tests against targets you are not authorized to test, or harm the service or other customers. We may suspend a workspace that puts the service or others at risk, and will tell you why.</p>'),
 ('Your data', '<p>You own the data in your workspace. You give us permission to process it only to provide and support the service for you. Our <a href="/privacy/">Privacy Policy</a> explains how we handle it. You can export your data at any time while your account is active.</p>'),
 ('Fees and billing', '<p>Fees, if any, are set in your agreement with us. Prices can change with at least 30 days\' notice before your next billing period, unless your agreement says otherwise. Refunds are covered by our <a href="/refunds/">Refund Policy</a>.</p>'),
 ('Cancellation and termination', '<p>You can cancel at any time and keep access until the end of the paid period. We may terminate for material breach of these terms if it is not fixed within 14 days of notice. After termination, you can export your data for 30 days, after which we delete it.</p>'),
 ('Warranties', '<p>We provide the service with reasonable skill and care. Beyond that, and to the extent the law allows, the service is provided "as is", without warranties that it will be uninterrupted, error-free or that agent outputs will be accurate or achieve a particular result.</p>'),
 ('Liability', '<p>To the extent the law allows, neither side is liable for indirect or consequential losses, lost profits or lost data, and our total liability under these terms is limited to the fees you paid us in the 12 months before the claim. Nothing limits liability that cannot be limited by law.</p>'),
 ('Governing law', '<p>These terms are governed by the laws of India, and the courts of India have exclusive jurisdiction over any dispute, except where the law of your country gives you the right to bring a claim locally.</p>'),
 ('Changes and contact', f'<p>We may update these terms and will give customers at least 30 days\' notice of material changes by email. Questions: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>'),
]

REFUNDS=[
 ('Your agreement', f'<p>AgentWorks is provided under an agreement with each customer. Refunds, cancellation and termination follow the terms in that agreement. Questions: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>'),
 ('Your AI plan', '<p>Your AI subscription or API usage (for example with Anthropic, OpenAI, Google or Cursor) is billed by that provider, not by us, so refunds for it are handled under their policy.</p>'),
]

_TOK={'{BILLING_DATA}':BILLING_DATA,'{BILLING_VIA}':BILLING_VIA,'{REFUND_VIA}':REFUND_VIA}
def _fill(sections):
    out=[]
    for h,b in sections:
        for k,v in _TOK.items(): b=b.replace(k,v)
        out.append((h,b))
    return out
PRIVACY,TERMS,REFUNDS=_fill(PRIVACY),_fill(TERMS),_fill(REFUNDS)

for slug,title,intro,sections,desc in [
 ('privacy','Privacy Policy','What personal data AgentWorks handles, why, and your choices.',PRIVACY,'How AgentWorks handles personal data on the website, in the AgentWorks app and in custom deployments.'),
 ('terms','Terms of Service','The terms for using AgentWorks services that we host or operate for you.',TERMS,'Terms of Service for hosted AgentWorks services, operated by XTECH.'),
 ('refunds','Refund Policy','How refunds and cancellation work.',REFUNDS,'AgentWorks refund policy: refunds, cancellation and termination follow your agreement; AI provider usage is billed by the provider.'),
]:
    path=f'/{slug}/'
    LD={"@type":"WebPage","name":f"AgentWorks {title}","url":"https://agentworkshq.com"+path,"isPartOf":{"@id":"https://agentworkshq.com/#website"}}
    pages[f'{slug}/index.html']=head(f'{title} - AgentWorks',desc,path,extra_ld=ld(LD))+header()+_legal(title,intro,sections)+footer()
