# Install the Mac app

**What you'll do:** paste one line in Terminal, open AgentWorks and connect the AI tools you already have.

## Before you start

- A Mac with Apple Silicon or Intel.
- An AI plan or model you already use: Claude Code, Codex, Cursor, Antigravity, Pi, or an API key.

## Steps

1. **Open Terminal** and paste this line, then press Return: `curl -fsSL https://agentworkshq.com/install.sh | bash`
2. **Wait for the app to open.** The script installs AgentWorks.app and the `agentworks` command.
3. **Check your AI tools.** The app finds the coding CLIs on your Mac by itself. You can also import the MCP servers you already use.

If you have Node.js, `npx --yes @manishiitg/agentworks` does the same.

## Questions

**Why Terminal and not a download button?**
The Mac app is not notarized by Apple yet, so macOS shows a warning for copies downloaded in a browser. Installing from Terminal avoids that warning. Notarization is on the roadmap.

**Can I read the script first?**
Yes. [Open the install script](https://raw.githubusercontent.com/manishiitg/agentworks-releases/main/install.sh) and read it before you run it. Every version is on the [releases page](https://github.com/manishiitg/agentworks-releases/releases).

**How do I update?**
Use Check for Updates in the app, or run the same line again.

**How do I set up a server for the whole company?**
Use one command on Ubuntu or Debian Linux. See [the server install](https://agentworkshq.com/download/#server).

*Need help? [Book a call](https://agentworkshq.com/book/) and we'll go through the setup with you.*
