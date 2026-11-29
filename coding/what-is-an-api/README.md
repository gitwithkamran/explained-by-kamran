# What is an API? Explained simply, with a real live example

![thumbnail](thumbnail.png)

📺 **Watch the video:** https://youtu.be/DWiAjoahQpY. Part of the playlist **Coding Explained** on [@ExplainedByKamran](https://www.youtube.com/@ExplainedByKamran)

## ▶️ Try it in 10 seconds
Download [`demo.html`](demo.html) and open it in your browser. Pick a city and press **Send request**. You'll see:
1. the **request**, the URL your app sends;
2. the **response**, live JSON from the free [Open-Meteo](https://open-meteo.com) API (no key needed);
3. the app turning that JSON into a weather card.

## 🧠 The 4 parts of every API call
| Part | In this example |
|---|---|
| Method | `GET`, which means "give me data" |
| URL | `https://api.open-meteo.com/v1/forecast` |
| Parameters | `latitude`, `longitude`, `current=temperature_2m,wind_speed_10m` |
| Response | JSON with `current.temperature_2m` and `current.wind_speed_10m` |

## 🎬 How the video itself was made (all free and open source)
| File | What it does |
|---|---|
| [`scenes.py`](scenes.py) | The animations (waiter analogy, anatomy of an API call), made with [Manim](https://www.manim.community) |
| [`record.mjs`](record.mjs) | The 1080p screen recording with a visible cursor and click ripples, made with [Playwright](https://playwright.dev) |
| [`build2.py`](build2.py) | The script: voiceover, scenes and clips, combined into the final video |
| [`../../tools/vidkit.py`](../../tools/vidkit.py) | The pipeline: edge-tts voice, Manim render, zoom, fades, Whisper subtitles, thumbnail |

Build it yourself: `pip install manim edge-tts faster-whisper pillow`, `npm i playwright`, then `node record.mjs && python build2.py`.

⭐ If this helped, star the repo and subscribe. Comment on the video with the next concept you want explained.
