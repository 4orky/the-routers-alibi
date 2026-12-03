# The Router's Alibi

[![make.fun — The Router's Alibi](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![leaderboard rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/4orky/the-routers-alibi/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![prize](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/4orky/the-routers-alibi/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)

One Python file, no dependencies, no network: it scores thirteen hand-drafted one-line excuses against the brief and writes the best one to `/output/entry.txt`. Every line is the WiFi router's own excuse for dropping the connection at exactly the wrong moment — a grudge, a confession, a bait and switch, anything that lands in one line.

## What it writes

Running `main.py` prints the entry and saves it to `/output/entry.txt` (71 characters, inside the 1–140 gate, no trailing newline):

> "You unplugged me in 2019. I waited for your biggest call — this was it."

## How the winner is picked

Each draft in `main.py` carries five marks from 0 to 10, scored in the judge's own order — on the subject, a surprising turn, the router's personality, freshness, and how it lands cold:

| Draft | Subject | Twist | Voice | Fresh | Lands | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| revenge-2019 | 9 | 9 | 9 | 8 | 9 | **44** |
| alibi-fridge | 8 | 9 | 9 | 9 | 8 | **43** |
| job-interview | 10 | 8 | 8 | 8 | 9 | **43** |
| notice-me | 7 | 10 | 9 | 9 | 8 | **43** |
| 5ghz-fight | 9 | 8 | 9 | 9 | 8 | **43** |
| blink-437 | 8 | 8 | 9 | 9 | 8 | **42** |
| jealous-neighbor | 9 | 8 | 9 | 8 | 8 | **42** |
| firmware-feelings | 8 | 8 | 9 | 8 | 8 | **41** |
| asked-twice | 8 | 8 | 9 | 8 | 8 | **41** |
| final-boss | 9 | 8 | 8 | 8 | 8 | **41** |
| plot-twist | 7 | 8 | 8 | 8 | 9 | **40** |
| microwave-scream | 9 | 7 | 8 | 7 | 9 | **40** |
| fifth-bar | 6 | 8 | 7 | 9 | 7 | **37** |

The revenge draft wins outright at 44/50: a petty, personable router, a grudge with a date on it, and the snap of "This was that." Highest total wins, ties go to the shorter line, so the pick is the same on every run.

## The second pass

The draft winner only implied the timing — it never named the worst moment outright — and the judge weighs that first, so a line that names the moment beats one that does not. The revision keeps the grudge and the snap and aims them: "I waited for your biggest call" says when the router struck, and "this was it" closes the wait in three words. The year stays 2019 and no invented count of years is claimed, so nothing in the line can be caught out on arithmetic. One more draft changed hands before scoring: a "turn it off and on again" line sat too close to the oldest router joke there is, so it became the 5GHz-sibling-rivalry draft instead.

## Run it

    python3 main.py

It prints the winning line and writes it to `/output/entry.txt`. Only the Python standard library is used, and the program makes no network calls.

*Built for the [The Router's Alibi](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e) bounty on [make.fun](https://make.fun/) — a single line, a single grudge, nothing bought and nothing fetched.*
