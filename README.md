## 🌟 Support This Project

Found this project useful? Please consider:

- ⭐ **Starring this repository** - It helps others discover the project
- 🍴 **Forking** and contributing improvements  
- 📢 **Sharing** with the trading and quantitative finance community
- 💡 **Opening issues** for bugs or feature requests
- 🚀 **Contributing** code, documentation, or examples

**Created with ❤️ by [Kristofer Meio-Renn](https://github.com/kmrlab)**

---

## How To Share

Spread the word about this project! Share with the trading and quantitative finance community:

- 📘 [Share on Facebook](https://www.facebook.com/sharer/sharer.php?u=https://github.com/kmrlab/algo-mean-reversion)
- 💼 [Share on LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https://github.com/kmrlab/algo-mean-reversion)
- 📱 [Share on Telegram](https://t.me/share/url?url=https://github.com/kmrlab/algo-mean-reversion&text=Advanced%20mean-reversion%20trading%20strategies%20for%20cryptocurrency%20markets)
- 🐦 [Share on X (Twitter)](https://twitter.com/intent/tweet?url=https://github.com/kmrlab/algo-mean-reversion&text=Check%20out%20these%20advanced%20mean-reversion%20strategies%20for%20crypto%20trading!%20%23QuantitativeFinance%20%23CryptoTrading%20%23MeanReversion)

---

# Mean Reversion Trading Strategies

[![Stars](https://img.shields.io/github/stars/kmrlab/algo-mean-reversion?style=social)](https://github.com/kmrlab/algo-mean-reversion)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-green.svg)](https://www.python.org/downloads/)

---

## 📚 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Installation](#-installation)
- [Project Structure](#-project-structure)
- [File Descriptions](#-file-descriptions)
  - [half_life.py](#half_lifepy)
  - [strategies.md](#strategiesmd)
  - [volatility.md](#volatilitymd)
  - [requirements.txt](#requirementstxt)
- [Usage Examples](#-usage-examples)
- [Supported Strategies](#-supported-strategies)
- [Mathematical Background](#-mathematical-background)
- [Volatility Analysis](#-volatility-analysis)
- [Contributing](#-contributing)
- [License](#-license)
- [Disclaimer](#-disclaimer)

## 🎯 Overview

This repository contains advanced mean reversion trading strategies description specifically designed for cryptocurrency markets. The project combines sophisticated econometric models with practical trading implementations, focusing on market inefficiency exploitation.

## ✨ Features

- **8 Advanced Strategies**: Complete implementation framework for sophisticated mean reversion approaches
- **Statistical Analysis**: Half-life calculation and stationarity testing
- **Volatility Management**: Comprehensive volatility modeling and adaptive position sizing  
- **Regime Detection**: Markov switching models and adaptive parameters
- **Risk Management**: Advanced risk controls and portfolio optimization

## 🚀 Installation

### Requirements

- Python 3.8+
- NumPy, Pandas, SciPy
- Requests for data fetching
- Matplotlib, Seaborn for visualization
- Statsmodels for time series analysis

### Quick Start

```bash
# Clone the repository
git clone https://github.com/kmrlab/algo-mean-reversion.git
cd algo-mean-reversion

# Install dependencies
pip install -r requirements.txt

# Run half-life analysis example
python half_life.py
```

## 📁 Project Structure

```
algo-mean-reversion/
├── half_life.py                  # BTC half-life analysis tool
├── strategies.md                 # Comprehensive strategy documentation
├── volatility.md                 # Volatility analysis guide
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 📋 File Descriptions

### `half_life.py`

**BTC Half-Life Analysis Tool**

This tool is for calculating mean reversion half-life of Bitcoin price movements:

- **Data Source**: Binance API integration with real-time data fetching
- **Statistical Analysis**: Autocorrelation-based half-life calculation
- **Moving Average**: SMA-based deviation analysis (configurable period)
- **Time Series**: Comprehensive time series analysis with multiple timeframes

**Key Features:**
- Real-time BTC price data fetching
- Configurable analysis parameters (symbol, timeframe, date range)
- Statistical validation of mean reversion properties
- CSV export for further analysis
- Professional logging and error handling

**Use Case**: Essential for determining optimal holding periods and mean reversion strength in BTC trading strategies.

### `strategies.md`

**Advanced Grid-Mean-Reversion Strategy Guide**

Comprehensive documentation covering 8 sophisticated mean reversion strategies:

- **Strategy Categories**: High/Mid-Frequency, Robust, Adaptive, and Memory-based approaches
- **Mathematical Models**: Detailed formulas and econometric foundations
- **Implementation**: Concrete calculation examples with BTC data
- **Risk Management**: Strategy-specific risk controls and monitoring
- **Performance Analysis**: Comparative analysis and optimization guidelines

**Featured Strategies:**
1. **Quantile Autoregression**: Asymmetric modeling for different market quantiles
2. **Huber/Student-t Grid**: Robust statistics for outlier protection
3. **Markov Regime-Switching**: Automatic adaptation to market regimes
4. **ARFIMA**: Long memory time series modeling
5. **SVJ-Lévy**: Stochastic volatility with jump processes
6. **Wavelet-Kalman**: Multi-scale signal processing
7. **Adaptive Band-Pass**: Dynamic cyclical pattern extraction
8. **Fractional Differentiation**: Optimal stationarity preservation

**Use Case**: Complete reference for implementing institutional-grade mean reversion strategies.

### `volatility.md`

**Volatility Analysis and Management Guide**

Professional guide for volatility modeling in mean reversion trading:

- **Measurement Methods**: Historical, EWMA, Realized, GARCH, and robust volatility estimators
- **Signal Filtering**: Volatility-based trade quality assessment
- **Position Management**: Dynamic entry/exit strategies based on volatility regimes
- **Risk Control**: Adaptive stop-loss and position sizing mechanisms
- **Regime Classification**: Multi-dimensional market state identification

**Key Components:**
- Classical and advanced volatility estimation
- Real-time regime detection algorithms
- Dynamic threshold adaptation
- Volatility-based position sizing models
- Comprehensive risk management frameworks

**Use Case**: Essential toolkit for volatility-aware algorithmic trading systems.

### `requirements.txt`

**Python Dependencies Specification**

Carefully curated dependency list with version constraints:

- **Core Scientific**: NumPy (≥1.24.0), Pandas (≥2.0.0), SciPy (≥1.10.0)
- **Data & API**: Requests (≥2.28.0) for market data fetching
- **Visualization**: Matplotlib (≥3.7.0), Seaborn (≥0.12.0)
- **Statistics**: Statsmodels (≥0.14.0) for time series analysis
- **Version Compatibility**: Tested with Python 3.8+

## 💻 Usage Examples

### Half-Life Analysis

```python
from half_life import calculate_half_life, get_binance_data

# Fetch BTC data
data = get_binance_data('BTCUSDT', '1h', '2024-01-01', '2024-12-31')

# Calculate deviations from SMA
sma_50 = data['close'].rolling(50).mean()
deviations = ((data['close'] - sma_50) / sma_50) * 100

# Calculate half-life
half_life_hours, periods = calculate_half_life(deviations)
print(f"BTC mean reversion half-life: {half_life_hours:.2f} hours")
```

### Volatility Regime Detection

```python
# Implement volatility regime classification
def volatility_regime_detector(price_data, window=252):
    returns = np.log(price_data / price_data.shift(1))
    volatility = returns.rolling(window=20).std() * np.sqrt(365)
    
    percentiles = np.percentile(volatility.dropna(), [25, 50, 75, 90])
    current_vol = volatility.iloc[-1]
    
    if current_vol < percentiles[0]:
        return 'LOW_VOLATILITY'
    elif current_vol < percentiles[1]:
        return 'MEDIUM_LOW'
    elif current_vol < percentiles[2]:
        return 'MEDIUM_HIGH'
    elif current_vol < percentiles[3]:
        return 'HIGH_VOLATILITY'
    else:
        return 'EXTREME_VOLATILITY'
```

### Strategy Implementation Framework

```python
# Example: Quantile Autoregression implementation
def quantile_autoregression_signal(returns, quantile=0.1, lags=3):
    """
    Generate mean reversion signals using quantile autoregression
    """
    from scipy.stats import norm
    
    # Fit quantile autoregression model
    model = fit_quantile_ar(returns, quantile, lags)
    predicted_quantile = model.predict()
    
    # Generate signals based on current position vs predicted quantile
    current_return = returns.iloc[-1]
    
    if quantile < 0.5 and current_return < predicted_quantile:
        return 'BUY'  # Price below bearish quantile = buy signal
    elif quantile > 0.5 and current_return > predicted_quantile:
        return 'SELL'  # Price above bullish quantile = sell signal
    else:
        return 'HOLD'
```

## 🎯 Supported Strategies

The framework supports 8 distinct mean reversion approaches:

### High/Mid-Frequency Strategies
1. **Quantile Autoregression** - Asymmetric distribution modeling (15-25 trades/day)
2. **Wavelet-Kalman** - Multi-scale signal decomposition (20-40 trades/day)

### Robust Strategies  
3. **Huber/Student-t Grid** - Outlier-resistant modeling (8-15 trades/day)
4. **SVJ-Lévy** - Jump process modeling (10-30 trades/day)

### Adaptive Strategies
5. **Markov Regime-Switching** - Dynamic parameter adaptation (5-20 trades/day)
6. **Adaptive Band-Pass** - Cyclical pattern extraction (8-18 trades/day)

### Memory Strategies
7. **ARFIMA** - Long memory modeling (6-12 trades/day)
8. **Fractional Differentiation** - Optimal stationarity (5-10 trades/day)

Each strategy is optimized for different market conditions and volatility regimes.

## 📊 Mathematical Background

### Mean Reversion Foundation

The core mean reversion process follows the Ornstein-Uhlenbeck model:

```
dX_t = θ(μ - X_t)dt + σdW_t
```

**Where:**
- `θ` = mean reversion speed
- `μ` = long-term equilibrium level  
- `σ` = volatility parameter
- `W_t` = Wiener process

### Half-Life Calculation

```
Half-life = ln(0.5) / ln(ρ)
```

**Where:** `ρ` = first-order autocorrelation coefficient

### Volatility Models

**GARCH(1,1) for cryptocurrency markets:**
```
σ²_t = ω + α·r²_(t-1) + β·σ²_(t-1)
```

Typical crypto parameters: α ≈ 0.1, β ≈ 0.85

## 📈 Volatility Analysis

### Key Volatility Metrics

- **Historical Volatility**: Rolling window standard deviation
- **Realized Volatility**: Intraday sum of squared returns
- **EWMA Volatility**: Exponentially weighted moving average
- **GARCH Volatility**: Conditional heteroskedasticity modeling

### Regime Classification

Market regimes are classified using multi-dimensional analysis:

- **Volatility Level**: Percentile-based classification
- **Volatility Trend**: Direction of volatility changes
- **Price Trend**: Underlying asset direction
- **Autocorrelation**: Mean reversion vs momentum characteristics

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Areas for Contribution

- Additional mean reversion strategies (Kalman Filter, Cointegration, etc.)
- Enhanced volatility models and forecasting
- Real-time trading implementations
- Backtesting and performance analytics
- Documentation and educational examples
- Bug fixes and performance optimizations

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## ⚠️ Disclaimer

**IMPORTANT RISK DISCLOSURE**

This software is provided for educational and research purposes only. The strategies and methodologies contained herein are not investment advice and should not be construed as such.

### Key Risk Factors:

- **Past Performance**: Historical results do not guarantee future performance
- **Market Risk**: Cryptocurrency markets are highly volatile and unpredictable
- **Model Risk**: Mathematical models may fail under extreme market conditions
- **Implementation Risk**: Code may contain errors or bugs
- **Regulatory Risk**: Trading regulations vary by jurisdiction and change frequently

### Professional Disclaimer:

- **No Investment Advice**: This is not personalized financial or investment advice
- **Due Diligence Required**: Conduct thorough research before making any trading decisions
- **Professional Consultation**: Consult with qualified financial advisors and risk managers
- **Risk Management**: Never risk more capital than you can afford to lose completely
- **Backtesting Limitations**: Simulated performance may not reflect actual trading results

### Liability Limitation:

The authors and contributors shall not be liable for any direct, indirect, incidental, special, consequential, or punitive damages arising from the use of this software, including but not limited to financial losses, trading losses, data corruption, or missed opportunities.

**USE AT YOUR OWN RISK AND DISCRETION**

By using this software, you acknowledge that you understand these risks and agree to use the software solely at your own risk and discretion. You also acknowledge that cryptocurrency trading involves substantial risk and is not suitable for all investors.

---

**Happy Trading! 📈**
