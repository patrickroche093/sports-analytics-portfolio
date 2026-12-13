# EPL Season Simulator

## Case

Simulating the rest of the 2018-19 Premier League season to estimate Manchester United's chance of finishing top four, getting relegated, and where they are most likely to finish. At the halfway point United were sixth and on a strong recent run, so the question was what to tell ownership about where the season would end up. The memo is written for the sporting director.

## Key finding

United finished sixth in about 7 out of 10 simulated seasons and in the top four only 2.6% of the time (about 1 in 40), with effectively no chance of relegation. The answer is stable across seeds (2.5-2.7%) and at 20,000 seasons. What moves it most is which matches are used to rate the teams. Using only each team's last 10 matches raises the top four chance to 32%, and the last 6 raises it to 73%, so whether the recent run is real is the key judgment for the sporting director.

![Finishing position distribution](outputs/figures/finishing_distribution.png)

## Files in this folder

- memo/decision_memo.pdf - the memo to the sporting director
- epl_season_simulator.ipynb - my notebook. Every number and chart in the memo comes from here
- data/raw/epl_played.xlsx - played matches, unmodified
- data/raw/epl_remaining.xlsx - remaining fixtures, unmodified
- outputs/figures/ - the finishing position chart and the convergence plot, made by the notebook
- outputs/tables/ - sensitivity_scenarios.csv (every scenario) and sensitivity_ranking.csv (assumptions ranked by how much they move the answer)
- requirements.txt - packages needed to run the notebook

## How to reproduce

1. Install Python with the packages in requirements.txt.
2. Keep the folders as they are, then open epl_season_simulator.ipynb and run all cells (under a minute).
3. The random seed is 42 (set in the Setup cell), so the numbers come out the same every time.
4. If it worked, Step 6 shows top four 2.6%, relegation 0.0% and most likely finish 6 (69% of seasons), and the figures and tables are saved to outputs.

## Data

epl_played.xlsx (209 played matches) and epl_remaining.xlsx (171 remaining fixtures) are from the footballcsv/england repository (https://github.com/footballcsv/england), frozen on 2 January 2019, with no changes made. The footballcsv data is released into the public domain (CC0 1.0 license). The data only has goals, so there are no injuries, transfers, manager changes or cup games.

## Method and limitations

I used a Poisson model since goals are low-scoring, separate events, and it gives full scorelines, which the table needs for goal difference. Attack and defence ratings come from each team's goals scored and conceded per match compared to one pooled league average, and home teams scored 53.3% of all goals, which sets home advantage. Played results stay fixed and the 171 remaining matches are simulated 10,000 times. The table is sorted by points, goal difference and goals scored, with any remaining ties broken randomly.

The model keeps each team as strong as it was in the first half of the season and doesn't adjust for opponent strength. Poisson can underestimate draws, but the simulation gave 21.0% draws against 20.1% in the real matches. Besides recent form, pulling ratings toward the league average moves the top four chance to 5-9% and letting strength change through May moves it to 4-7%, while home advantage barely changes it (Step 8). I kept the full season as the main estimate because six matches is a small sample.

## AI use

- Substantive use: I used Claude to draft the notebook code, and draft the structure for the memo. I ran every cell myself, built one simulated season two ways to confirm the table logic, reran the notebook from a fresh session with the same results, and checked every memo figure against the notebook. Claude first suggested Arsenal, which I changed to Manchester United once the professor confirmed the club.

- Non-substantive use: I also used Claude to learn how Google Colab works and to explain what the code was doing.
