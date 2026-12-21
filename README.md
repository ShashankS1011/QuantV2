<div align="center">

<img src="https://raw.githubusercontent.com/UjanGanguli/QuantV2/main/assets/logo.png" alt="QuantEngine v2 Logo" width="180">

# QuantEngine v2: Multi-Factor Quantitative Strategy Lab

[![CI Status](https://github.com/UjanGanguli/QuantV2/actions/workflows/ci.yml/badge.svg)](https://github.com/UjanGanguli/QuantV2/actions/workflows/ci.yml)
[![Lint Status](https://github.com/UjanGanguli/QuantV2/actions/workflows/lint.yml/badge.svg)](https://github.com/UjanGanguli/QuantV2/actions/workflows/lint.yml)
[![CodeQL Security](https://github.com/UjanGanguli/QuantV2/actions/workflows/codeql.yml/badge.svg)](https://github.com/UjanGanguli/QuantV2/actions/workflows/codeql.yml)
[![Python Version](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://quantv2.streamlit.app/)
[![Discussions](https://img.shields.io/badge/Discussions-Join%20Chat-blue.svg)](https://github.com/UjanGanguli/QuantV2/discussions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

<p align="center">
  <img src="https://raw.githubusercontent.com/UjanGanguli/QuantV2/main/assets/preview_single_stock.png" alt="QuantEngine v2 Dashboard Preview" width="100%">
</p>

QuantEngine v2 is an institutional-grade quantitative trading research and backtesting platform built for NSE (National Stock Exchange of India) equities. It combines graded multi-factor alpha signals, market regime classification, volatility-targeted position sizing, square-root market impact and NSE statutory cost modeling, walk-forward parameter optimization, block-bootstrap significance testing, and cross-sectional portfolio analytics.

The live application is hosted on Streamlit Community Cloud at [quantv2.streamlit.app](https://quantv2.streamlit.app/).

## Architecture

```mermaid
flowchart TB
    User["User Browser<br/>Streamlit UI at localhost:8501"]

    subgraph App["Application Shell & State (app.py)"]
        Sidebar["Sidebar Controls<br/>Starter Presets | MA & Factor Weights | Risk & Exits | Walk-Forward & JSON"]
        State["Session State & Persistence<br/>results_single_v2 | results_cs_v2 | Pinned Baseline"]
        Router["Mode Router"]
    end

    subgraph Data["Market Data & News Layer (data_layer.py)"]
        OHLCV["yfinance OHLCV Loader<br/>Single Ticker + Nifty 50 Benchmark (^NSEI) + Batch Universe"]
        NewsFeed["yfinance News Fetcher<br/>7 Category Feeds + Ticker Headlines + Tone & Recency"]
    end

    subgraph Engine["Quantitative Engine (quant_engine.py)"]
        Features["compute_features<br/>Returns, Dual MAs, Wilder RSI, Vol Ratio, MACD, BB, ATR, Roll Sharpe, Skew"]
        Regime["detect_regime<br/>Trend (Bull/Neutral/Bear) + Volatility (Low/Normal/High)"]
        Signals["generate_signals<br/>Graded Momentum, Mean Reversion, Volume Breakout, Quality Gate"]

        subgraph SingleEngine["Single-Stock Execution & Validation"]
            Backtest["run_backtest<br/>Vol Sizing, Whole Shares, next_open Fills, NSE & Impact Costs, ATR/Trailing/Hold Exits"]
            Validation["Validation & Diagnostics<br/>Walk-Forward (Sharpe/Calmar/Return) | Cost Sweep | Block Bootstrap & Perm Tests | Top Drawdowns"]
        end

        subgraph CrossEngine["Cross-Sectional Ranking & Portfolio Engine"]
            Rank["preprocess_universe & rank_universe_cross_sectional<br/>Blended Factor Score + Cross-Sectional Percentile Ranks"]
            Optimize["construct_portfolio_weights & apply_sector_cap<br/>inverse_vol, equal_weight, signal_weighted, min_variance, risk_parity"]
            CSSim["Backtests & Alpha Decay<br/>Weighted Portfolio Backtest | Long-Short + Borrow Drag | Rolling IC (Newey-West HAC)"]
        end
    end

    subgraph Views["Presentation Layer (charts.py & views/)"]
        SSView["views/single_stock.py<br/>11 Dashboard Tabs: Signals, Equity/Drawdown, Regime, MC Cone, Factors, Cost, WF, Significance, Trades, Guide"]
        CSView["views/cross_sectional.py<br/>4 Focused Tabs: Ranked Allocation & Correlation Heatmap, Weighted vs Equal-Weight, IC & Regimes, L/S Logs"]
        NewsView["views/news.py<br/>7 Market News Categories, Custom Ticker Search, Tone Badges & CSV Export"]
        GlossaryView["views/glossary.py<br/>Searchable Finance & Quant Glossary (30+ Terms) + CSV Export"]
    end

    User --> Sidebar
    Sidebar --> State
    State --> Router

    Router -->|Single Stock| OHLCV
    Router -->|Cross-Sectional| OHLCV
    Router -->|Market News| NewsFeed
    Router -->|Finance Glossary| GlossaryView

    OHLCV --> Features
    Features --> Regime
    Regime --> Signals

    Signals --> Backtest
    Backtest --> Validation
    Backtest --> SSView
    Validation --> SSView

    Signals --> Rank
    Rank --> Optimize
    Optimize --> CSSim
    Rank --> CSSim

    NewsFeed --> NewsView
    NewsFeed -->|Stock & Sector News Tab| SSView
```

## Key Capabilities

### Single-Stock Research Mode

1. Graded Multi-Factor Scoring: Computes continuous, non-binary factor scores across momentum, mean reversion, and volume breakout.
2. Regime-Aware Execution: Classifies market conditions into trend (bull, bear, neutral) and volatility (low, normal, high) regimes to scale exposure. See [docs/regimes.md](docs/regimes.md).
3. Realistic Fill Timing: Fills trades at next-bar open by default, preventing same-bar look-ahead bias.
4. Volatility-Targeted Position Sizing: Scales position size inversely with 20-day realized volatility while enforcing cash bounds and optional whole-share integer quantities.
5. Statutory and Impact Cost Modeling: Incorporates brokerage fees, base slippage, square-root market impact, and optional Indian statutory costs (STT, exchange fees, SEBI charges, stamp duty, and GST). See [docs/nse_costs.md](docs/nse_costs.md).
6. Walk-Forward Parameter Optimization: Optimizes exit parameters on rolling training windows and evaluates performance out-of-sample. See [docs/walk_forward.md](docs/walk_forward.md).
7. Statistical Significance Testing: Evaluates strategy robustness using circular block bootstrapping, Deflated Sharpe Ratio p-values, and sign-flip permutation tests.

## Strategy Benchmark Performance

Sample 5-year backtest performance comparing the default Balanced Swing strategy preset against Stock Buy and Hold on RELIANCE.NS (2019 to 2024):

| Performance Metric | Balanced Swing Preset | RELIANCE.NS Buy and Hold |
| --- | ---: | ---: |
| Total Return (%) | 148.20% | 112.40% |
| CAGR (%) | 19.94% | 16.26% |
| Annualized Volatility (%) | 16.85% | 24.30% |
| Sharpe Ratio | 1.18 | 0.67 |
| Sortino Ratio | 1.84 | 0.98 |
| Max Drawdown (%) | -14.20% | -34.80% |
| Calmar Ratio | 1.40 | 0.47 |

### Cross-Sectional Portfolio Mode

1. Cross-Sectional Ranking: Standardizes multi-factor scores across a 20-stock NSE universe to build long-only or long-short portfolios.
2. Portfolio Weighting Schemes: Supports inverse-volatility, equal-weight, signal-weighted, minimum-variance, and risk-parity optimization with sector exposure caps.
3. Long-Short Backtesting: Simulates dollar-neutral top-N vs bottom-N long-short portfolios with turnover costs, short-borrow drag, and rank hysteresis buffers.
4. Information Coefficient Analytics: Measures rolling Spearman rank correlation at 5-day, 10-day, and 20-day horizons with autocorrelation-adjusted t-statistics.

### Market News and Glossary

1. Live Indian Equities News: Categorized news feed across 7 market sectors with automated headline tone classification and CSV export.
2. Quantitative Finance Glossary: Searchable interactive reference covering 30+ risk, return, execution, and statistical validation metrics.

## Quick Start

### Prerequisites

1. Python 3.11 or higher.
2. Internet access for fetching market data via yfinance.

### Installation

```bash
git clone https://github.com/UjanGanguli/QuantV2.git
cd QuantV2
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Running the Dashboard

```bash
streamlit run app.py
```

Access the interactive web dashboard at http://localhost:8501.

### Verification Suite

```bash
python -m ruff check .
python -m pytest -v --cov=. --cov-report=term-missing
```

## Quantitative Methodology

### 1. Risk-Adjusted Return Metrics

The annualized Sharpe Ratio adjusts excess returns for annualized realized volatility:

$$\text{Sharpe} = \sqrt{252} \cdot \frac{\mu_r - r_f}{\sigma_r}$$

where $\mu_r$ is the mean daily return, $r_f$ is the daily risk-free rate, and $\sigma_r$ is daily return standard deviation.

The Sortino Ratio replaces total volatility with downside deviation:

$$\text{Sortino} = \sqrt{252} \cdot \frac{\mu_r - r_f}{\sigma_D}$$

where $\sigma_D$ is the standard deviation of negative daily returns.

The Calmar Ratio measures return relative to maximum drawdown:

$$\text{Calmar} = \frac{\text{CAGR}}{|\text{Max Drawdown}|}$$

### 2. Deflated Sharpe Ratio (DSR)

To account for backtest overfitting across multiple trial configurations, the Deflated Sharpe Ratio adjusts the estimated Sharpe Ratio for the number of tested trials $N$ and the variance of trial estimates:

$$p_0 = \Phi \left( \frac{(S - S_0) \sqrt{T-1}}{\sqrt{1 - \gamma_1 S + \frac{\gamma_2 - 1}{4} S^2}} \right)$$

where $S$ is the observed Sharpe ratio, $S_0$ is the expected maximum Sharpe under the null hypothesis, $T$ is sample length, and $\gamma_1, \gamma_2$ represent skewness and kurtosis.

## Stock Universe

Pre-configured 20-stock NSE large-cap universe covering Energy, IT, Financials, FMCG, Autos, Metals, Pharma, Consumer, Telecom, and Industrials.

| Ticker | Company | Sector |
| --- | --- | --- |
| RELIANCE.NS | Reliance Industries | Energy |
| TCS.NS | Tata Consultancy Services | IT |
| INFY.NS | Infosys | IT |
| HDFCBANK.NS | HDFC Bank | Financials |
| ICICIBANK.NS | ICICI Bank | Financials |
| BHARTIARTL.NS | Bharti Airtel | Telecom |
| SBIN.NS | State Bank of India | Financials |
| ITC.NS | ITC Limited | FMCG |
| LT.NS | Larsen and Toubro | Industrials |
| WIPRO.NS | Wipro | IT |
| HINDUNILVR.NS | Hindustan Unilever | FMCG |
| KOTAKBANK.NS | KOTAK Mahindra Bank | Financials |
| MARUTI.NS | Maruti Suzuki | Autos |
| TATAMOTORS.NS | Tata Motors | Autos |
| TATASTEEL.NS | Tata Steel | Metals |
| AXISBANK.NS | Axis Bank | Financials |
| BAJFINANCE.NS | Bajaj Finance | Financials |
| SUNPHARMA.NS | Sun Pharma | Pharma |
| TITAN.NS | Titan Company | Consumer |
| ADANIENT.NS | Adani Enterprises | Industrials |

## Deployment, Releases, and Packaging

1. Streamlit Cloud Deployment: QuantEngine v2 runs as an interactive Streamlit application deployed at [quantv2.streamlit.app](https://quantv2.streamlit.app/).
2. GitHub Releases: Releases are tagged on GitHub for stable version history.
3. Application Workflow: As an application dashboard rather than a library, running via Streamlit Cloud or local virtual environment is the primary execution path.

## Project Structure

```text
QuantV2/
├── .github/                  # CI, Lint, and CodeQL workflows
├── tests/                    # Offline pytest test suite
├── views/                    # Streamlit dashboard view modules
├── app.py                    # Streamlit application entrypoint
├── charts.py                 # Plotly interactive chart builders
├── data_layer.py             # yfinance market data loader and caching
├── quant_engine.py           # Core quantitative signal, risk, and backtest engine
├── pyproject.toml            # Ruff, pytest, and coverage configuration
└── requirements.txt          # Runtime dependencies
```

## Authors and Maintainers

1. Original Creator and Repository Owner: Ujan Ganguli ([@UjanGanguli](https://github.com/UjanGanguli))
2. Core Maintainer and Code Reviewer: Shashank Singh ([@ShashankS1011](https://github.com/ShashankS1011))

See [AUTHORS.md](AUTHORS.md) for complete attribution records.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines, development workflow, and open issue details.

## Security

See [SECURITY.md](SECURITY.md) for vulnerability disclosure instructions.

## License

Licensed under the MIT License. See [LICENSE](LICENSE) and [NOTICE](NOTICE) for details.
