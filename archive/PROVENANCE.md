# Provenance

`mir-series.csv.gz` (sha256 d3897715330bafb68077c81c2388735f711194b3e5a606b4460774431e92ca4f): three series of the ECB's bank interest rate statistics for every euro area country, from https://data-api.ecb.europa.eu/service/data/MIR/ : `M..B.L21.A.R.A.2250.EUR.N` (overnight deposits), `M..B.L22.F.R.A.2250.EUR.N` (new deposits with an agreed maturity of up to one year) and `M..B.L23.D.R.A.2250.EUR.N` (redeemable at notice of up to three months), all from households, in euro. Column name, country code, month and value as published. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence: the ECB's policy (https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html) lets anyone reuse its statistics free of charge if the source is quoted and the figures are not modified.

Changes made: the three series put side by side, country codes given names, months dated by their first day, empty values left out. No figure altered.
