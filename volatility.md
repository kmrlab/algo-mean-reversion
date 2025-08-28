# 📈 GUIDE: Volatility in Mean-Reversion Strategies

## INTRODUCTION

Volatility is the cornerstone of mean-reversion strategies in cryptocurrencies. It not only measures price "noise" but serves as a multi-functional tool for:

- **Signal filtering** - determining quality of trading opportunities
- **Entry adaptation** - adjusting position entry conditions  
- **Exit management** - optimizing position closing timing
- **Regime detection** - classifying market conditions
- **Loss prevention** - avoiding trading in unfavorable conditions
- **Capital management** - determining position sizes

```mermaid
graph TD
    A[Volatility in Mean-Reversion] --> B[Volatility Measurement]
    A --> C[Signal Filtering]
    A --> D[Entry Management]
    A --> E[Exit Management]
    A --> F[Regime Determination]
    A --> G[Entry Prevention]
    A --> H[Position Size]
    
    B --> B1[Historical Vol]
    B --> B2[EWMA Vol]
    B --> B3[Realized Vol]
    B --> B4[GARCH Vol]
    B --> B5[MAD-based Vol]
    
    C --> C1[Regime Filters]
    C --> C2[Quality Score]
    C --> C3[Time Filters]
    
    D --> D1[Adaptive Thresholds]
    D --> D2[Volatility Spike Detection]
    D --> D3[Multi-TF Analysis]
    
    E --> E1[Dynamic Take Profit]
    E --> E2[Time-based Exit]
    E --> E3[Volatility Expansion Exit]
    
    F --> F1[Vol Percentiles]
    F2[Trend Analysis]
    F --> F3[Autocorrelation]
    F --> F4[Regime Classification]
    
    G --> G1[Extreme Vol Check]
    G --> G2[Clustering Detection]
    G --> G3[Cross-Asset Analysis]
    
    H --> H1[Inverse Vol Scaling]
    H --> H2[Risk Parity]
    H --> H3[Kelly Criterion]
    H --> H4[Trailing Stops]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style D fill:#fff3e0
    style E fill:#ffebee
    style F fill:#f1f8e9
    style G fill:#fce4ec
    style H fill:#e0f2f1
```

---

## 📊 MODULE 1: VOLATILITY MEASUREMENT

### 1.1 Classical Methods

#### 📈 Historical Volatility

**Simple historical volatility**
```
σ_simple = √(Σ(r_i - μ)² / (n-1)) × √periods_per_year

where:
r_i = logarithmic return of period i
μ = mean return
n = number of observations
```

**Application for crypto**:
- **BTC**: 20-30 period window for 1-minute data
- **ETH**: 15-25 period window
- **Altcoins**: 10-20 period window (faster adaptation)

#### 🔄 EWMA Volatility (Exponentially Weighted)

**EWMA Formula**:
```
σ²_t = λ × σ²_(t-1) + (1-λ) × r²_(t-1)

where λ = decay factor (usually 0.94-0.97)
```

**Advantages for mean-reversion**:
- Fast adaptation to changes
- More weight to recent observations
- Suitable for high-frequency trading

### 1.2 Robust Volatility Methods

#### 🛡️ Realized Volatility

**Intraday realized volatility**:
```
RV_day = √(Σ r²_intraday)

where r²_intraday = squares of intraday returns
```

**For cryptocurrencies (24/7 markets)**:
```
RV_24h = √(Σ(i=1 to 1440) r²_i)  // 1440 minutes in a day
RV_1h = √(Σ(i=1 to 60) r²_i)     // 60 minutes in an hour
```

#### 📊 MAD-based Volatility

**Robust volatility through MAD**:
```
σ_robust = 1.4826 × median(|r_i - median(r)|)
```

**Advantages**:
- Resilient to flash crashes
- Fewer false signals during extreme events
- Better for altcoins with high noise

### 1.3 Advanced Methods

#### 🌊 GARCH Volatility

