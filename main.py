import time
import pandas as pd
from binance_client import client, all_usdt_pairs
from strategy import analyze
from trader import open_trade, set_leverage
from telegram_bot import STATE, run
import config

run()

while True:
    if not STATE["running"]:
        time.sleep(5)
        continue

    pairs = all_usdt_pairs() if STATE["auto"] else [STATE["pair"]]

    for p in pairs:
        kl = client.futures_klines(symbol=p, interval=config.TIMEFRAME, limit=50)
        df = pd.DataFrame(kl, columns=[
            't','o','h','l','c','v','x','q','n','taker','maker','i'
        ])
        df['close'] = df['c'].astype(float)

        signal = analyze(df)
        if signal:
            set_leverage(p, STATE["leverage"])
            price = df['close'].iloc[-1]
            qty = round(config.BASE_USDT / price, 3)
            open_trade(p, signal, qty)
            print(f"[ENTRY] {p} {signal}")
            time.sleep(60)

    time.sleep(config.SCAN_INTERVAL)
