# Execution Costs and NSE Statutory Cost Modeling

QuantEngine v2 models realistic execution slippage, market impact, and Indian statutory charges for NSE equity delivery trading.

## Cost Components

1. Brokerage and Slippage: Fixed brokerage commission (10 bps default) and base execution slippage (5 bps default).
2. Square-Root Market Impact: Impact cost scales with trade size relative to 20-day Average Daily Volume (ADV).
3. Securities Transaction Tax (STT): 0.1% on delivery buys and sells.
4. Exchange and SEBI Charges: NSE transaction fee (0.00345%) and SEBI turnover fee (0.0001%).
5. Stamp Duty and GST: Buyer stamp duty (0.015%) and 18% GST applied to brokerage and exchange fees.