**GARCH(1,1) model**:
```
σ²_t = ω + α × r²_(t-1) + β × σ²_(t-1)

where:
ω = long-term variance
α = ARCH coefficient  
β = GARCH coefficient
```

**Optimal parameters for crypto**:
- **Bitcoin**: α ≈ 0.1, β ≈ 0.85
- **Ethereum**: α ≈ 0.12, β ≈ 0.83  
- **Altcoins**: α ≈ 0.15, β ≈ 0.80

#### ⚡ High-Frequency Volatility Estimators

**Parkinson Estimator (uses High-Low)**:
```
σ²_Parkinson = (1/4ln2) × ln²(High/Low)
```

**Garman-Klass Estimator**:
```
σ²_GK = ln(H/C) × ln(H/O) + ln(L/C) × ln(L/O)
```

---

## 🔍 MODULE 2: VOLATILITY FILTERS

### 2.1 Signal Quality Filtering

#### 📊 Volatility Regime Filter

**Volatility regime classification**:

```python
def volatility_regime(current_vol, historical_vols):
    """
    Current volatility regime classification
    """
    percentiles = {
        'low': np.percentile(historical_vols, 25),
        'medium_low': np.percentile(historical_vols, 50),  
        'medium_high': np.percentile(historical_vols, 75),
        'high': np.percentile(historical_vols, 90)
    }
    
    if current_vol < percentiles['low']:
        return 'VERY_LOW'
    elif current_vol < percentiles['medium_low']:
        return 'LOW'  
    elif current_vol < percentiles['medium_high']:
        return 'MEDIUM'
    elif current_vol < percentiles['high']:
        return 'HIGH'
    else:
        return 'EXTREME'
```

**Application to signal filtering**:

| Volatility Regime | Mean-reversion signal filtering |
|--------------------|----------------------------------|
| **VERY_LOW** | Pass all signals (high false breakout probability) |
| **LOW** | Strict filtering, high Z-score thresholds |
| **MEDIUM** | Standard parameters |
| **HIGH** | Relaxed filtering, aggressive thresholds |
| **EXTREME** | Trading pause or extremely conservative parameters |

#### 🎯 Quality Score based on volatility

**Signal quality formula**:
```python
def signal_quality_score(z_score, current_vol, avg_vol, regime):
    """
    Mean-reversion signal quality assessment through volatility
    """
    base_score = abs(z_score)
    
    # Volatility adjustment
    vol_adjustment = current_vol / avg_vol
    
    # Regime multipliers
    regime_multipliers = {
        'VERY_LOW': 0.3,   # Very low quality in quiet markets
        'LOW': 0.6,        # Reduced quality
        'MEDIUM': 1.0,     # Standard quality
        'HIGH': 1.2,       # Enhanced quality
        'EXTREME': 0.5     # Reduced due to unpredictability
    }
    
    quality_score = base_score * vol_adjustment * regime_multipliers[regime]
    
    return quality_score
```

### 2.2 Time-based Volatility Filters

#### ⏰ Intraday Volatility Patterns

**Intraday volatility patterns in crypto**:

```python
def hourly_volatility_filter():
    """
    Hourly volatility coefficients (UTC)
    """
    hourly_multipliers = {
        # Asian session (low volatility)
        2: 0.7, 3: 0.6, 4: 0.6, 5: 0.7, 6: 0.8, 7: 0.9,
        
        # European session (medium volatility) 
        8: 1.0, 9: 1.1, 10: 1.0, 11: 0.9, 12: 1.0, 13: 1.1, 14: 1.2, 15: 1.1,
        
        # American session (high volatility)
        16: 1.3, 17: 1.4, 18: 1.3, 19: 1.2, 20: 1.3, 21: 1.4, 22: 1.2, 23: 1.0,
        
        # Overlap/close (medium volatility)
        0: 0.9, 1: 0.8
    }
    
    return hourly_multipliers
```

