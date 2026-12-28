# /download/: how to get the app (macOS Apple Silicon + Intel) or self-host on Linux.
# Public installers and releases live in manishiitg/agentworks-releases; agentworkshq.com/install.sh redirects there (_redirects).
INSTALL_CMD='curl -fsSL https://agentworkshq.com/install.sh | bash'
NPX_CMD='npx --yes @manishiitg/agentworks'
SERVER_CMD='curl -fsSL https://raw.githubusercontent.com/manishiitg/agentworks-releases/main/server-install.sh | sudo bash'
FAQ_DOWNLOAD=[
 ("Can my company run AgentWorks on its own servers?","Yes. Install the Mac app to build agents, and put the AgentWorks server on your own Ubuntu or Debian Linux machine, in your cloud or your office, using the AI plans you already pay for."),
 ("Does the app send analytics or tracking home?","No. There is no analytics, tracking, or crash-reporting SDK in the app, and nothing is sent to agentworkshq.com. The desktop app only checks GitHub for new releases, and your login files stay on your machine unless you explicitly move them to your own server."),
 ("Does it work on Intel Macs, Linux, or Windows?","Yes. The Mac app runs on Apple Silicon and Intel Macs, and there are apps for 64-bit (x64) Windows and Linux computers. On Windows, download the file that starts with AgentWorks-Setup and open it. It is not code-signed yet, so Windows asks before it runs. On Ubuntu or Debian, download and install the .deb file. There is also an AppImage for Linux. For a whole team, install the AgentWorks server on an Ubuntu or Debian x86_64 machine with one command and open it from any browser.","Get the Windows or Linux app from the latest release",f"{GH_RELEASES}/releases/latest"),
 ("What else do I need?","Any AI plan or model you already use—Claude Code, Codex, Cursor, Antigravity, Pi, or an API key for OpenAI, Anthropic, Gemini or self-hosted models. The app finds installed CLIs automatically and lets you import existing MCP servers."),
 ("Do I need to reinstall for updates?","No. Use Check for Updates in the app. On a Mac you can also run the same install command again."),
]
download_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <h1>Get AgentWorks. <span class="dim">On your Mac or Linux server.</span></h1>
        <p class="lede">Install the Mac app to build agents, or set up your company&rsquo;s own server with one command. There is no analytics or tracking in the app.</p>
      </div>
    </section>

    <section class="section-tight" id="mac">
      <div class="wrap">
        <div class="dl-card reveal">
          <p class="dl-k">macOS &middot; Apple Silicon &amp; Intel</p>
          <p class="dl-step">Open <b>Terminal</b>, paste this line and press Return:</p>
          <div class="dl-cmd"><code id="install-cmd">{INSTALL_CMD}</code><button type="button" class="btn btn-primary btn-sm" data-copy="install-cmd">Copy</button></div>
          <p class="dl-note">Already have Node.js? Run <code>{NPX_CMD}</code> instead. Installs <b>AgentWorks.app</b> and the <code>agentworks</code> CLI, then opens the app. <a href="https://raw.githubusercontent.com/manishiitg/agentworks-releases/main/install.sh" target="_blank" rel="noreferrer">Read the script</a> &middot; <a href="/docs/guides/install-mac/">Install guide</a> &middot; <a href="{GH_RELEASES}/releases" target="_blank" rel="noreferrer">All releases</a></p>
        </div>
      </div>
    </section>

    <section class="section-tight" id="server">
      <div class="wrap">
        <div class="dl-card reveal">
          <p class="dl-k">Linux server &middot; Ubuntu / Debian (x86_64) &middot; 24/7 Team workspace</p>
          <p class="dl-step">Run on any AWS, GCP, Hetzner or on-prem VM to set up HTTPS, an admin account and your team&rsquo;s accounts:</p>
          <div class="dl-cmd"><code id="server-cmd">{SERVER_CMD}</code><button type="button" class="btn btn-primary btn-sm" data-copy="server-cmd">Copy</button></div>
          <p class="dl-note">Your team opens it from any browser or connects their Mac apps to join shared Teams and run 24/7 online agents. <a href="https://raw.githubusercontent.com/manishiitg/agentworks-releases/main/server-install.sh" target="_blank" rel="noreferrer">Read the server script</a> &middot; <a href="/docs/">Setup guides</a> &middot; <a href="/vault/">Security architecture</a></p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <h2>Your servers. <span class="dim">Your first goal.</span></h2>
        </div>
        <ul class="control is-two">
          <li class="reveal"><h3>On your own server</h3><p>Deploy inside your own AWS, GCP, Hetzner, or on-prem Linux infrastructure with Vault for secrets and agents limited to their granted folders.</p><p><a href="/vault/">Read the security details</a></p></li>
          <li class="reveal"><h3>Start with one goal</h3><p>Choose a goal, build the agent in the coding CLI you already use, put it online and share it with your team.</p><p><a href="/pricing/">See how to start</a></p></li>
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <h2 class="h2">Questions</h2>
        </div>
        <div class="faq">
          {faq(FAQ_DOWNLOAD)}
        </div>
      </div>
    </section>

{cta('Questions before you install?','Book 30 minutes and we will go through your setup and security questions.',install=False)}  </main>
'''
DL_LD={"@type":"WebPage","name":"Download and Self-host AgentWorks","url":"https://agentworkshq.com/download/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
pages['download/index.html']=head('Download & Self-Host AgentWorks - Mac App & Linux Server','Install AgentWorks on macOS (Apple Silicon & Intel) or on your own Ubuntu/Debian Linux server, with no analytics or tracking in the app.','/download/',extra_ld=ld(DL_LD,BC('Download','/download/'),faq_ld(FAQ_DOWNLOAD)))+header()+download_body+footer()
