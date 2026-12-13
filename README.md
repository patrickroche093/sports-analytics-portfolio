# sports-analytics-portfolio

Four decision analyses across the NFL, MLB and the Premier League, each written up as a recommendation for the person who has to make the call.

## Individual

Patrick Roche

Graduate student in analytics at Fairfield University

Email: patrickroche1@student.fairfield.edu

## Portfolio Description

Each piece in this portfolio starts with a real decision a front office or coaching staff has to make, like whether to go for it on fourth down, whether to trade a draft pick, or how many years to guarantee a contract. I built the analysis, then wrote a short memo with a recommendation, the evidence behind it, and what the analysis can and can't tell you.

Looking across all four, the common thread is that the rule of thumb or headline number a club relies on (an old chart, a recent hot streak, a heavy workload) often tells a different story from the evidence underneath it.

Every folder has its own README with the data source, method, and steps to reproduce the results, and every number in the memos comes from the notebook in that folder.

## Selected Showcase Items

### 1. [Fourth Down Decision Chart](fourth-down-decision-chart/)
I rebuilt an NFL team's fourth down chart from 2022-2025 play-by-play data using win probability. The new chart goes for it far more often, and I estimate the old chart costs about 0.3 to 0.5 wins a season. (Python)

### 2. [Draft Day Trade Value](draft-pick-trade-value/)
Should a team hold pick #15, trade down or trade up? I built a pick value curve from 16 years of draft results. Trading down came out about 8 AV ahead and trading up about 23 AV behind, the opposite of what the traditional trade chart suggests. (Python)

### 3. [Pitcher Durability Base Rates](pitcher-durability-base-rates/)
I looked at the durability risk of extending a 31 year old starting pitcher, using base rates from comparable MLB starters. About 65-78% made 28+ starts the next season, but the top of that range reflects survivorship, so I recommended capping guaranteed years at three. (Python)

### 4. [Premier League Season Simulator](premier-league-season-simulator/)
I simulated the second half of the 2018-19 Premier League season 10,000 times to estimate where Manchester United would finish. Sixth was most likely and the top four was about a 1 in 40 chance, unless their recent form was real. (Python)
