# Quarterly 13F Research Note Review Gate — 2026-Q3

## 1. Quarter-over-Quarter Diff Summary (`diff.md`)

### 1. Headline Portfolio & Signal Metrics
- **Equity-only AUM (excludes options; includes ETFs)**: `$917,153,241,621` (2026-Q2) -> `$947,951,180,504` (2026-Q3) (`+30,797,938,883` / `+3.36%`)
- **Total 13F AUM (Incl. Options)**: `$1,624,015,283,814` (2026-Q2) -> `$1,669,606,694,223` (2026-Q3) (`+45,591,410,409` / `+2.81%`)
- **Broad Convergence Signals (4+ Funds)**: `71` (`22` hedge-fund-only, `49` including discretionary)
- **Discretionary Convergence Signals (2+ of 3 Discretionary Funds)**: `11`
- **New-to-Sample Signals (3+ Funds, No Prior Holders)**: `5`
### 2. Convergence Signal Diff vs Prior Quarter
- **Signals Persisted (5)**: `FORM`, `HUM`, `OSCR`, `RBC`, `VIAV`
- **New Signals (62)**: `ABNB`, `ALAB`, `ALL`, `ARM`, `AXP`, `AZN`, `BKNG`, `BNY`, `BTI`, `CARR`, `CAT`, `CCL`, `CHYM`, `CIEN`, `CMI`, `COR`, `CORT`, `CRS`, `CSCO`, `CSGP`, `DUK`, `EBAY`, `FE`, `FFIV`, `GE`, `GKOS`, `GLW`, `GS`, `HEI`, `INTC`, `JEF`, `KEYS`, `KLIC`, `KMPR`, `KRYS`, `LEN/B/LEN`, `LPLA`, `LRCX`, `MA`, `META`, `MGY`, `MKSI`, `MU`, `PCAR`, `PCOR`, `RBRK`, `REGN`, `RPM`, `SOC`, `STRL`, `STZ`, `SYNA`, `TMUS`, `TREX`, `U`, `UNH`, `VRT`, `VSH`, `VTRS`, `WDC`, `WEX`, `nan`
- **Dropped Signals (51)**: `ACN`, `AEM`, `AMD`, `AXS`, `BALL`, `BBIO`, `BKSY`, `BLK`, `CASY`, `CBRE`, `CHDN`, `CMG`, `CNM`, `COF`, `CRI`, `DOW`, `ED`, `EFX`, `FHN`, `FIVE`, `GFI`, `GNTX`, `HAL`, `ICE`, `INGR`, `IT`, `KMB`, `KVUE`, `LULU`, `LYB`, `MCHP`, `MDT`, `MMS`, `MPWR`, `NFLX`, `NI`, `NOVT`, `ON`, `PBR`, `PCG`, `RL`, `RTX`, `SANM`, `SHEL`, `SPGI`, `STX`, `SU`, `UGI`, `WFC`, `WMT`, `ZTS`
### 3. Top Position Movers (Equity-only AUM)
### Top 5 Operating Company Position Movers
| Rank | Ticker | Company | 2026-Q2 Value | 2026-Q3 Value | QoQ Change |
| :--- | :--- | :--- | ---: | ---: | ---: |
| 1 | `AAPL` | APPLE INC | $78,557,728,582 | $91,079,532,914 | +$12,521,804,332 |
| 2 | `MSFT` | MICROSOFT CORP | $9,234,153,943 | $16,112,125,710 | +$6,877,971,767 |
| 3 | `AXP` | AMERICAN EXPRESS CO | $51,771,457,190 | $46,918,746,035 | -$4,852,711,155 |
| 4 | `NVDA` | NVIDIA CORPORATION | $16,714,208,978 | $20,196,001,348 | +$3,481,792,370 |
| 5 | `CVX` | CHEVRON CORP | $15,690,083,965 | $18,474,851,553 | +$2,784,767,588 |
### Top 5 ETF Position Movers
| Rank | Ticker | Company | 2026-Q2 Value | 2026-Q3 Value | QoQ Change |
| :--- | :--- | :--- | ---: | ---: | ---: |

## 2. Deterministic Validation Audit: **PASS**

- **Overall Status**: **PASS** (1137 checks executed, 0 final defects)

| Rule | Final Status | Final Defects | Retry Defects Caught |
| :--- | :---: | :---: | :---: |
| **R1** (Number Grounding) | PASS | 0 | 0 |
| **R2** (Citation Integrity) | PASS | 0 | 0 |
| **R3** (Tracked Entities) | PASS | 0 | 0 |
| **R4** (Entity Binding) | PASS | 0 | 9 |
| **R5** (Banned Predictions/Advice) | PASS | 0 | 0 |
| **R6** (Causal Claims) | PASS | 0 | 0 |
| **R7** (Required Content & Limits) | PASS | 0 | 0 |
| **R8** (Stale Superseded Data) | PASS | 0 | 0 |
| **R9** (Formatting & Length Cap) | PASS | 0 | 1 |

## 3. Execution & LLM Metrics

| Metric | Value |
| :--- | :--- |
| **Period** | `2026-Q3` |
| **Execution Mode** | `standard` |
| **LLM Mode** | `gemini` |
| **Model** | `gemini-3.5-flash-lite` |
| **Narrative Attempts** | `3` |
| **Final Narrative Status** | `fallback_after_failed_validation` |

### Stage Timings

| Stage | Duration (s) |
| :--- | ---: |
| `detect` | `6.282s` |
| `ingest` | `30.168s` |
| `facts` | `4.078s` |
| `narrate` | `14.503s` |
| `validate` | `0.007s` |
| `review` | `0.000s` |
| **Total** | **`55.038s`** |

## 4. Mandatory Human Reviewer Checklist

- [ ] **Spot-check 3 cited figures against the filings XML or cover pages** (verify 3 cited numbers in `reports/2026-Q3/final_cited.md` against raw SEC Form 13F)
- [ ] **Check issuer names against nameOfIssuer** (verify deterministic `nameOfIssuer` display names and share-class merges such as `GOOGL/GOOG`)
- [ ] **Confirm all required limitations are present** (verify all 6 required `limit.*` disclosures appear in `reports/2026-Q3/final.md`)
- [ ] **Confirm no predictive language or ungrounded causal claims** (verify absence of forward-looking return predictions, trade advice, or causal claims)

## 5. Published Artifacts

- Clean Research Note: [`reports/2026-Q3/final.md`](reports/2026-Q3/final.md)
- Cited Research Note: [`reports/2026-Q3/final_cited.md`](reports/2026-Q3/final_cited.md)
- Validation Report: [`reports/2026-Q3/validation_report.md`](reports/2026-Q3/validation_report.md)
- QoQ Diff Summary: [`reports/2026-Q3/diff.md`](reports/2026-Q3/diff.md)
- Facts Bundle: [`reports/2026-Q3/facts.json`](reports/2026-Q3/facts.json)
- Run Metadata: [`reports/2026-Q3/run.json`](reports/2026-Q3/run.json)
- Broad Signals CSV: [`reports/2026-Q3/exports/signals.csv`](reports/2026-Q3/exports/signals.csv)
- Discretionary Signals CSV: [`reports/2026-Q3/exports/discretionary.csv`](reports/2026-Q3/exports/discretionary.csv)
- New-to-Sample CSV: [`reports/2026-Q3/exports/new_to_sample.csv`](reports/2026-Q3/exports/new_to_sample.csv)
- Fund Summary CSV: [`reports/2026-Q3/exports/fund_summary.csv`](reports/2026-Q3/exports/fund_summary.csv)
