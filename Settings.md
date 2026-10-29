# Settings

Open **Settings** from the button at the bottom of the sidebar. Most settings follow your account, so they apply on every device you sign in on.

## Display

![Display settings](images/settings/1-display.png)

- **Timestamps** (and whether they're on the left or right), **join/part messages**, and **coloured nicknames** (with a choice of palette).
- **Image preview** and **URL preview** show pictures and link cards inline.
- **Show raw server lines** is for debugging. It shows the IRC protocol itself.
- **Typing indicators**: *Show when others are typing* is on by default. *Let others see when I'm typing* is off until you turn it on. These only work on networks with IRCv3 message tags.
- **Chat buffer**: whether to load stored history into channels, and how many lines to load at a time (10–1000).

## Message filtering

![Message filtering](images/settings/2-message-filtering.png)

Hide server notices, command output (WHOIS, CTCP replies) or mode changes from the active window.

On the **desktop app** this tab also has desktop notifications for private messages and highlights, a sound, taskbar flashing, and tray behaviour (minimise or close to tray). On **Android** it has push notifications for private messages and highlights, an option to show the message text in them, and "Stay connected in the background".

## Theme

![Theme editor](images/settings/3-theme.png)

Pick a **preset** with one click (Nord, Dracula, Gruvbox Dark, One Dark, Monokai, Solarized Dark, Tokyo Night, Catppuccin Mocha, GitHub Dark, Slack, Ayu Dark, Interdome), then adjust any colour, the font family, the font size and the line height.

## Privacy

![Privacy settings](images/settings/4-privacy.png)

**Disable message logs**: nothing you receive is stored on Injected's servers. You'll only see messages that arrive while a window is open, and channels start empty after a reconnect.

## Moderation (auto kick/ban)

![Moderation settings](images/settings/5-moderation.png)

For channel operators. Add a rule with a phrase (or regex) to match and choose what happens: kick, ban, or both. Pick the ban mask type (host, ident + host, nick + host, domain, or a /24 or /16 subnet) and give a reason. Rules only fire in channels where you have op status (`@`, `~`, `&` or `%`).
