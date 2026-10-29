# Plans and ZNC

![Pricing](images/plans/1-pricing.png)

| | Free | Pro ($5 / month) |
|---|---|---|
| IRC networks | 2 | Unlimited |
| Message history | 7 days | 30 days |
| Upload size | 10 MB | 25 MB |
| All IRC features | ✓ | ✓ |
| Your own IPv6 address | ✓ | ✓ |
| Managed ZNC backend | — | ✓ |
| Attach mIRC / HexChat to your session | — | ✓ |
| Connect to your own bouncer (server password) | — | ✓ |
| Support | Community | Priority |

## Upgrading and cancelling

- Upgrade from the user menu (**Upgrade to Pro**) or the [pricing page](https://injected-irc.com/#pricing). Payment goes through Stripe.
- To cancel or change your card, open **Account settings → Manage subscription** on the **website**. You can cancel any time.

## ZNC backend (Pro)

With **Use ZNC backend** ticked on a network ([Connection tab](Adding-a-Network#connection-tab)), Injected routes that network through a ZNC bouncer it runs for you. You can then attach a regular IRC client (mIRC, HexChat, irssi, WeeChat…) to the **same** session alongside Injected. Everyone sees one user, with one history.

1. Tick **Use ZNC backend** on the network and reconnect. (It can't be combined with SASL in the Auth tab.)
2. In **Account settings → ZNC backend**, copy the host, port and username. Enter your account password to reveal that network's server password.
3. In your other client, connect to that host and port **with SSL**. Accept the self-signed certificate, and use the username and server password from step 2.

## Your own bouncer (Pro)

Already run ZNC or soju? Add it as a network (its host and port) and put its login in **Auth → Server Password**. If it uses a self-signed certificate, tick **Accept invalid SSL certificates**.
