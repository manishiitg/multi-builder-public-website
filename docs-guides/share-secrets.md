# Share API keys and logins without pasting them in chat

**What you'll do:** save a key once, choose who can use it, and let agents use it by name without showing the value.

Every project has a **Secrets** list. It shows names only, in three groups: yours, your company's, and the ones for this project only. An agent gets the value when it runs something; the app never shows it to the people using the agent.

## Which kind to use

| Kind | Who can use it | Who adds it |
|---|---|---|
| Yours | You, in the projects you choose | You |
| This project only | Agents in this project | The project's owner |
| Company | Everyone, or the Teams an administrator chooses | An administrator |

## Steps

1. **Save the key.** Open Secrets in your project and add it, with a clear name such as `CRM_API_KEY`. You can also ask the agent "I need to add a key", and it opens the right place for you. Don't paste the value into the chat.
2. **For the whole company, use a company key.** An administrator opens Organization → Vault → Keys, adds the key, and chooses the Teams that may use it.
3. **Use it by name.** Ask the agent to "use CRM_API_KEY to pull this week's deals". Scripts read it as `SECRET_CRM_API_KEY`, and in the browser the agent types `$SECRET_CRM_API_KEY` without seeing the password in the chat.
4. **Replace it when it changes.** Save the new value under the same name and everything that uses it keeps working. Rotate the key with its provider too: Vault can't switch off the old one for you.

## FAQs

**Can teammates see the value?**
Not in the app. They see the name. An agent does receive the value when it runs, so give a key only to people you would trust to use it.

**I share my agent. Can people who ask it use my keys?**
The agent can use the apps and keys you connected while it answers them. They never see the values. If a key shouldn't be used for other people's questions, don't connect it to an agent you share.

**I removed someone. Is it instant?**
New uses stop right away. A value already handed to a running job can't be recalled, so if a key may have leaked, rotate it with its provider.

**Does this cover connected tools too?**
Administrators choose which Teams can use each company tool in the same way, and calls are logged.

*Need help? [Book a call](https://calendar.google.com/calendar/appointments/schedules/AcZssZ1IrGuhEQLUL5dEFGm4OWRJvz5M0KOaizd2SH2-oadqBESndvBRGq8s1MF41uOI931Xu1NrhfZu) and we'll set up shared keys with you.*
