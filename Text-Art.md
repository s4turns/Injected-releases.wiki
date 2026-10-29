# Text Art

Injected can turn a word into big coloured block letters and send it to the channel as several lines.

![/hueg and /gradient](images/text-art/1-examples.png)

*Above: `/hueg Injected` and `/gradient wiki`.*

> Big art is many lines. It's sent at a safe pace, but don't spam it, because many channels have rules against floods.

## /hueg: big block letters

```
/hueg <text> [options] [fg,sh[,bg]]
```

| Option | Does |
|---|---|
| `-scale 1-3` | Make the letters bigger |
| `-rep 1-5` | Repeat the text n times |
| `-re` | Reverse the text |
| `-flip` | Upside-down |
| `-mir` | Mirror image |
| `fg,sh[,bg]` | mIRC colour numbers for the letter, its shadow and the background, e.g. `/hueg hi 11,02` |

## /block and /gradient

- `/block <text>`: half-block letters, 5 lines tall.
- `/gradient <text>`: rainbow block letters.

Both take `-c fg[,sh]` for colours, plus the same options as `/hueg`.

## ANSI font commands

These are classic TheDraw ANSI fonts. Each one takes `-rep <1-5>`.

| Command | Font | Height |
|---|---|---|
| `/astro` | Astronomy | 3 lines |
| `/kev` | Kevin4 | 3 lines |
| `/serp` | Serpent | 3 lines |
| `/fbr` | FBR | 3 lines |
| `/weird` | Weird | 3 lines |
| `/acid` | Acidscape | 4 lines |
| `/sank` | Sanktuary | 5 lines |
| `/ether` | Ether | 6 lines |
| `/f16` | Font 16 | 7 lines |
| `/mad` | Madman | 10 lines |

Art looks best with Injected's bundled art font. Other clients will show it in whatever font they use.
