Savers in the euro area got 2.5% on new deposits fixed for up to a year in October 2026, the most since November 2024. Money they could take out at any time earned 0.3%. This dataset has the average rates banks pay households in every euro area country, by month since January 2003.

## What stands out

- **Where you live matters.** New fixed deposits paid 3.15% in Italy and 0.8% in Slovenia. Ireland, Cyprus, Croatia, Bulgaria and Greece were also under 2%. Italy's lead is new: the Netherlands paid the most from March to August.
- **Rates are rising again.** The average was 1.8% in October 2025. The European Central Bank raised its own rate from 2% to 2.25% in June 2026 and to 2.5% in September. It went to 2.75% on 23 December, too late for these figures.
- **They are still below the last peak**, 3.3% in November 2023, and far below 2008, when they reached 4.8%.
- **Easy-access money barely moves.** It has not paid more than 0.4% on average since 2015.

## Data

- `data/monthly.csv`: one row per country and month, with three average rates in % a year. `Euro area` is the average of all members, so leave it out when you compare or average countries.

## Caveats

- **These are averages, not the best offers.** Some banks pay much more.
- **Easy access includes current accounts**, which often pay nothing. That pulls the figure down. Savings accounts with a notice period are counted apart, in `notice_up_to_3_months_pct`, and paid 1.3% on average.
- **The fixed rate is for new deposits that month**, of anything from days to a year. The other two are for all the money held.
- **Euros only.** Before a country joined the euro, its figures leave out savings in its own currency. Compare Croatia from 2023 and Bulgaria from 2026.
- **Households include charities and other non-profits.**
- **Before tax and inflation.**
- **The euro area average covers the members of the time.** Croatia comes in from 2023 and Bulgaria from 2026.
- **Some countries start later or have gaps**, for example Ireland's fixed deposits before July 2017.
- **Small countries jump about**, because a few banks or large deposits can move the average.
- **The newest months are provisional** and can be revised.

## Source and licence

Source: ECB statistics, [bank interest rate statistics](https://data.ecb.europa.eu/data/datasets/MIR) (MIR), retrieved 26 December 2026. The ECB's own rate is its [deposit facility rate](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html). The [ECB's policy](https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html) lets anyone reuse its statistics free of charge, commercially too, if the source is quoted and the figures are not modified. We put three series side by side; every figure is as published. Our compilation is CC BY 4.0.

See also [euro area mortgage rates](https://datahub.io/core/euro-area-mortgage-rates) and [US savings and CD rates](https://datahub.io/core/us-savings-and-cd-rates).

## Upkeep

Updated monthly: the ECB publishes about a month after each month ends, and a job fetches and checks the figures. Figures quoted here and in the chart text are as of October 2026.
