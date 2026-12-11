# viral-video-analysis

**Turn a list of reference videos into a reusable style catalog.** Give Claude reel, short or TikTok links. It reads every video across its whole timeline (not just the first frame) and returns a coded breakdown you can mix and match: *"use `ST-CARDS` + `MO-STAMP` + `AS-SHARECARD`"*.

![How it works](images/how-it-works.png)

## What you give it
| Input | Required | Example |
|---|---|---|
| `reference_links` | yes | a list of public video URLs, optionally grouped under your own labels ("Animations", "Talking heads") |

## What you get
1. **A breakdown of each video:** the look, what appears on screen, how it moves, how it opens, how it is structured, what is worth reusing.
2. **A style catalog:** every pattern gets a short code name, a plain description and an image strip, so you can say what you want in one line.

![Sample contact sheet](images/sample-contact-sheet.png)
*Each video is read through 12 frames spread across its full length, plus its spoken words.*

![Sample catalog card](images/sample-catalog-card.png)
*A catalog entry: code name, what it is, where it was seen, and an image strip.*

See [sample-output.md](sample-output.md) for an example breakdown.

## Install the required tools first
| Tool | Why you need it | Install |
|---|---|---|
| Python 3.10+ | runs the helper scripts | https://python.org |
| Pillow | builds contact sheets | `pip install pillow` |
| ffmpeg | pulls frames out of each video | https://ffmpeg.org (or `winget install ffmpeg`, `brew install ffmpeg`) |
| yt-dlp | downloads public videos | `pip install yt-dlp` |
| faster-whisper | turns speech into text on your machine | `pip install faster-whisper` |
| Claude with image reading and access to a folder on the computer that runs these tools | Claude opens the contact sheets | Claude Code, or Claude desktop with a connected folder |

Check your setup:

```bash
python check_tools.py
```

> Some video sites block cloud servers. Run the downloads on your own computer.

## Use it
1. Install the tools above.
2. Add the skill to Claude (copy `SKILL.md` into your skills folder).
3. Tell Claude: *"Run viral-video-analysis on these links: ..."*

## License
MIT. Only analyze videos you are allowed to view, and never reuse another creator's wording or footage.
