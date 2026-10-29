# Commands

Type these in the input box. `<angle brackets>` are required and `[square brackets]` are optional. Click **?** next to Send to see this list in the app.

**Any command not listed here is sent to the IRC server as-is.** Server-specific commands (`/knock`, `/silence`, `/help` on many networks, …) still work.

## Channels

| Command | Does |
|---|---|
| `/join <#channel> [key]` (`/j`) | Join a channel |
| `/part [#channel] [reason]` (`/leave`) | Leave a channel |
| `/topic <text>` | Set the channel topic |
| `/invite <nick>` | Invite someone to the current channel |
| `/list` | Open the network's channel list |
| `/kick <nick> [reason]` | Kick someone |
| `/ban <nick>` | Ban someone by host (`*!*@host`) |
| `/mode <target> [modes]` | Set or show channel/user modes |
| `/op` `/deop` `/voice` `/devoice` `/halfop` `/dehalfop` `/admin` `/deadmin` `/owner` `/deowner` `<nick>` | Give or take a channel status |
| `/voiceall [#channel]` | Voice everyone who has no status yet |

## Messages

| Command | Does |
|---|---|
| `/msg <nick> <text>` (`/privmsg`) | Send a private message |
| `/query <nick>` (`/q`) | Open a private message window |
| `/notice <nick> <text>` | Send a notice |
| `/me <text>` (`/action`) | Send an action (`* yournick waves`) |
| `/ctcp <nick> <command>` | Send a CTCP request (VERSION, PING, TIME…) |
| `/paste <text>` | Share text as a paste link |
| `/e2e …` | Encrypted private messages. See [Encrypted Messages](Encrypted-Messages) |

## You and other users

| Command | Does |
|---|---|
| `/nick <newnick>` | Change your nickname |
| `/away [message]` | Set away (no message clears it) |
| `/whois <nick>` / `/whowas <nick>` | Look someone up |
| `/who <mask>` | WHO query |
| `/ignore <nick or mask>` | Hide someone (nick or `*!*@host`) |
| `/unignore <nick or mask>` | Stop ignoring |
| `/ignores` (`/ignorelist`) | Open the ignore list manager |

## Services

| Command | Sends to |
|---|---|
| `/ns <command>` (`/nickserv`) | NickServ, e.g. `/ns register <password> <email>` |
| `/cs <command>` (`/chanserv`) | ChanServ, e.g. `/cs op #channel` |
| `/ms` `/os` `/bs` `/hs` | MemoServ, OperServ, BotServ, HostServ |
| `/id <password>` (`/identify`) | Identify to NickServ |

If a network names its services differently, set the names in the server's **Services** tab ([Adding a Network](Adding-a-Network#services-tab)).

## Server information

`/stats [type]`, `/map`, `/links`, `/info`, `/lusers`, `/time`, `/version`, `/trace`

## IRC operators

`/oper <user> <password>`, `/kill <nick> [reason]`, `/wallops <text>`, `/globops <text>`, `/rehash [server|-flags]`

There are more oper actions in the right-click menus on a network and on a nick.

## Other

| Command | Does |
|---|---|
| `/raw <line>` (`/quote`) | Send a raw IRC line |
| `/clear` | Clear the current window |
| `/clearall` | Clear every window on this network |
| `/insult [-s] <nick>` | Random insult (`-s` = spicy) |
| `/hueg`, `/block`, `/gradient`, … | Big text art. See [Text Art](Text-Art) |
