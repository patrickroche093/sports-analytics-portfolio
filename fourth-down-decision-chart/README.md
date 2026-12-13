# Fourth Down Decision Chart

## Case

Rebuilding an NFL club's fourth down chart from 2022-2025 play-by-play data and estimating what the old chart has been costing per season. A lot of teams still use a chart that was handed down rather than built from results, so the question is whether its calls actually give the best chance of winning. The memo is written for the head coach and ownership.

## Key finding

The new chart goes for it a lot more often: on every 4th and 1, on 4th and 2 past our own 40, and on most short yardage downs inside field goal range where the old chart kicked. It never makes a more conservative call than the old chart. I estimate the old chart costs about 0.3 to 0.5 wins a season (0.32 low, 0.38 base, 0.47 high). Lower case boxes are close calls where the matchup should decide.

![The new fourth down chart](outputs/fourth_down_chart.png)

## Files in this folder

- memo/decision_memo.pdf - the memo to the head coach and ownership
- analysis/fourth_down_analysis.ipynb - my notebook. Every number in the memo comes from here
- analysis/trim_raw_data.py - the script that made the trimmed data file from the full play-by-play file
- data/processed/fourth_down_pbp_trimmed.csv.gz - the play-by-play data the notebook reads
- outputs/fourth_down_chart.pdf and .png - the new chart, made by the notebook
- requirements.txt - packages needed to run the notebook

## How to reproduce

1. Install Python with the packages in requirements.txt.
2. Keep the folders as they are, then open analysis/fourth_down_analysis.ipynb and run all cells (about 30 seconds, no randomness).
3. If it worked, Section 9 shows 32.2 (low), 37.8 (base) and 47.1 (high) WP points per season, the checks in Section 11 all print True, and the chart is saved to outputs.

## Data

NFL play-by-play for the 2022-2025 regular season and postseason from nflverse-data (https://github.com/nflverse/nflverse-data), released under a CC-BY-4.0 license. The original file had all 155,579 offensive plays with valid EP and WP values (48 columns, about 43 MB), which is too big for GitHub, so trim_raw_data.py keeps every play but only the 21 columns the notebook uses (3.6 MB). The notebook gives the same numbers on either file. Equivalent data can be downloaded from the nflverse play-by-play releases for those four seasons.

## Method and limitations

For every yard line and distance I compared the expected win probability (WP) of going for it, kicking a field goal and punting, using league conversion and make rates, a WP model fitted to 1st down plays in close games, and where opponents actually started after real punts. Short distances are grouped into the chart's columns so every group has at least 145 attempts. The cost of the old chart compares its call with the new chart's call on all 15,572 regular season 4th downs and divides by 128 team seasons.

The chart assumes a league average offense and kicker and a close game in the first three quarters, so it shouldn't be used late in games. If our conversion rate is 5 points lower than league average, the cost drops to 0.19 to 0.31 wins. If it's 5 points higher, it goes up to 0.50 to 0.69. None of the clear calls change (Section 10).

## AI use

I used Claude to help write the notebook code and to draft the structure of the memo. I first built the analysis in Excel and the notebook gives the same numbers, I checked one expected value by hand (4th and 1 at our own 25), and the checks in Section 11 all pass. The decisions and final recommendation are my own.
