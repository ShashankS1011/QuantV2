# Trend and Volatility Regime Classification

QuantEngine v2 classifies daily market conditions into trend and volatility regimes to modulate signal weights and dynamic exit thresholds.

## Trend Regimes

1. Bull Trend: Close price exceeds the slow moving average (50-day SMA by default) and 60-day price momentum is positive.
2. Bear Trend: Close price falls below the slow moving average and 60-day price momentum is negative.
3. Neutral Trend: Close price and momentum display conflicting directional signals.

## Volatility Regimes

1. Low Volatility: Realized 20-day volatility falls below the 25th percentile of the rolling 252-day volatility distribution.
2. Normal Volatility: Realized 20-day volatility resides between the 25th and 75th percentiles.
3. High Volatility: Realized 20-day volatility exceeds the 75th percentile, triggering defensive position sizing.
