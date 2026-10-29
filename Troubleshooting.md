# Troubleshooting

### "Please verify your email before signing in."
Click the link in the verification email (check spam). It expires after 24 hours. Use **Resend verification email** on the sign-in page to get a new one.

### The CAPTCHA won't go away / Sign In stays greyed out
The Cloudflare "Verify you are human" check has to pass before the button unlocks. If it never does, allow `challenges.cloudflare.com` in your ad or script blocker, or try another browser.

### Windows says "Windows protected your PC"
The installer isn't code-signed yet. Click **More info → Run anyway**.

### dnf says "No match for argument"
Put `./` in front of the file name: `sudo dnf install ./injected-<version>.x86_64.rpm`.

### My nick is taken / I got a nick with `_` on the end
Someone else (or your old connection) is using it. Turn on **Keep my nickname** in the server's **Auto** tab and Injected will take it back when it's free. If you've registered the nick, identify (or use SASL) and ask services to free it, e.g. `/ns regain yournick` on Libera.Chat or `/ns ghost yournick` elsewhere.

### "Plan limit" when adding a network
Free accounts can have 2 networks. Remove one (right-click it → **Remove Server**) or [upgrade](Plans-and-ZNC).

### The network keeps disconnecting or says "Excess Flood"
Make sure **flood protection** is on in the server's **Auto** tab. Large auto-join lists and long perform scripts on strict networks (e.g. EFnet) are the usual cause.

### A channel says I need to be identified / registered
Fill in **SASL Username / SASL Password** in the server's **Auth** tab with your NickServ account, then reconnect.

### The desktop app signed me out
Signing in lasts 30 days, and changing your password signs out all other devices. Sign in again.

## Reporting a bug or requesting a feature

![Report a bug](images/troubleshooting/1-report-bug.png)

1. Choose **Bug** or **Feature**.
2. Describe what happened, what you expected, and the steps to reproduce it (up to 5000 characters). **Ctrl+Enter** sends it.
3. **My reports** shows everything you've sent. When the team replies, you get an email and a badge in the app, and you can reply back in the same thread.

You can open the form from **Report a Bug/Feature** in the status bar, from the user menu, or from Settings.
