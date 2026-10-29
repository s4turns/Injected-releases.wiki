# Regenerating the wiki screenshots

Not a wiki page: these are the scripts that produced `images/`.

    python -m venv venv && venv/Scripts/pip install playwright pillow
    INJ_USER=... INJ_PASS=... venv/Scripts/python tools/login.py      # one-time sign-in (demo account)
    venv/Scripts/python tools/shoot.py raw/chat.png https://injected-irc.com/ tools/steps/chat.json
    venv/Scripts/python tools/annotate.py tools/shots.json raw images

- `shoot.py` drives the installed Chrome (persistent profile in ../chrome-profile) and writes
  `<name>.boxes.json` with element coordinates to place annotations.
- `shots.json` lists every image: source capture, crop, and Greenshot-style boxes / arrows /
  numbered callouts / labels / blur regions (blur the demo hostmask!).