**Application for filtering**:
- **Multiplier > 1.2**: Aggressive parameters, more signals
- **Multiplier 0.8-1.2**: Standard parameters
- **Multiplier < 0.8**: Conservative parameters, fewer signals

---

## 🚪 MODULE 3: ADAPTIVE POSITION ENTRIES

### 3.1 Dynamic Entry Thresholds

#### 📊 Volatility-Adjusted Z-Score Thresholds

**Adaptive thresholds based on volatility**:

```python
def adaptive_thresholds(current_vol, base_vol, asset_type='btc'):
    """
    Dynamic Z-score thresholds based on current volatility
    """
    vol_ratio = current_vol / base_vol
    
    # Base thresholds by asset
    base_thresholds = {
        'btc': {'long': -2.0, 'short': 2.0, 'close': 0.5},
        'eth': {'long': -2.2, 'short': 2.2, 'close': 0.4}, 
        'major_alt': {'long': -2.5, 'short': 2.5, 'close': 0.3},
        'small_alt': {'long': -3.0, 'short': 3.0, 'close': 0.2}
    }
    
    base = base_thresholds[asset_type]
    
    # Adaptation to volatility
    if vol_ratio > 1.5:  # High volatility - more aggressive
        multiplier = 0.8
    elif vol_ratio > 1.2:
        multiplier = 0.9
    elif vol_ratio < 0.7:  # Low volatility - more conservative
        multiplier = 1.3
    elif vol_ratio < 0.8:
        multiplier = 1.2
    else:  # Normal volatility
        multiplier = 1.0
    
    adapted_thresholds = {
        'long': base['long'] * multiplier,
        'short': base['short'] * multiplier,
        'close': base['close'] * multiplier
    }
    
    return adapted_thresholds
```

### 3.2 Volatility Breakout Detection

#### ⚡ Volatility Spike Filter

**Volatility spike detection for entry filtering**:

```python
def volatility_spike_detection(current_vol, rolling_vol_window):
    """
    Volatility spike determination
    """
    rolling_mean = np.mean(rolling_vol_window)
    rolling_std = np.std(rolling_vol_window)
    
    # Z-score for volatility
    vol_z_score = (current_vol - rolling_mean) / rolling_std
    
    spike_levels = {
        'normal': abs(vol_z_score) < 1.0,
        'elevated': 1.0 <= abs(vol_z_score) < 2.0,
        'spike': 2.0 <= abs(vol_z_score) < 3.0,
        'extreme_spike': abs(vol_z_score) >= 3.0
    }
    
    # Entry recommendations
    entry_recommendations = {
        'normal': 'STANDARD_ENTRY',
        'elevated': 'CAUTIOUS_ENTRY', 
        'spike': 'AGGRESSIVE_ENTRY',  # Potentially good for mean-reversion
        'extreme_spike': 'NO_ENTRY'   # Too risky
    }
    
    for level, condition in spike_levels.items():
        if condition:
            return level, entry_recommendations[level]
```

---

## 🚪 MODULE 4: EXIT MANAGEMENT THROUGH VOLATILITY

### 4.1 Volatility-Based Exit Signals

#### 📉 Dynamic Take Profit

**Dynamic take profit based on volatility**:

```python
def dynamic_take_profit(entry_price, position_type, current_vol, avg_vol):
    """
    Dynamic profit target calculation based on volatility
    """
    vol_multiplier = current_vol / avg_vol
    
    # Base targets (% of entry price)
    base_targets = {
        'conservative': 0.01,  # 1%
        'moderate': 0.02,      # 2% 
        'aggressive': 0.03     # 3%
    }
    
    # Strategy selection based on volatility
    if vol_multiplier > 1.5:
        strategy = 'aggressive'  # High volatility = bigger targets
    elif vol_multiplier > 1.0:
        strategy = 'moderate'
    else:
        strategy = 'conservative'  # Low volatility = modest targets
    
    target_return = base_targets[strategy] * vol_multiplier
    
    if position_type == 'LONG':
        take_profit_price = entry_price * (1 + target_return)
    else:  # SHORT
        take_profit_price = entry_price * (1 - target_return)
    
    return take_profit_price, target_return
```

