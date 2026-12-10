# /download/: how to get the app (macOS Apple Silicon + Intel) or self-host on Linux.
# The macOS installer lives in the product repo; agentworkshq.com/install.sh redirects to it (_redirects).
INSTALL_CMD='curl -fsSL https://agentworkshq.com/install.sh | bash'
NPX_CMD='npx --yes @manishiitg/agentworks'
SERVER_CMD='curl -fsSL https://raw.githubusercontent.com/manishiitg/agentworks/main/deploy/server/install.sh | sudo bash'
FAQ_DOWNLOAD=[
 ("Is AgentWorks a free, open-source platform my team can self-host?","Yes. AgentWorks is an open-source team AI workspace under the MIT License. You can install the Mac app or self-host the Team server on your own Linux machine for free, using the AI plans you already pay for. If you want help, we also offer a four-week done-with-you rollout."),
 ("Does the app send analytics or tracking home?","No. There is no analytics, tracking, or crash-reporting SDK in the app, and nothing is sent to agentworkshq.com. The desktop app only checks GitHub for new releases, and your login files stay on your machine unless you explicitly move them to your own server."),
 ("Why install from Terminal instead of a browser download link?","The macOS build is not notarized by Apple yet, so macOS Gatekeeper flags copies downloaded in a browser. Installing with curl (or npx) avoids the flag, and you can inspect the script before running it. Notarization is on the roadmap."),
 ("Does it work on Intel Macs, Linux, or Windows?","The Mac app supports both Apple Silicon (arm64) and Intel (x64) Macs. For teams or other machines, install the AgentWorks server on any Ubuntu or Debian x86_64 Linux VM with one command and open it from any browser. A native Windows app is not available yet."),
 ("What else do I need?","Any AI plan or model you already use—Claude Code, Codex, Cursor, Antigravity, Pi, or an API key for OpenAI, Anthropic, Gemini or self-hosted models. The app finds installed CLIs automatically and lets you import existing MCP servers."),
 ("Do I need to reinstall for updates?","No. Use Check for Updates in the app, or run the same install command again."),
]
download_body=f'''  <main id="main">
    <section class="page-hero left">
      <div class="wrap">
        <p class="kicker">Download &amp; Self-Host &middot; macOS &amp; Linux</p>
        <h1>Get AgentWorks. <span class="dim">On your Mac or Linux server.</span></h1>
        <p class="lede">Evaluate locally on macOS or stand up a company Linux server in one command. Open source under the MIT License, OS-sandboxed, with no analytics or tracking in the app.</p>
      </div>
    </section>

    <section class="section-tight" id="mac">
      <div class="wrap">
        <div class="dl-card reveal">
          <p class="dl-k">macOS &middot; Apple Silicon &amp; Intel</p>
          <p class="dl-step">Open <b>Terminal</b>, paste this line and press Return:</p>
          <div class="dl-cmd"><code id="install-cmd">{INSTALL_CMD}</code><button type="button" class="btn btn-primary btn-sm" data-copy="install-cmd">Copy</button></div>
          <p class="dl-note">Already have Node.js? Run <code>{NPX_CMD}</code> instead. Installs <b>AgentWorks.app</b> and the <code>agentworks</code> CLI, then opens the app. <a href="https://raw.githubusercontent.com/manishiitg/agentworks/main/install.sh" target="_blank" rel="noreferrer">Read the script</a> &middot; <a href="{GH}/releases" target="_blank" rel="noreferrer">All releases</a></p>
        </div>
      </div>
    </section>

    <section class="section-tight" id="server">
      <div class="wrap">
        <div class="dl-card reveal">
          <p class="dl-k">Linux server &middot; Ubuntu / Debian (x86_64) &middot; 24/7 Team workspace</p>
          <p class="dl-step">Run on any AWS, GCP, Hetzner or on-prem VM to set up HTTPS, an admin account and your team&rsquo;s accounts:</p>
          <div class="dl-cmd"><code id="server-cmd">{SERVER_CMD}</code><button type="button" class="btn btn-primary btn-sm" data-copy="server-cmd">Copy</button></div>
          <p class="dl-note">Your team opens it from any browser or connects their Mac apps to join shared Teams and run 24/7 online agents. <a href="{GH}/blob/main/deploy/README.md" target="_blank" rel="noreferrer">Deployment docs</a> &middot; <a href="{GH}" target="_blank" rel="noreferrer">GitHub repo</a></p>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head reveal">
          <p class="kicker">Other ways to start</p>
          <h2>Run it yourself, <span class="dim">or set up your first team with us.</span></h2>
        </div>
        <ul class="control">
          <li class="reveal"><h3>Run from source</h3><p>Clone the MIT repository on GitHub and start locally with <code>./run_agentworks</code> (Go 1.26+ and Node.js 22+).</p><p><a href="{GH}#run-from-source" target="_blank" rel="noreferrer">Run from source guide</a></p></li>
          <li class="reveal"><h3>Done-with-you team setup</h3><p>In four weeks we deploy AgentWorks on your servers, connect your tools in Team kit and Vault, and build your first team&rsquo;s agents with your people.</p><p><a href="/pricing/">See how we work</a></p></li>
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap faq-grid">
        <div class="reveal">
          <p class="kicker">FAQ</p>
          <h2 class="h2">Installing, <span class="dim">answered.</span></h2>
        </div>
        <div class="faq">
          {faq(FAQ_DOWNLOAD)}
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="wrap">
        <h2>Want us to set up your first team with you? <span class="dim">We do it in four weeks.</span></h2>
        <p>Your servers, your tools, your approval rules&mdash;handed over for your team to run.</p>
        <div class="cta-actions">
          <a class="btn btn-primary" href="{SIGNUP}" target="_blank" rel="noreferrer">Book a call</a>
          <a class="btn btn-ghost" href="/pricing/">How we work</a>
        </div>
      </div>
    </section>
  </main>
'''
DL_LD={"@type":"WebPage","name":"Download and Self-host AgentWorks","url":"https://agentworkshq.com/download/","isPartOf":{"@id":"https://agentworkshq.com/#website"}}
pages['download/index.html']=head('Download & Self-host AgentWorks - Mac App & One-Command Linux Server (MIT)','Install AgentWorks on macOS (Apple Silicon & Intel) or self-host on any Linux server with one command. MIT open source, OS-sandboxed, no analytics or tracking in the app.','/download/',extra_ld=ld(DL_LD,BC('Download','/download/'),faq_ld(FAQ_DOWNLOAD)))+header()+download_body+footer()
