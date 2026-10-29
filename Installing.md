# Installing

You don't need to install anything: **<https://injected-irc.com> is the full client** and works in any modern browser. The apps are there if you'd rather have Injected in its own window, in the system tray, or on your phone.

Your connections run in the cloud either way. Closing the app or the tab never disconnects you from IRC.

![Download links on the website](images/installing/1-download.png)

Download the latest version from the **[Releases page](https://github.com/s4turns/Injected-releases/releases/latest)**. Every release lists SHA-256 checksums in `SHA256SUMS.txt`.

## Windows 10 / 11 (64-bit)

1. Download `Injected-Setup-<version>.exe`.
2. Run it. The installer isn't code-signed yet, so Windows SmartScreen may say **"Windows protected your PC"**. Click **More info → Run anyway**.
3. Choose an install folder. The installer adds Start Menu and desktop shortcuts.

**Updates:** the app checks for new versions in the background, downloads them, and shows **Update ready — Restart** in the status bar. Click it to finish. To update by hand, run a newer installer over your existing install.

## Fedora / RHEL (x86_64)

```bash
sudo dnf install ./injected-<version>.x86_64.rpm
```

Keep the `./` in front of the file name. Without it, dnf looks for a package by that name in its repositories and fails.

## Ubuntu / Debian (amd64)

```bash
sudo apt install ./injected_<version>_amd64.deb
```

**Linux updates:** the app tells you when a new version is out and opens the Releases page. Download the new package and install it with the same command.

## Android

Install **Injected** from [Google Play](https://play.google.com/store/apps/details?id=injected.myapp). It's in early access for now.

The Android app can show push notifications for private messages and highlights. Turn them on in the app's settings. See [Settings](Settings).

## Signing in on the apps

Use the same username and password as on the website. If you've turned on a **security key** (2FA), the app shows a code and opens your browser so you can approve the sign-in there. See [Account and Security](Account-and-Security#signing-in-to-the-apps-with-2fa).