#### ⏰ Time-Based Exit with volatility adjustment

**Time exits adapted to volatility**:

```python
def volatility_adjusted_time_exit(entry_time, current_vol, base_vol):
    """
    Maximum position holding time with volatility adjustment
    """
    vol_ratio = current_vol / base_vol
    
    # Base holding time (in minutes)
    base_hold_time = 60  # 1 hour
    
    # Time correction for volatility
    if vol_ratio > 2.0:
        adjusted_time = base_hold_time * 0.5    # Fast moves = hold shorter
    elif vol_ratio > 1.5:
        adjusted_time = base_hold_time * 0.7
    elif vol_ratio < 0.5:
        adjusted_time = base_hold_time * 2.0    # Slow moves = hold longer
    elif vol_ratio < 0.8:
        adjusted_time = base_hold_time * 1.5
    else:
        adjusted_time = base_hold_time
    
    exit_time = entry_time + timedelta(minutes=adjusted_time)
    
    return exit_time
```

---

## 🌊 MODULE 5: MARKET REGIME DETERMINATION

### 5.1 Volatility-Based Market Regimes

#### 📊 Multi-Dimensional Regime Classification

**Market regime classification through volatility**:

```python
def comprehensive_market_regime(price_data, vol_data):
    """
    Multi-dimensional market regime classification
    """
    # 1. Volatility level analysis
    current_vol = vol_data[-1] 
    vol_percentile = percentile_rank(vol_data[-252:], current_vol)  # Annual context
    
    # 2. Volatility trend analysis  
    vol_trend = calculate_trend(vol_data[-20:])
    
    # 3. Price trend analysis
    price_trend = calculate_trend(price_data[-20:])
    
    # 4. Return autocorrelation analysis (mean-reversion vs momentum)
    returns = calculate_returns(price_data[-100:])
    autocorr = calculate_autocorrelation(returns, lag=1)
    
    # Regime matrix
    regime_matrix = {
        ('LOW_VOL', 'UPTREND', 'MEAN_REV'): 'QUIET_BULL_MR',
        ('LOW_VOL', 'DOWNTREND', 'MEAN_REV'): 'QUIET_BEAR_MR', 
        ('LOW_VOL', 'SIDEWAYS', 'MEAN_REV'): 'IDEAL_MEAN_REVERSION',
        
        ('HIGH_VOL', 'UPTREND', 'MOMENTUM'): 'VOLATILE_BULL_MOMENTUM',
        ('HIGH_VOL', 'DOWNTREND', 'MOMENTUM'): 'VOLATILE_BEAR_MOMENTUM',
        ('HIGH_VOL', 'SIDEWAYS', 'MEAN_REV'): 'VOLATILE_MEAN_REVERSION',
        
        ('EXTREME_VOL', '*', '*'): 'CRISIS_MODE'
    }
    
    # Component classification
    vol_level = classify_vol_level(vol_percentile)
    trend_direction = classify_trend(price_trend)
    reversion_type = 'MEAN_REV' if autocorr < -0.1 else 'MOMENTUM'
    
    # Regime determination
    regime_key = (vol_level, trend_direction, reversion_type)
    regime = regime_matrix.get(regime_key, 'UNDEFINED')
    
    return {
        'regime': regime,
        'vol_percentile': vol_percentile,
        'vol_trend': vol_trend,
        'price_trend': price_trend,
        'autocorrelation': autocorr
    }
```

---

## 💰 MODULE 6: DYNAMIC POSITION SIZE MANAGEMENT

### 6.1 Volatility-Based Position Sizing

#### 📊 Inverse Volatility Scaling

**Inverse proportional scaling**:

