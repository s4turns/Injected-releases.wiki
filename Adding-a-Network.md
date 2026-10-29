# Adding a Network

A "network" (or "server") is an IRC network such as Libera.Chat or EFnet. Free accounts can add **2 networks**, and Pro accounts can add as many as they like (see [Plans and ZNC](Plans-and-ZNC)).

Click the **+** next to the INJECTED heading at the top of the sidebar:

![Add server button](images/adding-a-network/0-empty.png)

The **Connect to Server** dialog has four tabs. For most networks, you only need the first one.

## Connection tab

![Connection tab](images/adding-a-network/1-connection.png)

1. **Quick Select**: pick a well-known network and the name, host, port and TLS are filled in for you. The presets include Libera.Chat, EFnet, OFTC, IRCnet, QuakeNet, Undernet, DALnet, Rizon, Snoonet, SuperNets and more. To connect somewhere else, skip this and type the **Host** yourself.
2. **SSL/TLS**: leave this on whenever the network supports it. Ticking it switches the port between **6697** (TLS) and **6667** (plain text).
   **Accept invalid SSL certificates** is only for self-signed servers such as your own ZNC. Leave it off otherwise.
3. **Nickname**: the nick other people will see. **Username** (your ident) defaults to the nickname. **Real Name** is shown in `/whois`.
4. Click **Connect**.

The "ZNC backend" option is a Pro feature. See [Plans and ZNC](Plans-and-ZNC).

## Auth tab: log in to your nick automatically

![Auth tab](images/adding-a-network/2-auth.png)

If you've registered your nick with NickServ, put the **account name and password in SASL Username / SASL Password**. Injected then logs you in before you even join a channel, so you get your cloak, and channels that only allow identified users let you in. SASL PLAIN and EXTERNAL are supported.

The **Server Password** field (for bouncers) is available on Pro.

## Auto tab: channels and startup

![Auto tab](images/adding-a-network/3-auto.png)

1. **Keep my nickname**: if your nick is taken when you connect, Injected watches for it and takes it back as soon as it's free. **Auto-connect on startup** is on by default.
2. **Auto-join Channels**: a comma-separated list, e.g. `#linux, #injected`. These are joined every time you connect.
3. **Perform Commands**: commands sent right after connecting, one per line, e.g. `/msg NickServ IDENTIFY password` on networks without SASL, or `/mode yournick +x`.

**Flood protection** is on by default (bursts of 4 messages, then one every 1500 ms). It stops the network from kicking you for pasting too fast. Leave it on unless you know the network's limits.

## Services tab

![Services tab](images/adding-a-network/4-services.png)

Only change these if the network's services bots use unusual names (e.g. `NS` instead of `NickServ`). The `/ns`, `/cs` and similar shortcuts, and the right-click service menus, use these names.

## After connecting

The network appears in the sidebar with a green dot, and your auto-join channels appear under it. To join more channels, type `/join #channel`, or right-click the network and choose **Join Channel** or **Channel List**.

To change these settings later, right-click the network and choose **Server Settings**. Then use **Save & Reconnect** to apply them.

## Good to know

- **Each user gets their own ident** (via an RFC 1413 identd) and their own **IPv6 address**, so one user's ban doesn't affect others.
- Some networks (for example EFnet's `irc.swepipe.se`) use certificates that browsers consider invalid. The preset already ticks the right box.
