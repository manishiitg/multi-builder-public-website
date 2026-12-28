from partials import *
import html as H

# An item is (question, answer) or (question, answer, link text, link address).
def faq(items, heading=None):
    out=[]
    for i,(q,a,*link) in enumerate(items):
        tab='' if link and link[1].startswith('/') else ' target="_blank" rel="noreferrer"'
        more=f' <a href="{H.escape(link[1])}"{tab}>{H.escape(link[0])}</a>' if link else ''
        out.append(f'<details{" open" if i==0 else ""}><summary>{H.escape(q)}</summary><p>{H.escape(a)}{more}</p></details>')
    return '\n          '.join(out)

def faq_ld(items):
    import json
    return json.dumps({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a+(f" {link[0]}: {'https://agentworkshq.com' if link[1].startswith('/') else ''}{link[1]}" if link else "")}} for q,a,*link in items]}, ensure_ascii=False, indent=2)