```python
def inverse_volatility_position_sizing(base_position_size, current_vol, target_vol):
    """
    Position size inversely proportional to volatility
    """
    vol_adjustment_ratio = target_vol / current_vol
    adjusted_position_size = base_position_size * vol_adjustment_ratio
    
    # Safety limits
    min_size = base_position_size * 0.2  # Minimum 20% of base size
    max_size = base_position_size * 2.0  # Maximum 200% of base size
    
    final_position_size = np.clip(adjusted_position_size, min_size, max_size)
    
    return {
        'position_size': final_position_size,
        'vol_adjustment_ratio': vol_adjustment_ratio,
        'size_change': (final_position_size - base_position_size) / base_position_size
    }
```

### 6.2 Kelly Criterion with volatility adjustment

#### 🎯 Volatility-Adjusted Kelly

**Kelly Criterion with current volatility consideration**:

```python
def volatility_adjusted_kelly(win_rate, avg_win, avg_loss, current_vol, base_vol):
    """
    Kelly Criterion with current volatility adjustment
    """
    # Classic Kelly
    win_loss_ratio = avg_win / abs(avg_loss)
    kelly_fraction = win_rate - (1 - win_rate) / win_loss_ratio
    
    # Volatility adjustment
    vol_adjustment = base_vol / current_vol  # Inverse relationship
    
    # Conservative approach: use only fraction of Kelly
    conservative_kelly = kelly_fraction * 0.5  # 50% of Kelly
    
    # Final volatility adjustment
    adjusted_kelly = conservative_kelly * vol_adjustment
    
    # Limits
    max_kelly = 0.1  # Maximum 10% of capital
    final_kelly = min(max(adjusted_kelly, 0.01), max_kelly)  # From 1% to 10%
    
    return {
        'kelly_fraction': final_kelly,
        'raw_kelly': kelly_fraction,
        'vol_adjustment': vol_adjustment,
        'recommendation': get_kelly_recommendation(final_kelly)
    }
```

---

## 🎚️ MODULE 7: ADAPTIVE THRESHOLDS AND STOP LOSS

### 7.1 Dynamic Stop Loss through volatility

#### 🛑 Volatility-Scaled Stop Loss

**Dynamic stop-loss based on volatility**:

```python
def volatility_scaled_stop_loss(entry_price, position_type, current_vol, lookback_vol):
    """
    Adaptive stop loss based on current volatility
    """
    # Base stop loss distance (in volatility units)
    base_stop_distance = 2.5  # 2.5 standard deviations
    
    # Volatility change adjustment
    vol_ratio = current_vol / lookback_vol
    
    # Adaptive distance
    if vol_ratio > 1.5:  # High volatility - wider stop loss
        adjusted_distance = base_stop_distance * 1.4
    elif vol_ratio > 1.2:
        adjusted_distance = base_stop_distance * 1.2
    elif vol_ratio < 0.7:  # Low volatility - tighter stop loss
        adjusted_distance = base_stop_distance * 0.8
    else:
        adjusted_distance = base_stop_distance
    
    # Stop loss price calculation
    stop_distance_price = entry_price * (current_vol * adjusted_distance)
    
    if position_type == 'LONG':
        stop_loss_price = entry_price - stop_distance_price
    else:  # SHORT
        stop_loss_price = entry_price + stop_distance_price
    
    return {
        'stop_loss_price': stop_loss_price,
        'stop_distance_pct': (stop_distance_price / entry_price),
        'vol_adjustment': vol_ratio,
        'distance_multiplier': adjusted_distance
    }
```

---

## 📋 CONCLUSION AND RECOMMENDATIONS

### Key principles for using volatility:

1. **🔄 Adaptivity** - strategy parameters should dynamically adapt to current volatility
2. **⚖️ Inverse proportionality** - position size inversely proportional to volatility
3. **🛡️ Protective mechanisms** - extreme volatility requires special precautions
4. **📊 Multiple metrics** - use different volatility measurement methods
5. **🎯 Regime specificity** - different market regimes require different approaches


