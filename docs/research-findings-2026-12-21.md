# TradingOS Market Research Findings — 21 December 2026

**Research status:** first evidence-led baseline; desk research only. No customer interviews or willingness-to-pay validation have been conducted.

## Executive interpretation

The evidence supports investigating a broad trader-workflow problem, but it does not yet prove a commercial opportunity. The most promising initial product wedge is an **auditable research-to-review workbench**: hypothesis capture, realistic strategy evaluation, deterministic risk checks, and post-trade learning. Avoid positioning the product as an AI that makes users profitable or as another generic signal feed.

## Evidence: Indian derivatives participation and outcomes

1. SEBI's August 2026 study of FY25–FY26 reports that active individual equity-derivatives traders fell 18% year over year, from 106.2 lakh to 87.5 lakh. New entries fell about 40%; approximately 46 lakh FY25 participants did not trade in FY26. The report says 87.7% of individual traders were loss-makers in FY26 and average loss per person rose about 2% to ₹1.17 lakh. The report's definitions and footnotes matter: its executive summary distinguishes gross from net outcomes and not every headline number is net of transaction costs. Read the full report before using figures in marketing.
2. SEBI's September 2024 FY22–FY24 study reported 93% of individual equity F&O traders incurred losses, with aggregate losses exceeding ₹1.8 lakh crore over three years.

**Implication:** there is a consequential user problem and a large affected population. **Not established:** that traders want a new workbench, that software can improve outcomes, or that users will pay.

## Evidence: behavioural and execution frictions

- A 2024 study, *Feedback Trading: The Intraday Case of Retail Derivatives*, finds retail traders' intraday contrarian/feedback behaviour is associated with losses on the day positions are opened; the authors attribute the losses primarily to bid-ask spreads and timing inability. This supports measuring execution friction and decision timing rather than focusing only on entry signals.
- A 2024 study, *Overconfidence, financial literacy and excessive trading*, finds overconfidence is associated with more frequent trading and higher transaction costs in its brokerage dataset. Its results do not support a simplistic claim that overconfident investors necessarily perform worse; the product should measure activity and costs without moralising.
- A 2022 *Journal of Financial Economics* study finds attention triggers can increase retail investors' risk-taking; the reported leverage of attention-triggered trades was higher. This is a reason to avoid engagement mechanics that push users toward more trades.
- Research on investor attention and information avoidance suggests that people may pay selective attention to gains and avoid looking at losses. A useful review tool should make complete, balanced performance and risk information easy to inspect.

## Competitive landscape: baseline observations

| Product | Existing strength evidenced publicly | Strategic implication |
|---|---|---|
| TradingView | Charting, indicators, alerts, screeners, strategy ecosystem and global paper trading | Do not compete on charts alone; investigate workflow, experiment reproducibility and risk/journal integration |
| Sensibull | Options chain, strategy builder, payoff/Greeks analysis, draft portfolios, position analysis and education | Options analysis is already served; seek gaps across research provenance, cross-strategy testing and process review |
| Tradetron | No-code strategy creation/testing and paid live-strategy capacity tiers | Automation and strategy deployment are established categories; differentiate on validation quality, audit and risk governance |
| Streak | Official notice says platform services were discontinued on 10 December 2026 | Verify market/customer migration before interpreting this as an opening; closure alone does not prove demand or competitor weakness |

Competitor features are taken from their own public pages and are not an independent product-quality assessment.

## Initial problem hypotheses (not yet validated)

1. **Backtest credibility:** users can optimise rules against historical data without sufficiently understanding look-ahead bias, selection bias, costs, slippage or out-of-sample degradation.
2. **Fragmented workflow:** research, charts, options analytics, broker positions, risk calculations and journaling live in separate tools.
3. **Weak feedback loop:** traders do not consistently record the original thesis, invalidation, planned risk and post-trade explanation.
4. **Risk visibility:** exposure, correlated positions, event risk and portfolio-level drawdown may be harder to understand than a single trade payoff.
5. **Information overload:** news, alerts and social content can trigger activity without improving decision quality.
6. **Beginner knowledge gap:** instrument mechanics, leverage, option decay, liquidity and transaction costs are difficult to learn safely.

## Provisional prioritisation

