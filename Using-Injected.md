# Using Injected

## The main window

![Main window](images/using/1-main-window.png)

1. **Network**: each network you've added. A green dot means it's connected. Right-click it for the network menu (below).
2. **Channels and private messages**: click one to open it. Unread windows get a badge.
3. **User list** for the current channel, grouped by status (operators, voiced, users). Right-click a nick for actions like query, whois, op or kick.
4. **Input box**: type a message, or a `/command`, and press Enter.
5. **Upload** an image or video.
6. **Share a text file** as a paste link.
7. **?** opens the command list.

The status bar at the bottom shows the connection state, the server you're on and your current nick.

## Typing and formatting

| Keys | Does |
|---|---|
| **Ctrl+B** / **Ctrl+I** / **Ctrl+U** | Bold / italic / underline |
| **Ctrl+K** | Colour: type an mIRC colour number, e.g. `04` or `04,01` (foreground,background) |
| **Tab** | Complete a nick. Press again to cycle through the matches |
| **↑ / ↓** | Previous / next message you sent |
| **Esc** | Close menus and pop-ups |

Anything starting with `/` is a command. See **[Commands](Commands)** for the full list, or click **?** in the app:

![Commands panel](images/using/2-commands-panel.png)

## Images, videos and pastes

- **Upload** with the ↑ button, or **paste an image** (Ctrl+V) anywhere on the page. Supported types are JPEG, PNG, GIF, WebP, AVIF, MP4 and WebM, up to **10 MB on Free** and **25 MB on Pro**. Injected uploads the file and sends the link to the channel.
- **Long text**: if you paste 7 or more lines (or more than 800 characters), Injected offers to share it as a **paste link** instead of flooding the channel. You can also use `/paste <text>` or the 📄 button to attach a text file.
- Image and link previews appear inline. You can turn them off in [Settings](Settings).

## History

Everything said in your channels is stored while you're away: **7 days on Free, 30 days on Pro**. Scroll up to load more. To store nothing, turn on **Settings → Privacy → Disable message logs**.

## Highlights

When someone mentions your nick, the message is highlighted, and an **@highlights** window appears under that network with every mention, including ones from while you were offline. You can close it once you've read it. To bring it back, right-click the network and choose **Show Highlights**.

## The network menu

Right-click a network for Connect / Disconnect / Reconnect, **Join Channel**, **Channel List**, **Server Settings**, **Clear Buffer**, **Remove Server**, and quick menus for NickServ, ChanServ and the other services.

![Server menu](images/using/3-server-menu.png)

## Typing indicators

On networks that support IRCv3 message tags (Libera.Chat and many others), you can see when someone is typing to you. To let other people see when **you** are typing, turn it on under **Settings → Display → Let others see when I'm typing**. It's off by default.

## Ignoring people

`/ignore <nick or mask>` hides someone, `/unignore` reverses it, and `/ignores` opens the ignore list manager. Your ignore list, favourites, server order and read positions sync across all your devices.

## On a phone

On a narrow screen (a phone, or the Android app), the layout collapses:

![Mobile layout](images/using/4-mobile.png)

1. Opens the **network and channel list**.
2. Opens the **user list** for the current channel.

![Mobile sidebar](images/using/5-mobile-sidebar.png)
