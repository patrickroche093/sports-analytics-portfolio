# Draft Day Trade Value

## Case

Deciding whether an NFL club should hold pick #15, trade down or trade up, using a pick value curve built from 2000-2015 NFL draft outcomes. The club is in a contending window and has two offers on the clock. The other teams are most likely pricing their offers off the traditional Jimmy Johnson trade chart, so the question is also where that chart creates an advantage for or against us. The club and both trade partners are fictional, but the pick values come from real draft history. The memo is written for the general manager.

## Key finding

The trade down comes out about 8 AV ahead of holding #15, and the trade up comes out about 23 AV behind, which is about half the value of the #15 pick. The trade down only loses to holding if next year's pick is discounted by more than 75%. On the traditional chart the trade down looks even and the trade up looks good for us, because the chart undervalues picks after the first round.

## Files in this folder

- memo/decision_memo.pdf - the memo to the general manager
- analysis/draft_day_analysis.ipynb - my notebook. Every number in the memo comes from here
- data/raw/historical_draft_outcomes.xlsx - the draft outcome file, unmodified
- requirements.txt - packages needed to run the notebook

## How to reproduce

1. Install Python with the packages in requirements.txt (pandas, numpy, matplotlib, scipy, openpyxl and Jupyter).
2. Keep the folders as they are, since the notebook reads the data from data/raw.
3. Open analysis/draft_day_analysis.ipynb and run all cells. It takes less than a minute.
4. If it worked, Section 5 shows +7.8 (trade down) and -22.8 (trade up) AV vs. holding, and Section 6 shows a break-even discount rate of 75%.
5. There is no randomness in the notebook, so the numbers come out the same every time.

## Data sources

- historical_draft_outcomes.xlsx - NFL draft picks for the 2000-2020 classes, from the nflverse-data draft_picks release (https://github.com/nflverse/nflverse-data), which mirrors Pro-Football-Reference draft data. Accessed 2026-08-25. No changes made. The nflverse data is released under a CC-BY-4.0 license.
- Traditional trade chart - public. I typed in the values for the six picks in the offers. It is only used to see how the other teams are likely pricing the offers.
- The two offers and the club's situation (contending window, 34 year old QB coming off an ACL, edge rusher need) are typed into the notebook and described in the memo.

All preprocessing is done in the notebook. I skipped the 8 note rows at the top of the file, set the 514 blank AV values to 0 (these players never played a game), and filtered to the 2000-2015 classes and picks 1-224, which leaves 3,584 picks.

## Columns used

season, pick, weighted_career_av and career_maturity.

## Method

I used weighted career AV as the value of each pick and only used the 2000-2015 classes, since players drafted 2016-2020 are still playing and their AV would pull the curve down. Picks after 224 are left out because they don't exist every year.

- Curve - I fitted an exponential decay (a x exp(-b x pick) + c) to the average AV at each pick, since the raw averages jump around with only 16 players per pick. The fit is a = 50.74, b = 0.0166, c = 5.85.
- Discount rate - 45% a year on next year's picks. We're in a 2-3 year contending window with a 34 year old QB coming off an ACL, so a future pick is worth less to us than to a rebuilding team. This is the high end of the usual 30-50%.
- Comparison - net vs. holding = value received - value given up.

Hold #15 is worth 45.4 AV. The trade down is #26 (38.8) + next year's 2nd at #55 (26.2 x 0.55) = 53.3, minus #15 (45.4) = +7.8 AV. The trade up is #9 (49.6) minus #15 (45.4), #79 (19.6) and next year's 4th at #115 (13.4 x 0.55) = -22.8 AV.

## Assumptions and limitations

- The curve is an average. Any single pick can turn out a lot better or worse.
- AV overrates skill positions compared to the offensive line and defensive backs.
- Next year's pick slots are estimates.
- Rookie contract costs aren't included since the data has no salary information.
- Position isn't in the curve. The edge rusher need is covered in the memo.

## Sensitivity

Trade down vs. holding is the closer call (Section 6). The trade down beats holding at any discount rate under 75%, is still +6.3 if next year's 2nd is the last pick of round 2, and is +4.6 with a 9-pick moving average instead of the curve. The trade up loses in every case, even if next year's 4th is worth nothing (-15.4). On the traditional chart the trade down is even and the trade up is +41 points for us, because the chart undervalues picks after the first round (Section 7).

## AI use

I used Claude to help write the notebook code and draft the memo structure. I checked the key numbers by hand and all the checks in the notebook pass. The decisions and final recommendation are my own.