| Opportunity | Severity | Evidence strength | Differentiation potential | MVP feasibility | Current view |
|---|---:|---:|---:|---:|---|
| Research → hypothesis → journal loop | High | Medium | Medium–High | High | Best initial wedge to test |
| Backtest validity and experiment tracking | High | Medium–High | High | Medium | Strong second pillar |
| Deterministic risk and exposure workbench | High | Medium | Medium | High | Essential foundation |
| AI-generated trade signals | Unclear | Low | Low | Medium | Do not lead with this |
| Autonomous live execution | High risk | Low | Unclear | Low | Out of MVP |

Scores are qualitative hypotheses, not measured market data.

## Product direction recommended for validation

Build a workflow that makes a trader's reasoning inspectable:

1. Capture a falsifiable thesis, timeframe, instrument, entry/exit logic and invalidation.
2. Attach dated source material and market-data provenance.
3. Test a versioned rule with realistic costs, slippage and out-of-sample evaluation.
4. Calculate position size, gross exposure and drawdown deterministically.
5. Record planned versus actual decisions and review the outcome.
6. Use AI only to retrieve, organise, explain and challenge evidence; never let an LLM override risk constraints or claim predictive certainty.

The first prototype should be simulation-only and broker-independent.

## Important unknowns

- Which segment has the strongest unmet need: beginner, discretionary active, systematic retail, or small professional team?
- Do traders pay for journaling and validation, or do they mainly pay for data, execution and signals?
- What broker/data integrations are feasible under current Indian terms and regulations?
- Can the product improve measurable process outcomes such as reduced avoidable costs, more complete records or fewer rule violations?
- Can retention and willingness to pay support a standalone business against bundled broker tools?

## Sources

1. SEBI, *Study — Profitability of Individual Traders in the Equity Derivatives Segment (FY25–FY26)*, 20 Aug 2026: https://www.sebi.gov.in/reports-and-statistics/research/aug-2026/study-profitability-of-individual-traders-in-the-equity-derivatives-segment-fy25-fy26-_103835.html
2. SEBI, *Study — Trading Behaviour of Individual Traders in the Equity Derivatives Segment (FY25–FY26)*, 20 Aug 2026: https://www.sebi.gov.in/reports-and-statistics/research/aug-2026/study-trading-behaviour-of-individual-traders-in-the-equity-derivatives-segment-fy25-fy26-_103836.html
3. SEBI, *Analysis of Profits & Losses in the Equity Derivatives Segment (FY22–FY24)*, 23 Sep 2024: https://www.sebi.gov.in/reports-and-statistics/research/sep-2024/study-analysis-of-profits-and-losses-in-the-equity-derivatives-segment-fy22-fy24-_86905.html
4. *Feedback Trading: The Intraday Case of Retail Derivatives*, 26 Jun 2024: https://onlinelibrary.wiley.com/doi/full/10.1002/fut.22536
5. Inghelbrecht & Tedde, *Overconfidence, financial literacy and excessive trading*, Journal of Economic Behavior & Organization, Mar 2024: https://www.sciencedirect.com/science/article/pii/S0167268124000167
6. Arnold, Pelster & Subrahmanyam, *Attention triggers and investors’ risk-taking*, Journal of Financial Economics, Feb 2022: https://www.sciencedirect.com/science/article/abs/pii/S0304405X21002245
7. TradingView, *Paper trading — main functionality*: https://in.tradingview.com/support/solutions/43000516466-paper-trading-main-functionality/
8. TradingView, India pricing and feature comparison: https://in.tradingview.com/pricing/
9. Sensibull, product overview: https://sensibull.com/
10. Sensibull, feature overview: https://sensibull.freshdesk.com/support/solutions/articles/43000586716-what-is-sensibull-
11. Tradetron, plans and product overview: https://tradetron.tech/at-a-glance
12. Streak, discontinuation notice dated 19 Nov 2026: https://www.streak.tech/notice

## Research limitations

This is a first-pass desk-research synthesis. Competitor claims are vendor-published. Academic studies use different markets and samples and should not automatically be generalised to Indian index-option traders. No repository-wide user survey, customer interview, pricing test, regulatory opinion or investor diligence has been completed.
