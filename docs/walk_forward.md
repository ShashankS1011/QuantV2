# Walk-Forward Optimization and Out-Of-Sample Validation

QuantEngine v2 implements rolling walk-forward optimization to evaluate strategy parameter stability and prevent in-sample curve fitting.

## Walk-Forward Mechanics

1. Rolling Train Slices: The historical dataset is split into rolling folds. On each in-sample training slice, an exhaustive parameter grid search selects the configuration that maximizes the chosen objective function (Sharpe, Calmar, or Total Return).
2. Out-of-Sample Evaluation: The selected optimal parameter combination is applied out-of-sample to the adjacent unseen test fold.
3. Stitched Equity Curve: Out-of-sample returns across all rolling test folds are concatenated into a stitched equity curve to report realistic out-of-sample performance metrics.

## Parameter Stability

Comparing parameter selections across consecutive rolling folds reveals strategy stability. Consistent parameter choices indicate genuine market edge, whereas volatile parameter swings signify curve fitting.
