# Talk to your agents on WhatsApp

**What you'll do:** link your phone once with a QR code, then choose which WhatsApp chats an agent listens to.

WhatsApp works in the Mac app, and on your company's server when the person who runs it has switched it on. The agents are the same ones you use in the app, with the same files, tools and rules.

## Steps

1. **Link your phone.** Ask your agent to connect WhatsApp. A QR code appears. On your phone open WhatsApp → Linked Devices → Link a device, and scan it.
2. **Choose the chats.** An agent sees nothing until you ask it to listen. Say "Listen to my own WhatsApp chat" to write to it from your phone, or "Listen to the Orders group and tell me when a delivery is late".
3. **Write to it.** In WhatsApp, open the chat with yourself and ask "What did you finish today?" The answer comes back in the same chat.
4. **Decide who sends the replies.** In every other chat, the agent's replies wait for your approval, unless you tell it to answer by itself.

## FAQs

**How do we switch WhatsApp on for our server?**
Set `WHATSAPP_ENABLED=true` on the server and restart AgentWorks. Then each person links their own phone there. A phone linked in the Mac app is not linked on the server, so scan the code once more.

**What can an agent read?**
Only the chats you asked it to listen to: a group, a person, a channel or your own chat. Nothing else in your WhatsApp reaches it.

**Can my teammates use my link?**
Each person links their own phone. If you share an agent, the people who work on it with you can also use your WhatsApp through it. People who only ask it can't.

**What happens when my Mac is off?**
An agent on your Mac answers when the Mac is back on. For work that runs around the clock, put the agent online and use WhatsApp on your server, Slack or the web.

**Do voice messages work?**
Yes, when the speech model is installed on that Mac or server. Without it, the agent sees that a voice message came in, but not what was said.

**How do I disconnect?**
Ask your agent to disconnect WhatsApp, or remove the device in WhatsApp → Linked Devices. This unlinks your phone from all your projects on that Mac or server.

*Need help? [Book a call](https://agentworkshq.com/book/) and we'll link WhatsApp with you.*
