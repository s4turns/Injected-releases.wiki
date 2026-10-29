# Encrypted Messages

Private messages between two Injected users can be **end-to-end encrypted**. The IRC network and Injected's servers only ever see scrambled text.

> **Both people must be using Injected.** Someone on another IRC client will just see lines starting with `?E2E`. Channels can't be encrypted, only private messages.

## The lock button

When you open a private message window, a lock appears next to the input box:

![E2E lock button](images/encryption/1-lock-button.png)

- 🔓 **open lock**: not encrypted. Click it to start a session with that person.
- 🔒 **closed lock**: the session is active, and messages in this window are encrypted.

## Commands

| Command | Does |
|---|---|
| `/e2e start [nick]` | Start a key exchange (in a query window, the nick is optional) |
| `/e2e end [nick]` | End the session and go back to plain text |
| `/e2e status [nick]` | Show the session state |
| `/e2e fp` | Show **your** key fingerprint |

## Checking you're talking to the right person

Compare fingerprints over a channel you already trust (in person, a voice call, another messenger). Each of you runs `/e2e fp` and reads it out. If the fingerprints match what the other side sees, nobody is in the middle.
