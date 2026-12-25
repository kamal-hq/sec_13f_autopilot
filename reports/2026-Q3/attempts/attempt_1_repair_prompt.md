# Validation Repair Request (Attempt 2 of 3)

Your previous narrative submission for 2026-Q3 failed deterministic validation with 4 defect(s):

| Rule ID | Location | Defect Snippet | Expected / Instruction |
| :--- | :--- | :--- | :--- |
| R4 | Line 39 | `Discretionary convergence analysis tracks collective allocat` | Entity binding swap: fact for 'Temasek Holdings' bound to 'CalPERS' |
| R4 | Line 39 | `Discretionary convergence analysis tracks collective allocat` | Entity binding swap: fact for 'Temasek Holdings' bound to 'CalPERS' |
| R4 | Line 39 | `Discretionary convergence analysis tracks collective allocat` | Entity binding swap: fact for 'Temasek Holdings' bound to 'CalPERS' |
| R9 | Line 25 | `Broad convergence metrics highlight multi-fund accumulation ` | Narrative block exceeds 150 words cap (181 words) |

## Previous Response with Issues:
## Executive Summary
The institutional equity research sample for 2026-Q3 tracks aggregate equity assets under management of `$947.95B [market.aum_equity]`, reflecting a change of `$30.80B [market.aum_equity_change]` or `3.36% [market.aum_equity_change_pct]` relative to the previous period equity AUM of `$917.15B [market.aum_equity_prev]`. Total assets under management including options reached `$1.67T [market.aum_with_options]`, moving by `$45.59B [market.aum_with_options_change]` representing a `2.81% [market.aum_with_options_change_pct]` change from `$1.62T [market.aum_with_options_prev]`. Options AUM stood at `$721.66B [market.options_aum]`, comprising `43.22% [market.options_pct_of_total]` of total market AUM. The broader dataset captures `71 [market.signals_total]` total signals, including `49 [market.signals_with_discretionary]` signals with discretionary components, `22 [market.signals_hedge_only]` hedge-only signals, `11 [market.signals_etf]` ETF signals, `11 [market.signals_discretionary]` discretionary signals, and `5 [market.signals_new_to_sample]` new signals to the sample.

## Data and Coverage
Filing coverage for the period encompasses `7 [coverage.funds_filed]` reporting funds and `21 [coverage.reconciliations_passed]` passed reconciliations out of `21 [coverage.reconciliations_total]` total reconciliations. All reconciliations achieved a reconciled status of `1 [coverage.all_reconciled]`, with `1 [coverage.amendments_applied]` amendments applied. The dataset incorporates restatement records associated with Citadel Advisors (`1 [quality.restatement.CITADEL_ADVISORS]`), alongside a total of `1 [quality.restatements_applied_count]` applied restatements. Split monitoring identified `8 [quality.splits_confirmed_count]` confirmed stock splits and `8 [quality.splits_unconfirmed_count]` unconfirmed stock splits.

## Broad Convergence
Broad convergence metrics highlight multi-fund accumulation across specific equities. For Intel Corp, `5 [signal.INTC.funds_buying]` funds reported buying activity representing `$1.39B [signal.INTC.dollars_added]`, with `3 [signal.INTC.hedge_fund_buyers]` hedge fund buyers and `2 [signal.INTC.discretionary_buyers]` discretionary buyers. Micron Technology Inc recorded `5 [signal.MU.funds_buying]` buying funds adding `$3.01B [signal.MU.dollars_added]`, split among `3 [signal.MU.hedge_fund_buyers]` hedge fund buyers and `2 [signal.MU.discretionary_buyers]` discretionary buyers. UnitedHealth Group Inc saw `5 [signal.UNH.funds_buying]` funds purchase `$1.17B [signal.UNH.dollars_added]`, comprising `4 [signal.UNH.hedge_fund_buyers]` hedge fund buyers and `1 [signal.UNH.discretionary_buyers]` discretionary buyer. Chime Finl Inc registered `5 [signal.CHYM.funds_buying]` funds buying `$270.59M [signal.CHYM.dollars_added]`, with `3 [signal.CHYM.hedge_fund_buyers]` hedge fund buyers and `2 [signal.CHYM.discretionary_buyers]` discretionary buyers. Cummins Inc had `5 [signal.CMI.funds_buying]` funds add `$652.90M [signal.CMI.dollars_added]`, including `4 [signal.CMI.hedge_fund_buyers]` hedge fund buyers and `1 [signal.CMI.discretionary_buyers]` discretionary buyer. Goldman Sachs Group Inc logged `5 [signal.GS.funds_buying]` funds buying `$583.68M [signal.GS.dollars_added]`, with `4 [signal.GS.hedge_fund_buyers]` hedge fund buyers and `1 [signal.GS.discretionary_buyers]` discretionary buyer. Humana Inc saw `5 [signal.HUM.funds_buying]` funds buy `$318.21M [signal.HUM.dollars_added]`, split across `4 [signal.HUM.hedge_fund_buyers]` hedge fund buyers and `1 [signal.HUM.discretionary_buyers]` discretionary buyer. Constellation Brands Inc-A attracted `5 [signal.STZ.funds_buying]` funds adding `$215.64M [signal.STZ.dollars_added]`, with `4 [signal.STZ.hedge_fund_buyers]` hedge fund buyers and `1 [signal.STZ.discretionary_buyers]` discretionary buyer.

