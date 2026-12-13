# Pitcher Durability Base Rates

## Case

Looking at the durability risk of a multi-year extension for a 31 year old starting pitcher, using base rates from comparable MLB starters. The question isn't whether he will get hurt, which the data can't answer, but what has happened to pitchers who look like him. The pitcher (Marcus Steele) is a fictional composite, but the comparison seasons are real. The memo is written for the front office.

## Key finding

About 65% to 78% of comparable starters made 28 or more starts the next season, compared to 51% for all starters, so his risk looks normal for a pitcher like him rather than high. The 78% at the top is optimistic, because the pitchers who make it through three heavy seasons in a row are the ones who already held up. I recommended no more than three guaranteed years, with any later years as options that vest after a 28 start season.

| Cohort (ages 29-33) | Seasons | 28+ starts next season |
|---|---|---|
| A: 180+ IP | 556 | 65% |
| B: 200+ IP | 349 | 71% |
| C: 200+ IP, 3 straight seasons | 116 | 78% |
| All starters | 3,162 | 51% |

## Files in this folder

- memo/decision_memo.pdf - the memo to the front office
- analysis/pitcher_cohort_analysis.ipynb - my notebook. Every number in the memo comes from here
- data/raw/pitcher_comparable_seasons.xlsx - comparable starter seasons, unmodified
- data/raw/subject_pitcher_history.xlsx - the subject pitcher's history, unmodified
- requirements.txt - packages needed to run the notebook

## How to reproduce

1. Install Python with the packages in requirements.txt.
2. Keep the folders as they are, then open analysis/pitcher_cohort_analysis.ipynb and run all cells (a few seconds, no randomness).
3. If it worked, Section 2-3 shows 65% (n = 556), 71% (n = 349) and 78% (n = 116), and the Checks section shows Cohort B check: n = 349, rate = 71%.

## Data

- pitcher_comparable_seasons.xlsx - MLB starter seasons with 20+ starts from the Lahman Baseball Database (github.com/cdalzell/Lahman, accessed 2026-08-25). The Lahman database is licensed under Creative Commons Attribution-ShareAlike 3.0 (credit to Sean Lahman), so this file is shared under the same license.
- subject_pitcher_history.xlsx - a fictional composite pitcher (Marcus Steele), 2020-2025, made for instructional use. Not a real player.

I dropped 1993, 1994 and 2019 because the next season was shortened (strike, COVID), which leaves 3,162 seasons from 1990-2018. I also converted the subject's innings from baseball notation (217.2 = 217 2/3).

## Method and limitations

A pitcher counts as available if he made 28 or more starts the next season, which leaves room for a short IL stint. Pitchers who didn't pitch the next season count as not available. The cohorts all use ages 29-33 (Steele is 31) and get stricter on workload, since he threw 218 IP last season and 200+ in each of the last three.

Widening the age band from 30-32 to 27-35 keeps the rate at 70-71%, but the innings floor matters. Going from 160+ to 220+ IP moves the rate from 60% (n = 733) to 78% (n = 128), so the result should be read as a range of about 60-80%. Splitting cohort B by straight 200+ seasons gives 67-69% for one or two and 78% for three, which is survivorship, not heavy workloads being safe.

The data can't tell injury from demotion or retirement, the rates only look one season ahead, and the cohorts stop at age 33. There's no medical or mechanics data, so these are rates for comparable pitchers, not a prediction for Steele.

## AI use

Substantive use: I used Claude to help draft the notebook code and draft the structure of the memo. I recomputed cohort B a second way with a loop and got the same result, checked the innings conversion by hand, and the checks at the end of the notebook all pass. The outcome definition, cohorts and recommendation are my own.
