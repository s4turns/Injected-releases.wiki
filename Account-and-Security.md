# Account and Security

Click your **username** in the top-right corner:

![User menu](images/account/1-user-menu.png)

1. The user menu shows your plan.
2. **Account settings**: email, password, two-factor, log export, and account deletion.
3. **My Reports**: bug reports you've sent and the replies to them (see [Troubleshooting](Troubleshooting)).

![Account settings](images/account/2-account-settings.png)

## Email and password

- **Change email**: enter the new address and your current password.
- **Change password**: enter your current password and the new one twice. Changing it **signs you out everywhere else**.

## Two-factor authentication (security keys)

Injected's 2FA uses **hardware security keys**, such as a YubiKey or any FIDO2 key. Authenticator-app codes (TOTP) aren't supported.

1. On **<https://injected-irc.com> in a browser**, open **Account settings → Two-factor** and click **Set up security key**. You can't add keys from inside the desktop or Android app.
2. Follow your browser's prompt and touch the key.
3. **Save the recovery codes** (`xxxx-xxxx`) somewhere safe. They're the only way back in if you lose the key.

After this, signing in on the web asks for your key after your password.

### Signing in to the apps with 2FA

The desktop and Android apps can't use a security key directly. When you sign in to an app:

1. The app shows a short code and an **Open browser to approve** button.
2. Your browser opens the approval page on injected-irc.com. Check that **the code matches the one in the app**, then approve with your key.
3. The app signs in.

If you don't have the key with you, use a recovery code instead.

## Download your logs

**Account settings → Download logs** exports your whole message history as human-readable text or as JSON.

## Delete your account

Use **Delete account** at the bottom of the website (or in Account settings). You'll get a confirmation email, and the link is valid for 24 hours. Deleting your account removes your networks and history and disconnects you from IRC. If you're on Pro, cancel the subscription first (see [Plans and ZNC](Plans-and-ZNC)).