## Discretionary Convergence
Discretionary convergence analysis tracks collective allocations from Calpers and Temasek Holdings across shared holdings. Micron Technology Inc experienced discretionary additions totaling `$1.34B [discretionary.MU.dollars_added]` across `2 [discretionary.MU.funds_buying]` funds, with Calpers adding `$1.32B [discretionary.MU.CALPERS.dollars_added]` and Temasek Holdings adding `$28.70M [discretionary.MU.TEMASEK_HOLDINGS.dollars_added]`. Intel Corp saw `$667.03M [discretionary.INTC.dollars_added]` added across `2 [discretionary.INTC.funds_buying]` funds, comprising `$224.08M [discretionary.INTC.CALPERS.dollars_added]` from Calpers and `$442.95M [discretionary.INTC.TEMASEK_HOLDINGS.dollars_added]` from Temasek Holdings. Credo Technology Group Holde attracted `$95.22M [discretionary.CRDO.dollars_added]` across `2 [discretionary.CRDO.funds_buying]` funds, with `$10.62M [discretionary.CRDO.CALPERS.dollars_added]` from Calpers and `$84.60M [discretionary.CRDO.TEMASEK_HOLDINGS.dollars_added]` from Temasek Holdings. Cisco Sys Inc registered `$96.49M [discretionary.CSCO.dollars_added]` from `2 [discretionary.CSCO.funds_buying]` funds, split between `$82.69M [discretionary.CSCO.CALPERS.dollars_added]` (Calpers) and `$13.80M [discretionary.CSCO.TEMASEK_HOLDINGS.dollars_added]` (Temasek Holdings). Additional discretionary buying spanned TJX Cos Inc New (`$120.16M [discretionary.TJX.dollars_added]`, `2 [discretionary.TJX.funds_buying]` funds), Intuitive Surgical Inc (`$123.76M [discretionary.ISRG.dollars_added]`, `2 [discretionary.ISRG.funds_buying]` funds), and MSCI Inc (`$161.60M [discretionary.MSCI.dollars_added]`, `2 [discretionary.MSCI.funds_buying]` funds).

## New to the Sample
The reporting period introduced new positions into the sample across several entities. SK Hynix Inc-ADR recorded `3 [new_to_sample.SKHY.funds_buying]` funds buying `$233.79M [new_to_sample.SKHY.dollars_added]`. Freenome Inc saw `3 [new_to_sample.FRNM.funds_buying]` funds add `$20.93M [new_to_sample.FRNM.dollars_added]`. Neutron Holdings Inc attracted `3 [new_to_sample.LIME.funds_buying]` funds purchasing `$15.90M [new_to_sample.LIME.dollars_added]`. Real Remax Group Inc registered `3 [new_to_sample.REAX.funds_buying]` funds adding `$15.40M [new_to_sample.REAX.dollars_added]`. Osisko Gold Group Inc logged `3 [new_to_sample.OGG.funds_buying]` funds buying `$8.02M [new_to_sample.OGG.dollars_added]`. Across the broader sample tracking changes, signals dropped totaled `51 [diff.signals_dropped]`, new signals reached `62 [diff.signals_new]`, and persisted signals included FORM, HUM, OSCR, RBC, and VIAV (`5 [diff.signals_persisted]`).

## What Changed Since Last Quarter
Position value fluctuations varied significantly across asset types and specific securities. Apple Inc (Common Stock) recorded a value change of `$12.52B [diff.mover.AAPL.value_change]` (`0 [diff.mover.AAPL.is_etf]`),

## Mandatory Correction Instructions:
1. Fix all defects identified in the table above.
2. Ensure every figure cited in your text is followed by its bracketed fact id citation: `<figure> [<fact_id>]`.
3. Non-figure facts must be cited as `[<fact_id>]` without figures.
4. Do NOT include URLs, HTML tags, markdown links, or code fences.
5. Keep each narrative block strictly under 150 words.
6. Use the exact canonical section headings:
   - ## Executive Summary
   - ## Data and Coverage
   - ## Broad Convergence
   - ## Discretionary Convergence
   - ## New to the Sample
   - ## What Changed Since Last Quarter
   - ## Sector View
   - ## Data Quality

## Compact Fact Sheet (Reference):

