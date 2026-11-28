# What is an API? Explained simply, with a real example

📺 Video: *link added after upload*

## Run it
1. Download `demo.html` and open it in your browser.
2. Pick a city and click **Send request**.
3. On the left you see the **request**. On the right you see the **JSON response** from the free [Open-Meteo](https://open-meteo.com) weather API, which needs no key.

## The 4 parts of every API call
| Part | In this example |
|---|---|
| Method | `GET`, which means "give me data" |
| URL | `https://api.open-meteo.com/v1/forecast` |
| Parameters | `latitude`, `longitude`, `current=temperature_2m,wind_speed_10m` |
| Response | JSON with `current.temperature_2m` and `current.wind_speed_10m` |

`record.mjs` is the [Playwright](https://playwright.dev) script that recorded the screen for the video.
