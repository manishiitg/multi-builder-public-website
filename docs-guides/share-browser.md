# Let your agent use a browser

**What you'll do:** give your agent a browser, either its own or your signed-in Chrome or Edge, and know exactly what it can see.

The agent reads pages as text and screenshots, clicks and types as you would, and shows its work in the chat.

## The kinds

| | Its own browser | Your Chrome or Edge |
|---|---|---|
| Where it runs | On your Mac, or on your server for online agents | On your own computer, in your own profile |
| Your logins | It signs in where you ask it to | It uses pages you've already signed in to |
| Works with | Any agent | Agents on your computer. Online agents use the server's browser |
| Best for | Routine browsing the agent does alone | Sites where you're already logged in |

## Steps: connect your own Chrome or Edge

1. **Open the Browser panel.** In your project on your computer, open Browser and choose **Connect browser**.
2. **Install the extension.** Download Browser Bridge from that screen and unzip it. In Chrome open `chrome://extensions` (in Edge, `edge://extensions`), turn on **Developer mode**, choose **Load unpacked**, and pick the unzipped folder.
3. **Connect it.** Choose **Connect browser** in AgentWorks. A setup tab opens; open Browser Bridge there and continue. You do this once, and it reconnects by itself.
4. **Let it work.** The agent opens its own tabs. To point it at a page you already have open, choose the project in the extension and press **Share this tab**.
5. **Disconnect any time.** The extension can disconnect one project or the whole browser.

## FAQs

**What exactly can it see?**
Only shared tabs and the ones it opened itself. Their contents and screenshots go to your AgentWorks project so the agent can do the task.

**How does it sign in without seeing my password?**
Save the password as a key and ask the agent to use it by name. AgentWorks fills in the value, and it doesn't appear in the chat.

**It stopped working. What happened?**
Open Chrome or Edge on that computer and it reconnects. If it doesn't, choose **Connect browser** again.

**Can I take over in the middle?**
Yes. You can click and type in the Browser panel while the agent works. It checks the page again before going on.

*Need help? [Book a call](https://calendar.google.com/calendar/appointments/schedules/AcZssZ1IrGuhEQLUL5dEFGm4OWRJvz5M0KOaizd2SH2-oadqBESndvBRGq8s1MF41uOI931Xu1NrhfZu) and we'll set up browser sharing with you.*
