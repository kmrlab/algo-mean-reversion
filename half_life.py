"""
██╗  ██╗███╗   ███╗██████╗ ██╗      █████╗ ██████╗ 
██║ ██╔╝████╗ ████║██╔══██╗██║     ██╔══██╗██╔══██╗
█████╔╝ ██╔████╔██║██████╔╝██║     ███████║██████╔╝
██╔═██╗ ██║╚██╔╝██║██╔══██╗██║     ██╔══██║██╔══██╗
██║  ██╗██║ ╚═╝ ██║██║  ██║███████╗██║  ██║██████╔╝
╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═════╝ 

Crafted with ❤️ by Kristofer Meio-Renn

Found this useful? Star the repo to show your support! Thank you!
GitHub: https://github.com/kmrlab
"""

import requests
import pandas as pd
import numpy as np
from datetime import datetime, timezone
import time

# Parameters
SYMBOL = 'BTCUSDT'
INTERVAL = '1m'
START_DATE = '2025-01-01'
END_DATE = '2025-07-20'
SMA_PERIOD = 50
BASE_URL = 'https://api.binance.com'

def get_binance_data(symbol, interval, start_date, end_date):
    """Get data from Binance API"""
    
    # Convert dates to timestamp (milliseconds)
    start_ts = int(datetime.strptime(start_date, '%Y-%m-%d').replace(tzinfo=timezone.utc).timestamp() * 1000)
    end_ts = int(datetime.strptime(end_date, '%Y-%m-%d').replace(tzinfo=timezone.utc).timestamp() * 1000)
    
    all_data = []
    current_start = start_ts
    
    while current_start < end_ts:
        url = f"{BASE_URL}/api/v3/klines"
        params = {
            'symbol': symbol,
            'interval': interval,
            'startTime': current_start,
            'endTime': min(current_start + 1000 * 60 * 1000, end_ts),  # maximum 1000 candles at once
            'limit': 1000
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if not data:
                break
                
            all_data.extend(data)
            current_start = data[-1][6] + 1  # next timestamp after last candle
            
            # Small delay to avoid rate limit
            time.sleep(0.1)
            
        except requests.exceptions.RequestException as e:
            print(f"Error requesting data: {e}")
            break
    
    return all_data

def calculate_half_life(deviations):
    """Calculate half-life for time series deviations"""
    
    # Remove NaN values
    clean_deviations = deviations.dropna()
    
    if len(clean_deviations) < 10:
        return None, None
    
    # Calculate first-order autocorrelation
    autocorr_1 = clean_deviations.autocorr(lag=1)
    
    if autocorr_1 is None or autocorr_1 <= 0 or autocorr_1 >= 1:
        return None, None
    
    # Half-life formula: ln(0.5) / ln(ρ), where ρ is autocorrelation coefficient
    half_life_periods = np.log(0.5) / np.log(autocorr_1)
    half_life_minutes = half_life_periods  # since timeframe is 1 minute
    
    return half_life_minutes, half_life_periods

def main():
    print(f"Loading {SYMBOL} data from {START_DATE} to {END_DATE}...")
    
    # Get data
    klines_data = get_binance_data(SYMBOL, INTERVAL, START_DATE, END_DATE)
    
    if not klines_data:
        print("Failed to get data")
        return
    
    # Create DataFrame
    df = pd.DataFrame(klines_data, columns=[
        'open_time', 'open', 'high', 'low', 'close', 'volume',
        'close_time', 'quote_asset_volume', 'number_of_trades',
        'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume', 'ignore'
    ])
    
    # Convert data types
    df['close'] = pd.to_numeric(df['close'])
    df['open_time'] = pd.to_datetime(df['open_time'], unit='ms')
    
    print(f"Retrieved {len(df)} candles")
    
    # Calculate SMA 50
    df['sma_50'] = df['close'].rolling(window=SMA_PERIOD).mean()
    
    # Calculate deviation from SMA (in percentage)
    df['deviation'] = ((df['close'] - df['sma_50']) / df['sma_50']) * 100
    
    # Calculate half-life
    half_life_minutes, half_life_candles = calculate_half_life(df['deviation'])
    
    # Results
    print("\n" + "="*50)
    print("HALF-LIFE ANALYSIS RESULTS")
    print("="*50)
    print(f"Symbol: {SYMBOL}")
    print(f"Timeframe: {INTERVAL}")
    print(f"SMA Period: {SMA_PERIOD}")
    print(f"Analysis Period: {START_DATE} - {END_DATE}")
    print(f"Number of candles: {len(df)}")
    print(f"Valid deviations: {df['deviation'].count()}")
    
    if half_life_minutes is not None:
        print(f"\nHalf-life period:")
        print(f"  • In minutes: {half_life_minutes:.2f}")
        print(f"  • In candles: {half_life_candles:.2f}")
        print(f"  • In hours: {half_life_minutes/60:.2f}")
        print(f"  • In days: {half_life_minutes/(60*24):.2f}")
        
        # Additional statistics
        autocorr_1 = df['deviation'].dropna().autocorr(lag=1)
        mean_deviation = df['deviation'].mean()
        std_deviation = df['deviation'].std()
        
        print(f"\nAdditional statistics:")
        print(f"  • Autocorrelation (lag=1): {autocorr_1:.4f}")
        print(f"  • Mean deviation: {mean_deviation:.4f}%")
        print(f"  • Standard deviation: {std_deviation:.4f}%")
        
    else:
        print(f"\nFailed to calculate half-life (insufficient data or incorrect autocorrelation)")
    
    # Save results to CSV (optional)
    output_file = f"{SYMBOL}_half_life_analysis.csv"
    df[['open_time', 'close', 'sma_50', 'deviation']].to_csv(output_file, index=False)
    print(f"\nData saved to file: {output_file}")

if __name__ == "__main__":
    main()