| Fact ID | Semantic Label | Acceptable Display Values |
| :--- | :--- | :--- |
| `coverage.all_reconciled` | Coverage All Reconciled | 1, PASS |
| `coverage.amendments_applied` | Coverage Amendments Applied | 1 |
| `coverage.funds_filed` | Coverage Funds Filed | 7 |
| `coverage.reconciliations_passed` | Coverage Reconciliations Passed | 21 |
| `coverage.reconciliations_total` | Coverage Reconciliations Total | 21 |
| `diff.mover.00214Q104.is_etf` | Mover 00214Q104 is etf | 1, true, ETF |
| `diff.mover.00214Q104.value_change` | Mover 00214Q104 value change | $895,930,596, $895.93M, $895.9M, 895,930,596 |
| `diff.mover.77926X320.is_etf` | Mover 77926X320 is etf | 1, true, ETF |
| `diff.mover.77926X320.value_change` | Mover 77926X320 value change | $796,870,031, $796.87M, $796.9M, 796,870,031 |
| `diff.mover.AAPL.is_etf` | Mover AAPL is etf | 0, false, Common Stock |
| `diff.mover.AAPL.value_change` | Mover AAPL value change | $12,521,804,332, $12.52B, $12.5B, 12,521,804,332 |
| `diff.mover.AXP.is_etf` | Mover AXP is etf | 0, false, Common Stock |
| `diff.mover.AXP.value_change` | Mover AXP value change | -$4,852,711,155, -$4.85B, -$4.9B, -4,852,711,155 |
| `diff.mover.CVX.is_etf` | Mover CVX is etf | 0, false, Common Stock |
| `diff.mover.CVX.value_change` | Mover CVX value change | $2,784,767,588, $2.78B, $2.8B, 2,784,767,588 |
| `diff.mover.IVV.is_etf` | Mover IVV is etf | 1, true, ETF |
| `diff.mover.IVV.value_change` | Mover IVV value change | -$2,497,007,298, -$2.50B, -$2.5B, -2,497,007,298 |
| `diff.mover.MSFT.is_etf` | Mover MSFT is etf | 0, false, Common Stock |
| `diff.mover.MSFT.value_change` | Mover MSFT value change | $6,877,971,767, $6.88B, $6.9B, 6,877,971,767 |
| `diff.mover.NVDA.is_etf` | Mover NVDA is etf | 0, false, Common Stock |
| `diff.mover.NVDA.value_change` | Mover NVDA value change | $3,481,792,370, $3.48B, $3.5B, 3,481,792,370 |
| `diff.mover.SPY.is_etf` | Mover SPY is etf | 1, true, ETF |
| `diff.mover.SPY.value_change` | Mover SPY value change | $1,131,695,627, $1.13B, $1.1B, 1,131,695,627 |
| `diff.mover.VOO.is_etf` | Mover VOO is etf | 1, true, ETF |
| `diff.mover.VOO.value_change` | Mover VOO value change | -$3,275,276,627, -$3.28B, -$3.3B, -3,275,276,627 |
| `diff.signals_dropped` | Diff Signals Dropped | 51 |
| `diff.signals_new` | Diff Signals New | 62 |
| `diff.signals_persisted` | Diff Signals Persisted | 5, FORM, HUM, OSCR, RBC, VIAV |
| `discretionary.ATAT.CALPERS.dollars_added` | Discretionary ATAT CALPERS dollars added | $6,354,017, $6.35M, $6.4M, 6,354,017 |
| `discretionary.ATAT.TEMASEK_HOLDINGS.dollars_added` | Discretionary ATAT TEMASEK HOLDINGS dollars added | $13,306,644, $13.31M, $13.3M, 13,306,644 |
| `discretionary.ATAT.dollars_added` | Discretionary ATAT dollars added | $19,660,661, $19.66M, $19.7M, 19,660,661 |
| `discretionary.ATAT.funds_buying` | Discretionary ATAT funds buying | 2, 2 funds, ATOUR LIFESTYLE HLDGS LTD, Consumer Discretionary |
| `discretionary.CHYM.CALPERS.dollars_added` | Discretionary CHYM CALPERS dollars added | $10,545,870, $10.55M, $10.5M, 10,545,870 |
| `discretionary.CHYM.TEMASEK_HOLDINGS.dollars_added` | Discretionary CHYM TEMASEK HOLDINGS dollars added | $1,492,026, $1.49M, $1.5M, 1,492,026 |
| `discretionary.CHYM.dollars_added` | Discretionary CHYM dollars added | $12,037,896, $12.04M, $12.0M, 12,037,896 |
| `discretionary.CHYM.funds_buying` | Discretionary CHYM funds buying | 2, 2 funds, CHIME FINL INC, Financials |
| `discretionary.CRDO.CALPERS.dollars_added` | Discretionary CRDO CALPERS dollars added | $10,616,055, $10.62M, $10.6M, 10,616,055 |
| `discretionary.CRDO.TEMASEK_HOLDINGS.dollars_added` | Discretionary CRDO TEMASEK HOLDINGS dollars added | $84,600,219, $84.60M, $84.6M, 84,600,219 |
| `discretionary.CRDO.dollars_added` | Discretionary CRDO dollars added | $95,216,274, $95.22M, $95.2M, 95,216,274 |
| `discretionary.CRDO.funds_buying` | Discretionary CRDO funds buying | 2, 2 funds, CREDO TECHNOLOGY GROUP HOLDI, Technology |
| `discretionary.CSCO.CALPERS.dollars_added` | Discretionary CSCO CALPERS dollars added | $82,689,869, $82.69M, $82.7M, 82,689,869 |
| `discretionary.CSCO.TEMASEK_HOLDINGS.dollars_added` | Discretionary CSCO TEMASEK HOLDINGS dollars added | $13,798,489, $13.80M, $13.8M, 13,798,489 |
| `discretionary.CSCO.dollars_added` | Discretionary CSCO dollars added | $96,488,358, $96.49M, $96.5M, 96,488,358 |
| `discretionary.CSCO.funds_buying` | Discretionary CSCO funds buying | 2, 2 funds, CISCO SYS INC, Technology |
| `discretionary.INTC.CALPERS.dollars_added` | Discretionary INTC CALPERS dollars added | $224,075,056, $224.08M, $224.1M, 224,075,056 |
| `discretionary.INTC.TEMASEK_HOLDINGS.dollars_added` | Discretionary INTC TEMASEK HOLDINGS dollars added | $442,952,568, $442.95M, $443.0M, 442,952,568 |
| `discretionary.INTC.dollars_added` | Discretionary INTC dollars added | $667,027,624, $667.03M, $667.0M, 667,027,624 |
| `discretionary.INTC.funds_buying` | Discretionary INTC funds buying | 2, 2 funds, INTEL CORP, Technology |
| `discretionary.ISRG.CALPERS.dollars_added` | Discretionary ISRG CALPERS dollars added | $95,493,396, $95.49M, $95.5M, 95,493,396 |
| `discretionary.ISRG.TEMASEK_HOLDINGS.dollars_added` | Discretionary ISRG TEMASEK HOLDINGS dollars added | $28,271,357, $28.27M, $28.3M, 28,271,357 |
| `discretionary.ISRG.dollars_added` | Discretionary ISRG dollars added | $123,764,753, $123.76M, $123.8M, 123,764,753 |
| `discretionary.ISRG.funds_buying` | Discretionary ISRG funds buying | 2, 2 funds, INTUITIVE SURGICAL INC, Healthcare |
| `discretionary.MSCI.CALPERS.dollars_added` | Discretionary MSCI CALPERS dollars added | $19,058,868, $19.06M, $19.1M, 19,058,868 |
| `discretionary.MSCI.TEMASEK_HOLDINGS.dollars_added` | Discretionary MSCI TEMASEK HOLDINGS dollars added | $142,542,364, $142.54M, $142.5M, 142,542,364 |
| `discretionary.MSCI.dollars_added` | Discretionary MSCI dollars added | $161,601,232, $161.60M, $161.6M, 161,601,232 |
| `discretionary.MSCI.funds_buying` | Discretionary MSCI funds buying | 2, 2 funds, MSCI INC, Industrials |
| `discretionary.MU.CALPERS.dollars_added` | Discretionary MU CALPERS dollars added | $1,316,107,432, $1.32B, $1.3B, 1,316,107,432 |
| `discretionary.MU.TEMASEK_HOLDINGS.dollars_added` | Discretionary MU TEMASEK HOLDINGS dollars added | $28,696,194, $28.70M, $28.7M, 28,696,194 |
| `discretionary.MU.dollars_added` | Discretionary MU dollars added | $1,344,803,626, $1.34B, $1.3B, 1,344,803,626 |
| `discretionary.MU.funds_buying` | Discretionary MU funds buying | 2, 2 funds, MICRON TECHNOLOGY INC, Technology |
| `discretionary.PCOR.CALPERS.dollars_added` | Discretionary PCOR CALPERS dollars added | $1,779,633, $1.78M, $1.8M, 1,779,633 |
| `discretionary.PCOR.TEMASEK_HOLDINGS.dollars_added` | Discretionary PCOR TEMASEK HOLDINGS dollars added | $2,297,247, $2.30M, $2.3M, 2,297,247 |
| `discretionary.PCOR.dollars_added` | Discretionary PCOR dollars added | $4,076,880, $4.08M, $4.1M, 4,076,880 |
| `discretionary.PCOR.funds_buying` | Discretionary PCOR funds buying | 2, 2 funds, PROCORE TECHNOLOGIES INC, Technology |
| `discretionary.TEM.CALPERS.dollars_added` | Discretionary TEM CALPERS dollars added | $9,411,047, $9.41M, $9.4M, 9,411,047 |
| `discretionary.TEM.TEMASEK_HOLDINGS.dollars_added` | Discretionary TEM TEMASEK HOLDINGS dollars added | $2,762,487, $2.76M, $2.8M, 2,762,487 |
| `discretionary.TEM.dollars_added` | Discretionary TEM dollars added | $12,173,534, $12.17M, $12.2M, 12,173,534 |
| `discretionary.TEM.funds_buying` | Discretionary TEM funds buying | 2, 2 funds, TEMPUS AI INC, Technology |
| `discretionary.TJX.CALPERS.dollars_added` | Discretionary TJX CALPERS dollars added | $106,777,345, $106.78M, $106.8M, 106,777,345 |
| `discretionary.TJX.TEMASEK_HOLDINGS.dollars_added` | Discretionary TJX TEMASEK HOLDINGS dollars added | $13,381,304, $13.38M, $13.4M, 13,381,304 |
| `discretionary.TJX.dollars_added` | Discretionary TJX dollars added | $120,158,650, $120.16M, $120.2M, 120,158,650 |
| `discretionary.TJX.funds_buying` | Discretionary TJX funds buying | 2, 2 funds, TJX COS INC NEW, Consumer Discretionary |
| `fund.BERKSHIRE_HATHAWAY.active_positions` | Fund BERKSHIRE_HATHAWAY active positions | 30 |
| `fund.BERKSHIRE_HATHAWAY.aum_equity` | Fund BERKSHIRE_HATHAWAY aum equity | $304,196,581,325, $304.20B, $304.2B, 304,196,581,325 |
| `fund.BERKSHIRE_HATHAWAY.aum_equity_change` | Fund BERKSHIRE_HATHAWAY aum equity change | $4,943,025,079, $4.94B, $4.9B, 4,943,025,079 |
| `fund.BERKSHIRE_HATHAWAY.aum_equity_prev` | Fund BERKSHIRE_HATHAWAY aum equity prev | $299,253,556,246, $299.25B, $299.3B, 299,253,556,246 |
| `fund.BERKSHIRE_HATHAWAY.aum_with_options` | Fund BERKSHIRE_HATHAWAY aum with options | $304,196,581,325, $304.20B, $304.2B, 304,196,581,325 |
| `fund.BERKSHIRE_HATHAWAY.aum_with_options_prev` | Fund BERKSHIRE_HATHAWAY aum with options prev | $299,253,556,246, $299.25B, $299.3B, 299,253,556,246 |
| `fund.BERKSHIRE_HATHAWAY.top10_concentration_pct` | Fund BERKSHIRE_HATHAWAY top10 concentration pct | 89.37%, 89.4%, 89.37, 89.4 |
| `fund.BRIDGEWATER_ASSOCIATES.active_positions` | Fund BRIDGEWATER_ASSOCIATES active positions | 974 |
| `fund.BRIDGEWATER_ASSOCIATES.aum_equity` | Fund BRIDGEWATER_ASSOCIATES aum equity | $22,985,792,515, $22.99B, $23.0B, 22,985,792,515 |
| `fund.BRIDGEWATER_ASSOCIATES.aum_equity_change` | Fund BRIDGEWATER_ASSOCIATES aum equity change | -$1,390,294,015, -$1.39B, -$1.4B, -1,390,294,015 |
| `fund.BRIDGEWATER_ASSOCIATES.aum_equity_prev` | Fund BRIDGEWATER_ASSOCIATES aum equity prev | $24,376,086,530, $24.38B, $24.4B, 24,376,086,530 |
| `fund.BRIDGEWATER_ASSOCIATES.aum_with_options` | Fund BRIDGEWATER_ASSOCIATES aum with options | $22,985,792,515, $22.99B, $23.0B, 22,985,792,515 |
| `fund.BRIDGEWATER_ASSOCIATES.aum_with_options_prev` | Fund BRIDGEWATER_ASSOCIATES aum with options prev | $24,376,086,530, $24.38B, $24.4B, 24,376,086,530 |
| `fund.BRIDGEWATER_ASSOCIATES.top10_concentration_pct` | Fund BRIDGEWATER_ASSOCIATES top10 concentration pct | 28.28%, 28.3%, 28.28, 28.3 |
| `fund.CALPERS.active_positions` | Fund CALPERS active positions | 1,042, 1042 |
| `fund.CALPERS.aum_equity` | Fund CALPERS aum equity | $190,781,947,483, $190.78B, $190.8B, 190,781,947,483 |
| `fund.CALPERS.aum_equity_change` | Fund CALPERS aum equity change | $13,397,453,122, $13.40B, $13.4B, 13,397,453,122 |
| `fund.CALPERS.aum_equity_prev` | Fund CALPERS aum equity prev | $177,384,494,361, $177.38B, $177.4B, 177,384,494,361 |
| `fund.CALPERS.aum_with_options` | Fund CALPERS aum with options | $190,781,947,483, $190.78B, $190.8B, 190,781,947,483 |
| `fund.CALPERS.aum_with_options_prev` | Fund CALPERS aum with options prev | $177,384,494,361, $177.38B, $177.4B, 177,384,494,361 |
| `fund.CALPERS.top10_concentration_pct` | Fund CALPERS top10 concentration pct | 46.27%, 46.3%, 46.27, 46.3 |
| `fund.CITADEL_ADVISORS.active_positions` | Fund CITADEL_ADVISORS active positions | 13,843, 13843 |
| `fund.CITADEL_ADVISORS.aum_equity` | Fund CITADEL_ADVISORS aum equity | $182,485,092,392, $182.49B, $182.5B, 182,485,092,392 |
| `fund.CITADEL_ADVISORS.aum_equity_change` | Fund CITADEL_ADVISORS aum equity change | $8,348,726,671, $8.35B, $8.3B, 8,348,726,671 |
| `fund.CITADEL_ADVISORS.aum_equity_prev` | Fund CITADEL_ADVISORS aum equity prev | $174,136,365,721, $174.14B, $174.1B, 174,136,365,721 |
| `fund.CITADEL_ADVISORS.aum_with_options` | Fund CITADEL_ADVISORS aum with options | $899,604,780,240, $899.60B, $899.6B, 899,604,780,240 |
| `fund.CITADEL_ADVISORS.aum_with_options_prev` | Fund CITADEL_ADVISORS aum with options prev | $875,011,794,337, $875.01B, $875.0B, 875,011,794,337 |
| `fund.CITADEL_ADVISORS.top10_concentration_pct` | Fund CITADEL_ADVISORS top10 concentration pct | 22.27%, 22.3%, 22.27, 22.3 |
| `fund.RENAISSANCE_TECHNOLOGIES.active_positions` | Fund RENAISSANCE_TECHNOLOGIES active positions | 3,151, 3151 |
| `fund.RENAISSANCE_TECHNOLOGIES.aum_equity` | Fund RENAISSANCE_TECHNOLOGIES aum equity | $73,424,247,652, $73.42B, $73.4B, 73,424,247,652 |
| `fund.RENAISSANCE_TECHNOLOGIES.aum_equity_change` | Fund RENAISSANCE_TECHNOLOGIES aum equity change | $806,375,678, $806.38M, $806.4M, 806,375,678 |
| `fund.RENAISSANCE_TECHNOLOGIES.aum_equity_prev` | Fund RENAISSANCE_TECHNOLOGIES aum equity prev | $72,617,871,974, $72.62B, $72.6B, 72,617,871,974 |
| `fund.RENAISSANCE_TECHNOLOGIES.aum_with_options` | Fund RENAISSANCE_TECHNOLOGIES aum with options | $73,424,247,652, $73.42B, $73.4B, 73,424,247,652 |
| `fund.RENAISSANCE_TECHNOLOGIES.aum_with_options_prev` | Fund RENAISSANCE_TECHNOLOGIES aum with options prev | $72,617,871,974, $72.62B, $72.6B, 72,617,871,974 |
| `fund.RENAISSANCE_TECHNOLOGIES.top10_concentration_pct` | Fund RENAISSANCE_TECHNOLOGIES top10 concentration pct | 11.97%, 12.0%, 11.97, 12.0 |
| `fund.TEMASEK_HOLDINGS.active_positions` | Fund TEMASEK_HOLDINGS active positions | 190 |
| `fund.TEMASEK_HOLDINGS.aum_equity` | Fund TEMASEK_HOLDINGS aum equity | $36,397,341,872, $36.40B, $36.4B, 36,397,341,872 |
| `fund.TEMASEK_HOLDINGS.aum_equity_change` | Fund TEMASEK_HOLDINGS aum equity change | -$104,523,925, -$104.52M, -$104.5M, -104,523,925 |
| `fund.TEMASEK_HOLDINGS.aum_equity_prev` | Fund TEMASEK_HOLDINGS aum equity prev | $36,501,865,797, $36.50B, $36.5B, 36,501,865,797 |
| `fund.TEMASEK_HOLDINGS.aum_with_options` | Fund TEMASEK_HOLDINGS aum with options | $36,700,848,637, $36.70B, $36.7B, 36,700,848,637 |
| `fund.TEMASEK_HOLDINGS.aum_with_options_prev` | Fund TEMASEK_HOLDINGS aum with options prev | $37,253,810,301, $37.25B, $37.3B, 37,253,810,301 |
| `fund.TEMASEK_HOLDINGS.top10_concentration_pct` | Fund TEMASEK_HOLDINGS top10 concentration pct | 52.65%, 52.6%, 52.65, 52.6 |
| `fund.TWO_SIGMA_INVESTMENTS.active_positions` | Fund TWO_SIGMA_INVESTMENTS active positions | 4,830, 4830 |
| `fund.TWO_SIGMA_INVESTMENTS.aum_equity` | Fund TWO_SIGMA_INVESTMENTS aum equity | $137,680,177,265, $137.68B, $137.7B, 137,680,177,265 |
| `fund.TWO_SIGMA_INVESTMENTS.aum_equity_change` | Fund TWO_SIGMA_INVESTMENTS aum equity change | $4,797,176,273, $4.80B, $4.8B, 4,797,176,273 |
| `fund.TWO_SIGMA_INVESTMENTS.aum_equity_prev` | Fund TWO_SIGMA_INVESTMENTS aum equity prev | $132,883,000,992, $132.88B, $132.9B, 132,883,000,992 |
| `fund.TWO_SIGMA_INVESTMENTS.aum_with_options` | Fund TWO_SIGMA_INVESTMENTS aum with options | $141,912,496,371, $141.91B, $141.9B, 141,912,496,371 |
| `fund.TWO_SIGMA_INVESTMENTS.aum_with_options_prev` | Fund TWO_SIGMA_INVESTMENTS aum with options prev | $138,117,670,065, $138.12B, $138.1B, 138,117,670,065 |
| `fund.TWO_SIGMA_INVESTMENTS.top10_concentration_pct` | Fund TWO_SIGMA_INVESTMENTS top10 concentration pct | 8.75%, 8.8%, 8.75, 8.8 |
| `market.aum_equity` | Market Aum Equity | $947,951,180,504, $947.95B, $948.0B, 947,951,180,504 |
| `market.aum_equity_change` | Market Aum Equity Change | $30,797,938,883, $30.80B, $30.8B, 30,797,938,883 |
| `market.aum_equity_change_pct` | Market Aum Equity Change Pct | 3.36%, 3.4%, 3.36, 3.4 |
| `market.aum_equity_prev` | Market Aum Equity Prev | $917,153,241,621, $917.15B, $917.2B, 917,153,241,621 |
| `market.aum_with_options` | Market Aum With Options | $1,669,606,694,223, $1.67T, $1.7T, 1,669,606,694,223 |
| `market.aum_with_options_change` | Market Aum With Options Change | $45,591,410,409, $45.59B, $45.6B, 45,591,410,409 |
| `market.aum_with_options_change_pct` | Market Aum With Options Change Pct | 2.81%, 2.8%, 2.81, 2.8 |
| `market.aum_with_options_prev` | Market Aum With Options Prev | $1,624,015,283,814, $1.62T, $1.6T, 1,624,015,283,814 |
| `market.options_aum` | Market Options Aum | $721,655,513,719, $721.66B, $721.7B, 721,655,513,719 |
| `market.options_pct_of_total` | Market Options Pct Of Total | 43.22%, 43.2%, 43.22, 43.2 |
| `market.signals_discretionary` | Market Signals Discretionary | 11 |
| `market.signals_etf` | Market Signals Etf | 11 |
| `market.signals_hedge_only` | Market Signals Hedge Only | 22 |
| `market.signals_new_to_sample` | Market Signals New To Sample | 5 |
| `market.signals_total` | Market Signals Total | 71 |
| `market.signals_with_discretionary` | Market Signals With Discretionary | 49 |
| `new_to_sample.FRNM.dollars_added` | New to Sample FRNM dollars added | $20,931,594, $20.93M, $20.9M, 20,931,594 |
| `new_to_sample.FRNM.funds_buying` | New to Sample FRNM funds buying | 3, 3 funds, FREENOME INC, Unknown |
| `new_to_sample.LIME.dollars_added` | New to Sample LIME dollars added | $15,901,655, $15.90M, $15.9M, 15,901,655 |
| `new_to_sample.LIME.funds_buying` | New to Sample LIME funds buying | 3, 3 funds, NEUTRON HOLDINGS INC, Unknown |
| `new_to_sample.OGG.dollars_added` | New to Sample OGG dollars added | $8,024,744, $8.02M, $8.0M, 8,024,744 |
| `new_to_sample.OGG.funds_buying` | New to Sample OGG funds buying | 3, 3 funds, OSISKO GOLD GROUP INC, Unknown |
| `new_to_sample.REAX.dollars_added` | New to Sample REAX dollars added | $15,402,744, $15.40M, $15.4M, 15,402,744 |
| `new_to_sample.REAX.funds_buying` | New to Sample REAX funds buying | 3, 3 funds, REAL REMAX GROUP INC, Unknown |
| `new_to_sample.SKHY.dollars_added` | New to Sample SKHY dollars added | $233,786,896, $233.79M, $233.8M, 233,786,896 |
| `new_to_sample.SKHY.funds_buying` | New to Sample SKHY funds buying | 3, 3 funds, SK HYNIX INC-ADR, Unknown |
| `quality.restatement.CITADEL_ADVISORS` | Restatement Citadel Advisors | 1, 0001104659-26-104387, RESTATEMENT, 2026-09-02 |
| `quality.restatements_applied_count` | quality.restatements_applied_count | 1 |
| `quality.split.38747T583.unconfirmed` | Split 38747T583 unconfirmed | 2-for-1, 2.0, 2, UNCONFIRMED |
| `quality.split.46092D665.unconfirmed` | Split 46092D665 unconfirmed | 3-for-1, 3.0, 3, UNCONFIRMED |
| `quality.split.46152A395.unconfirmed` | Split 46152A395 unconfirmed | 2-for-1, 2.0, 2, UNCONFIRMED |
| `quality.split.APH.confirmed` | Split APH confirmed | 2-for-1, 2.0, 2, CONFIRMED |
| `quality.split.BKNG.confirmed` | Split BKNG confirmed | 25-for-1, 25.0, 25, CONFIRMED |
| `quality.split.CRWD.confirmed` | Split CRWD confirmed | 4-for-1, 4.0, 4, CONFIRMED |
| `quality.split.CVNA.confirmed` | Split CVNA confirmed | 5-for-1, 5.0, 5, CONFIRMED |
| `quality.split.DYAI.unconfirmed` | Split DYAI unconfirmed | 2-for-1, 2.0, 2, UNCONFIRMED |
| `quality.split.GLNK.unconfirmed` | Split GLNK unconfirmed | 0.5, 0.5000, UNCONFIRMED, 1-for-2 (Reverse) |
| `quality.split.KLAC.confirmed` | Split KLAC confirmed | 10-for-1, 10.0, 10, CONFIRMED |
| `quality.split.MLI.confirmed` | Split MLI confirmed | 2-for-1, 2.0, 2, CONFIRMED |
| `quality.split.MNST.confirmed` | Split MNST confirmed | 2-for-1, 2.0, 2, CONFIRMED |
| `quality.split.PODC.unconfirmed` | Split PODC unconfirmed | 2-for-1, 2.0, 2, UNCONFIRMED |
| `quality.split.SDGR.unconfirmed` | Split SDGR unconfirmed | 0.5, 0.5000, UNCONFIRMED, 1-for-2 (Reverse) |
| `quality.split.SFBS.confirmed` | Split SFBS confirmed | 2-for-1, 2.0, 2, CONFIRMED |
| `quality.split.TTI.unconfirmed` | Split TTI unconfirmed | 2-for-1, 2.0, 2, UNCONFIRMED |
| `quality.splits_confirmed_count` | quality.splits_confirmed_count | 8 |
| `quality.splits_unconfirmed_count` | quality.splits_unconfirmed_count | 8 |
| `sector.Communication_Services.fund_count` | Sector Communication_Services fund count | 7 |
| `sector.Communication_Services.value_change` | Sector Communication_Services value change | -$108,248,506, -$108.25M, -$108.2M, -108,248,506 |
| `sector.Communication_Services.value_change_pct` | Sector Communication_Services value change pct | -0.70%, -0.7%, -0.70, -0.7 |
| `sector.Communication_Services.value_prev_usd` | Sector Communication_Services value prev usd | $15,489,395,226, $15.49B, $15.5B, 15,489,395,226 |
| `sector.Communication_Services.value_usd` | Sector Communication_Services value usd | $15,381,146,720, $15.38B, $15.4B, 15,381,146,720 |
| `sector.Consumer_Discretionary.fund_count` | Sector Consumer_Discretionary fund count | 7 |
| `sector.Consumer_Discretionary.value_change` | Sector Consumer_Discretionary value change | -$487,850,669, -$487.85M, -$487.9M, -487,850,669 |
| `sector.Consumer_Discretionary.value_change_pct` | Sector Consumer_Discretionary value change pct | -0.91%, -0.9%, -0.91, -0.9 |
| `sector.Consumer_Discretionary.value_prev_usd` | Sector Consumer_Discretionary value prev usd | $53,379,148,119, $53.38B, $53.4B, 53,379,148,119 |
| `sector.Consumer_Discretionary.value_usd` | Sector Consumer_Discretionary value usd | $52,891,297,450, $52.89B, $52.9B, 52,891,297,450 |
| `sector.Consumer_Staples.fund_count` | Sector Consumer_Staples fund count | 7 |
| `sector.Consumer_Staples.value_change` | Sector Consumer_Staples value change | $3,397,679,049, $3.40B, $3.4B, 3,397,679,049 |
| `sector.Consumer_Staples.value_change_pct` | Sector Consumer_Staples value change pct | 5.30%, 5.3%, 5.30, 5.3 |
| `sector.Consumer_Staples.value_prev_usd` | Sector Consumer_Staples value prev usd | $64,089,430,721, $64.09B, $64.1B, 64,089,430,721 |
| `sector.Consumer_Staples.value_usd` | Sector Consumer_Staples value usd | $67,487,109,770, $67.49B, $67.5B, 67,487,109,770 |
| `sector.Energy.fund_count` | Sector Energy fund count | 7 |
| `sector.Energy.value_change` | Sector Energy value change | $4,487,788,206, $4.49B, $4.5B, 4,487,788,206 |
| `sector.Energy.value_change_pct` | Sector Energy value change pct | 9.72%, 9.7%, 9.72, 9.7 |
| `sector.Energy.value_prev_usd` | Sector Energy value prev usd | $46,153,911,052, $46.15B, $46.2B, 46,153,911,052 |
| `sector.Energy.value_usd` | Sector Energy value usd | $50,641,699,258, $50.64B, $50.6B, 50,641,699,258 |
| `sector.Financials.fund_count` | Sector Financials fund count | 7 |
| `sector.Financials.value_change` | Sector Financials value change | -$6,176,830,563, -$6.18B, -$6.2B, -6,176,830,563 |
| `sector.Financials.value_change_pct` | Sector Financials value change pct | -3.49%, -3.5%, -3.49, -3.5 |
| `sector.Financials.value_prev_usd` | Sector Financials value prev usd | $176,843,836,392, $176.84B, $176.8B, 176,843,836,392 |
| `sector.Financials.value_usd` | Sector Financials value usd | $170,667,005,829, $170.67B, $170.7B, 170,667,005,829 |
| `sector.Healthcare.fund_count` | Sector Healthcare fund count | 7 |
| `sector.Healthcare.value_change` | Sector Healthcare value change | $513,027,162, $513.03M, $513.0M, 513,027,162 |
| `sector.Healthcare.value_change_pct` | Sector Healthcare value change pct | 0.82%, 0.8%, 0.82, 0.8 |
| `sector.Healthcare.value_prev_usd` | Sector Healthcare value prev usd | $62,364,821,688, $62.36B, $62.4B, 62,364,821,688 |
| `sector.Healthcare.value_usd` | Sector Healthcare value usd | $62,877,848,850, $62.88B, $62.9B, 62,877,848,850 |
| `sector.Industrials.fund_count` | Sector Industrials fund count | 7 |
| `sector.Industrials.value_change` | Sector Industrials value change | -$129,108,945, -$129.11M, -$129.1M, -129,108,945 |
| `sector.Industrials.value_change_pct` | Sector Industrials value change pct | -0.20%, -0.2%, -0.20, -0.2 |
| `sector.Industrials.value_prev_usd` | Sector Industrials value prev usd | $64,894,786,234, $64.89B, $64.9B, 64,894,786,234 |
| `sector.Industrials.value_usd` | Sector Industrials value usd | $64,765,677,289, $64.77B, $64.8B, 64,765,677,289 |
| `sector.Materials.fund_count` | Sector Materials fund count | 7 |
| `sector.Materials.value_change` | Sector Materials value change | -$1,911,118,143, -$1.91B, -$1.9B, -1,911,118,143 |
| `sector.Materials.value_change_pct` | Sector Materials value change pct | -9.03%, -9.0%, -9.03, -9.0 |
| `sector.Materials.value_prev_usd` | Sector Materials value prev usd | $21,173,583,105, $21.17B, $21.2B, 21,173,583,105 |
| `sector.Materials.value_usd` | Sector Materials value usd | $19,262,464,962, $19.26B, $19.3B, 19,262,464,962 |
| `sector.Real_Estate.fund_count` | Sector Real_Estate fund count | 6 |
| `sector.Real_Estate.value_change` | Sector Real_Estate value change | -$424,074,418, -$424.07M, -$424.1M, -424,074,418 |
| `sector.Real_Estate.value_change_pct` | Sector Real_Estate value change pct | -3.41%, -3.4%, -3.41, -3.4 |
| `sector.Real_Estate.value_prev_usd` | Sector Real_Estate value prev usd | $12,433,810,488, $12.43B, $12.4B, 12,433,810,488 |
| `sector.Real_Estate.value_usd` | Sector Real_Estate value usd | $12,009,736,070, $12.01B, $12.0B, 12,009,736,070 |
| `sector.Technology.fund_count` | Sector Technology fund count | 7 |
| `sector.Technology.value_change` | Sector Technology value change | $27,171,226,075, $27.17B, $27.2B, 27,171,226,075 |
| `sector.Technology.value_change_pct` | Sector Technology value change pct | 9.59%, 9.6%, 9.59, 9.6 |
| `sector.Technology.value_prev_usd` | Sector Technology value prev usd | $283,282,472,109, $283.28B, $283.3B, 283,282,472,109 |
| `sector.Technology.value_usd` | Sector Technology value usd | $310,453,698,184, $310.45B, $310.5B, 310,453,698,184 |
| `sector.Unknown.fund_count` | Sector Unknown fund count | 7 |
| `sector.Unknown.note` | Sector Unknown note | 1 |
| `sector.Unknown.value_change` | Sector Unknown value change | $4,547,408,787, $4.55B, $4.5B, 4,547,408,787 |
| `sector.Unknown.value_change_pct` | Sector Unknown value change pct | 4.46%, 4.5%, 4.46, 4.5 |
| `sector.Unknown.value_prev_usd` | Sector Unknown value prev usd | $101,916,390,816, $101.92B, $101.9B, 101,916,390,816 |
| `sector.Unknown.value_usd` | Sector Unknown value usd | $106,463,799,603, $106.46B, $106.5B, 106,463,799,603 |
| `sector.Utilities.fund_count` | Sector Utilities fund count | 5 |
| `sector.Utilities.value_change` | Sector Utilities value change | -$81,959,152, -$81.96M, -$82.0M, -81,959,152 |
| `sector.Utilities.value_change_pct` | Sector Utilities value change pct | -0.54%, -0.5%, -0.54, -0.5 |
| `sector.Utilities.value_prev_usd` | Sector Utilities value prev usd | $15,131,655,671, $15.13B, $15.1B, 15,131,655,671 |
| `sector.Utilities.value_usd` | Sector Utilities value usd | $15,049,696,519, $15.05B, $15.0B, 15,049,696,519 |
| `signal.CHYM.discretionary_buyers` | Broad Signal CHYM discretionary buyers | 2 |
| `signal.CHYM.dollars_added` | Broad Signal CHYM dollars added | $270,585,490, $270.59M, $270.6M, 270,585,490 |
| `signal.CHYM.funds_buying` | Broad Signal CHYM funds buying | 5, 5 funds, CHIME FINL INC, Financials |
| `signal.CHYM.hedge_fund_buyers` | Broad Signal CHYM hedge fund buyers | 3 |
| `signal.CMI.discretionary_buyers` | Broad Signal CMI discretionary buyers | 1 |
| `signal.CMI.dollars_added` | Broad Signal CMI dollars added | $652,896,438, $652.90M, $652.9M, 652,896,438 |
| `signal.CMI.funds_buying` | Broad Signal CMI funds buying | 5, 5 funds, CUMMINS INC, Industrials |
| `signal.CMI.hedge_fund_buyers` | Broad Signal CMI hedge fund buyers | 4 |
| `signal.GS.discretionary_buyers` | Broad Signal GS discretionary buyers | 1 |
| `signal.GS.dollars_added` | Broad Signal GS dollars added | $583,677,292, $583.68M, $583.7M, 583,677,292 |
| `signal.GS.funds_buying` | Broad Signal GS funds buying | 5, 5 funds, GOLDMAN SACHS GROUP INC, Financials |
| `signal.GS.hedge_fund_buyers` | Broad Signal GS hedge fund buyers | 4 |
| `signal.HUM.discretionary_buyers` | Broad Signal HUM discretionary buyers | 1 |
| `signal.HUM.dollars_added` | Broad Signal HUM dollars added | $318,205,723, $318.21M, $318.2M, 318,205,723 |
| `signal.HUM.funds_buying` | Broad Signal HUM funds buying | 5, 5 funds, HUMANA INC, Healthcare |
| `signal.HUM.hedge_fund_buyers` | Broad Signal HUM hedge fund buyers | 4 |
| `signal.INTC.discretionary_buyers` | Broad Signal INTC discretionary buyers | 2 |
| `signal.INTC.dollars_added` | Broad Signal INTC dollars added | $1,389,334,597, $1.39B, $1.4B, 1,389,334,597 |
| `signal.INTC.funds_buying` | Broad Signal INTC funds buying | 5, 5 funds, INTEL CORP, Technology |
| `signal.INTC.hedge_fund_buyers` | Broad Signal INTC hedge fund buyers | 3 |
| `signal.MU.discretionary_buyers` | Broad Signal MU discretionary buyers | 2 |
| `signal.MU.dollars_added` | Broad Signal MU dollars added | $3,011,130,465, $3.01B, $3.0B, 3,011,130,465 |
| `signal.MU.funds_buying` | Broad Signal MU funds buying | 5, 5 funds, MICRON TECHNOLOGY INC, Technology |
| `signal.MU.hedge_fund_buyers` | Broad Signal MU hedge fund buyers | 3 |
| `signal.STZ.discretionary_buyers` | Broad Signal STZ discretionary buyers | 1 |
| `signal.STZ.dollars_added` | Broad Signal STZ dollars added | $215,642,278, $215.64M, $215.6M, 215,642,278 |
| `signal.STZ.funds_buying` | Broad Signal STZ funds buying | 5, 5 funds, CONSTELLATION BRANDS INC-A, Consumer Staples |
| `signal.STZ.hedge_fund_buyers` | Broad Signal STZ hedge fund buyers | 4 |
| `signal.UNH.discretionary_buyers` | Broad Signal UNH discretionary buyers | 1 |
| `signal.UNH.dollars_added` | Broad Signal UNH dollars added | $1,172,959,741, $1.17B, $1.2B, 1,172,959,741 |
| `signal.UNH.funds_buying` | Broad Signal UNH funds buying | 5, 5 funds, UNITEDHEALTH GROUP INC, Healthcare |
| `signal.UNH.hedge_fund_buyers` | Broad Signal UNH hedge fund buyers | 4 |
| `signal.nan.discretionary_buyers` | Broad Signal nan discretionary buyers | 1 |
| `signal.nan.discretionary_buyers` | Broad Signal nan discretionary buyers | 1 |
| `signal.nan.dollars_added` | Broad Signal nan dollars added | $336,028,565, $336.03M, $336.0M, 336,028,565 |
| `signal.nan.dollars_added` | Broad Signal nan dollars added | $190,891,628, $190.89M, $190.9M, 190,891,628 |
| `signal.nan.funds_buying` | Broad Signal nan funds buying | 5, 5 funds, CRH PLC, Unknown |
| `signal.nan.funds_buying` | Broad Signal nan funds buying | 5, 5 funds, BJS WHSL CLUB HLDGS INC, Unknown |
| `signal.nan.hedge_fund_buyers` | Broad Signal nan hedge fund buyers | 4 |
| `signal.nan.hedge_fund_buyers` | Broad Signal nan hedge fund buyers | 4 |
