---
name: polymarket
description: >
  Upgraded prediction-market research skill: structured market querying, evidence
  aggregation from multiple sources, probability calibration, confidence scoring,
  contradiction detection across market signals, and cross-source verification.
  Use when querying Polymarket or similar prediction markets for research,
  forecasting, or evidence-backed probability estimates.
category: research
tags:
  - polymarket
  - prediction-market
  - forecasting
  - probability
  - evidence
  - research
  - markets
  - sentiment
  - odds
tools:
  - terminal
  - execute_code
  - read_file
  - write_file
  - web_search
  - web_extract
  - deep-reasoning
  - llm-wiki
  - arxiv
  - blogwatcher
---

# Polymarket — Upgraded Probability Research Protocol

Skill ini mengoperasikan prediction market sebagai **sumber probabilitas terstruktur**
yang perlu diaudit, bukan sebagai input murni untuk odds:

## Evidence Sources Used
- **Primary**: Polymarket orderbook + price history via API
- **Secondary**: News, polls, expert opinion via web_search/web_extract
- **Tertiary**: Meta-analysis via deep-reasoning + llm-wiki

## Probability Calibration Rules

Market prices represent implied probabilities, but:
- Low liquidity → high spread → probability estimate unreliable
- Thin orderbook → susceptible to manipulation
- Recent news spike → probability may be overreacting

Calibrate by:
- Checking liquidity across 3+ price levels
- Comparing to expert polls or forecasting platforms if available
- Flagging single-source market estimates as 🔴/🟡 until corroborated

## Upgrade: Market Query Protocol

```yaml
market_query:
  market_id: ...
  market_slug: ...
  current_probability: ...  # mid-market price
  spread: ...               # bid-ask in percentage points
  liquidity_usd: ...
  volume_24h: ...
  orderbook_depth:
    bids: [{price, size}, ...]
    asks: [{price, size}, ...]
  recent_trades:
    - timestamp: ...
      price: ...
      size: ...
  resolution_source: ...
  resolution_criteria: ...
  confidence: 🟢🟡🔴⚪🔄
```

## Upgrade: Evidence-Backed Forecasting

When using market prices for forecasting:

1. Fetch Polymarket probabilities
2. Cross-check with news/polls/events
3. Run deep-reasoning evidence table
4. Generate calibrated probability estimate

Output:
```yaml
forecast:
  event: ...
  polymarket_prob: ...
  liquidity_warning: low/medium/high
  cross_sources:
    - source: ...
      probability: ...
      confidence: ...
  calibrated_probability: ...
  confidence: 🟢🟡🔴⚪🔄
  falsifier: "[specific event that would shift this estimate]"
  update_frequency: daily | on_news | manually
```

## Upgrade: Contradiction Detection

Flag markets where:
- Price contradicts polling consensus
- Price moved sharply without clear news catalyst
- Liquidity dried up abruptly
- Multiple related markets contradict each other

Document contradictions in `llm-wiki` meta/contradiction-map.md.

## Upgrade: Audit Trail

Log every query:
```yaml
query_log:
  timestamp: ...
  market_id: ...
  market_slug: ...
  market_prob: ...
  spread: ...
  liquidity: ...
  confidence: 🟢🟡🔴⚪🔄
  comparison_sources_used: [...]
```

## Upgrade: Cautions

- Market prices are **indications, not evidence**
- Thin markets can be manipulated or reflect noise
- Always cross-verify with independent sources before using for decisions
- Markets can be wrong; record calibration over time
- Probabilities shift with new info; update flag is mandatory
