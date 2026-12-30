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


# Masked company keys, on /security/ and /vault/. An admin switches a key to masked; ordinary keys are the default.
def masked_keys(more=''):
    return f'''    <section class="join" id="masked-keys">
      <div class="wrap">
        <h2 class="hd">Masked keys: agents use them without seeing them</h2>
        <p class="lede">An admin can mask any company key that signs in to a web service. The agent gets a stand-in, and the real key stays on your server.</p>
        <ol>
          <li><h3>The agent gets a stand-in</h3><p>It stops working after two hours, or at once when you change the key or who may use it.</p></li>
          <li><h3>Your server checks the request</h3><p>May this person use the key? Is this website on its list? Is it only a look-up, if that is all you allow?</p></li>
          <li><h3>Your server adds the real key</h3><p>Only for the websites you listed. A request to any other website is refused.</p></li>
          <li><h3>The answer comes back clean</h3><p>If the website repeats the key, it is blacked out. The request is recorded, also when it was refused.</p></li>
        </ol>{more}
      </div>
    </section>
'''
