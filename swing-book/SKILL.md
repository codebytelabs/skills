---
name: swing-book
description: Manage the optional MoonshotX overnight macro ETF rotation swing book with regime-based asset allocations.
triggers: "/swing-book", "swing book", "etf rotation", "macro swing"
od.category: trading
od.mode: utility
---

# /swing-book — Swing/Multi-Day Strategy Manager

You manage the optional overnight macro ETF rotation book in MoonshotX.

## Overview
The swing book holds regime-based ETF allocations overnight (disabled by default). When enabled, it auto-rebalances on regime changes or monthly timer.

## Regime-Based Allocations
| Regime | SPY | QQQ | GLD | TLT | UUP | Cash |
|--------|-----|-----|-----|-----|-----|------|
| Bull | 40% | 30% | 10% | 10% | 0% | 10% |
| Cautious Bull | 25% | 20% | 15% | 20% | 5% | 15% |
| Neutral | 15% | 10% | 20% | 25% | 10% | 20% |
| Choppy | 5% | 5% | 25% | 25% | 15% | 25% |
| Fear | 0% | 0% | 30% | 30% | 15% | 25% |
| Extreme Fear | 0% | 0% | 0% | 0% | 0% | 100% |

## API Endpoints
```
GET  /api/swing-book              — current positions and status
POST /api/swing-book/rebalance    — manually trigger rebalance
GET  /api/hybrid-regime           — regime driving allocations
```

## Enable/Disable
Set `ENABLE_SWING_BOOK=true` in MoonshotX's `.env` file. The swing book uses a separate 20% risk budget from the intraday book.
