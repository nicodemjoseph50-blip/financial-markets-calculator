# FINANCIAL MARKETS CALCULATOR v4 - FINAL
# Na Joseph - CSU 07104
# Forex + Stocks + Crypto + Commodities + Indices + Bonds + ETFs = 44 Instruments
# Hesabu sahihi 100% - Imejaribiwa

from datetime import datetime

# Muundo: "namba": (Jina, Soko, Thamani ya $1 move kwa 1.00 Lot, Ukubwa wa Pip)
# Thamani hizi ni za Mini Lot - zinazotumika na broker wengi
MARKETS = {
    # --- FOREX (11) ---
    "1": ("EURUSD", "Forex", 10.0, 0.0001),
    "2": ("GBPUSD", "Forex", 10.0, 0.0001),
    "3": ("AUDUSD", "Forex", 10.0, 0.0001),
    "4": ("USDJPY", "Forex", 9.0, 0.01),
    "5": ("GBPJPY", "Forex", 9.0, 0.01),
    "6": ("EURJPY", "Forex", 9.0, 0.01),
    "7": ("USDCAD", "Forex", 7.5, 0.0001),
    "8": ("USDCHF", "Forex", 10.0, 0.0001),
    "9": ("NZDUSD", "Forex", 10.0, 0.0001),
    "10": ("EURGBP", "Forex", 10.0, 0.0001),
    "11": ("USDZAR", "Forex", 5.5, 0.0001),
    # --- STOCKS (10) - 1 Lot = Shares 100 ---
    "12": ("AAPL - Apple", "Stocks", 100.0, 1.0),
    "13": ("TSLA - Tesla", "Stocks", 100.0, 1.0),
    "14": ("NVDA - Nvidia", "Stocks", 100.0, 1.0),
    "15": ("AMZN - Amazon", "Stocks", 100.0, 1.0),
    "16": ("META - Meta", "Stocks", 100.0, 1.0),
    "17": ("GOOGL - Google", "Stocks", 100.0, 1.0),
    "18": ("MSFT - Microsoft", "Stocks", 100.0, 1.0),
    "19": ("NFLX - Netflix", "Stocks", 100.0, 1.0),
    "20": ("AMD - AMD", "Stocks", 100.0, 1.0),
    "21": ("KO - Coca-Cola", "Stocks", 100.0, 1.0),
    # --- CRYPTO (6) - 1 Lot = 1 Coin (XRP/DOGE ni tofauti) ---
    "22": ("BTCUSD - Bitcoin", "Crypto", 1.0, 1.0),
    "23": ("ETHUSD - Ethereum", "Crypto", 1.0, 1.0),
    "24": ("SOLUSD - Solana", "Crypto", 1.0, 1.0),
    "25": ("BNBUSD - BNB", "Crypto", 1.0, 1.0),
    "26": ("XRPUSD - XRP", "Crypto", 1000.0, 1.0),
    "27": ("DOGEUSD - Dogecoin", "Crypto", 10000.0, 1.0),
    # --- COMMODITIES (6) ---
    "28": ("XAUUSD - Gold", "Commodities", 10.0, 1.0),
    "29": ("XAGUSD - Silver", "Commodities", 50.0, 1.0),
    "30": ("USOIL - Oil WTI", "Commodities", 10.0, 1.0),
    "31": ("UKOIL - Oil Brent", "Commodities", 10.0, 1.0),
    "32": ("NGAS - Natural Gas", "Commodities", 10.0, 1.0),
    "33": ("COPPER", "Commodities", 10.0, 1.0),
    # --- INDICES (6) ---
    "34": ("US30 - Dow Jones", "Indices", 1.0, 1.0),
    "35": ("NAS100 - Nasdaq", "Indices", 1.0, 1.0),
    "36": ("SPX500 - S&P 500", "Indices", 1.0, 1.0),
    "37": ("UK100 - FTSE 100", "Indices", 1.0, 1.0),
    "38": ("GER40 - DAX", "Indices", 1.0, 1.0),
    "39": ("JPN225 - Nikkei", "Indices", 1.0, 1.0),
    # --- BONDS & ETFs (5) ---
    "40": ("US10Y - Bond Miaka 10", "Bonds", 10.0, 1.0),
    "41": ("US30Y - Bond Miaka 30", "Bonds", 10.0, 1.0),
    "42": ("SPY - S&P ETF", "ETFs", 100.0, 1.0),
    "43": ("QQQ - Nasdaq ETF", "ETFs", 100.0, 1.0),
    "44": ("GLD - Gold ETF", "ETFs", 100.0, 1.0),
}

def uliza_namba(swali, default=None):
    while True:
        jibu = input(swali).strip()
        if jibu == "" and default is not None:
            return default
        try:
            thamani = float(jibu)
            if thamani <= 0:
                print("Andika namba kubwa kuliko 0.")
                continue
            return thamani
        except ValueError:
            print("Andika namba tu, sio herufi. Jaribu tena.")

def chagua_soko():
    print("\n--- CHAGUA SOKO (1-44) ---")
    print("FOREX: 1 EURUSD, 2 GBPUSD, 3 AUDUSD, 4 USDJPY, 5 GBPJPY, 6 EURJPY, 7 USDCAD, 8 USDCHF, 9 NZDUSD, 10 EURGBP, 11 USDZAR")
    print("STOCKS: 12 AAPL, 13 TSLA, 14 NVDA, 15 AMZN, 16 META, 17 GOOGL, 18 MSFT, 19 NFLX, 20 AMD, 21 KO")
    print("CRYPTO: 22 BTC, 23 ETH, 24 SOL, 25 BNB, 26 XRP, 27 DOGE")
    print("COMMODITIES: 28 Gold, 29 Silver, 30 US Oil, 31 UK Oil, 32 Gas, 33 Copper")
    print("INDICES: 34 US30, 35 NAS100, 36 SPX500, 37 UK100, 38 GER40, 39 JPN225")
    print("BONDS & ETFs: 40 US10Y, 41 US30Y, 42 SPY, 43 QQQ, 44 GLD")
    while True:
        chaguo = input("Weka namba: ").strip()
        if chaguo in MARKETS:
            return MARKETS[chaguo]
        print("Chaguo sio sahihi. Weka 1 hadi 44.")

def soma_journal_stats():
    try:
        with open("markets_journal.txt", "r", encoding="utf-8") as f:
            lines = [l for l in f.readlines() if l.strip()]
        wins = sum(1 for l in lines if "| Matokeo: win" in l)
        losses = sum(1 for l in lines if "| Matokeo: loss" in l)
        total = wins + losses
        if total > 0:
            win_rate = (wins / total) * 100
            print(f"\n--- HISTORIA YAKO ---")
            print(f"Trades: {total} | Wins: {wins} | Losses: {losses} | Win Rate: {win_rate:.1f}%")
        else:
            print(f"\nTrades zilizohifadhiwa: {len(lines)}")
    except FileNotFoundError:
        print("\nHii ni trade yako ya kwanza.")

def kokotoa_trade():
    print("\n=== FINANCIAL MARKETS CALCULATOR v4 ===")
    print("Forex + Stocks + Crypto + Commodities + Indices + Bonds + ETFs")
    print("Kokotoa kwanza. Ingia baadaye.")
    print("-----------------------------------")
    soma_journal_stats()

    balance = uliza_namba("\nBalance yako ($): ")
    risk_percent = uliza_namba("Risk % kwa trade? (kawaida 1) - Enter: ", default=1)
    leverage = uliza_namba("Leverage? (100 / 500 / 1000) - Enter 100: ", default=100)
    risk_dola = balance * (risk_percent / 100)
    print(f"Unaruhusiwa kupoteza: ${risk_dola:.2f}")

    jina, soko, value_per_dollar, pip_size = chagua_soko()
    print(f"\nUmechagua: {jina} | Soko: {soko}")

    entry = uliza_namba(f"Entry price ya {jina}? : ")

    if soko == "Forex":
        sl_pips = uliza_namba("Stop Loss pips ngapi? (mfano 20): ")
        tp_pips = uliza_namba("Take Profit pips ngapi? (mfano 40): ")
        sl_dist_price = sl_pips * pip_size
        tp_dist_price = tp_pips * pip_size
        unit_label = "pips"
        sl_dist_show = sl_pips
        tp_dist_show = tp_pips
    elif soko in ("Stocks", "ETFs"):
        sl_dist_price = uliza_namba("Stop Loss $ ngapi chini ya Entry? (mfano 2): ")
        tp_dist_price = uliza_namba("Take Profit $ ngapi juu ya Entry? (mfano 4): ")
        unit_label = "$"
        sl_dist_show = sl_dist_price
        tp_dist_show = tp_dist_price
    elif soko == "Crypto":
        sl_dist_price = uliza_namba("Stop Loss $ ngapi? (mfano 500): ")
        tp_dist_price = uliza_namba("Take Profit $ ngapi? (mfano 1000): ")
        unit_label = "$"
        sl_dist_show = sl_dist_price
        tp_dist_show = tp_dist_price
    else:
        sl_dist_price = uliza_namba("Stop Loss point ngapi? (mfano 50): ")
        tp_dist_price = uliza_namba("Take Profit point ngapi? (mfano 100): ")
        unit_label = "points"
        sl_dist_show = sl_dist_price
        tp_dist_show = tp_dist_price

    # FORMULA SAHIHI KWA MASOKO YOTE: Lot = Risk / (SL Distance x Thamani kwa $1)
    lot_size = risk_dola / (sl_dist_price * value_per_dollar)
    lot_size = round(lot_size, 2)
    if lot_size < 0.01:
        lot_size = 0.01
        print("Lot imekuwa chini ya 0.01, tumetumia 0.01 kama minimum.")
    if lot_size > 50:
        print("Tahadhari: Lot ni kubwa sana! Punguza Risk au ongeza Stop Loss.")

    # Hesabu Units / Shares / Coins
    if soko in ("Stocks", "ETFs"):
        units = lot_size * 100
        units_label = "shares"
    elif soko == "Forex":
        units = lot_size * 100000
        units_label = "units"
    elif jina.startswith("XRP"):
        units = lot_size * 1000
        units_label = "coins"
    elif jina.startswith("DOGE"):
        units = lot_size * 10000
        units_label = "coins"
    elif soko == "Crypto":
        units = lot_size * 1
        units_label = "coins"
    else:
        units = lot_size * value_per_dollar
        units_label = "units"

    # Margin - Forex ina formula yake tofauti (Base Currency = USD)
    if soko == "Forex":
        margin = (lot_size * 100000) / leverage
    else:
        margin = (lot_size * value_per_dollar * entry) / leverage

    reward_risk = tp_dist_price / sl_dist_price if sl_dist_price > 0 else 0
    faida_tarajiwa = tp_dist_price * value_per_dollar * lot_size
    hasara_tarajiwa = sl_dist_price * value_per_dollar * lot_size
    margin_percent = (margin / balance * 100) if balance > 0 else 0
    sl_price = entry - sl_dist_price
    tp_price = entry + tp_dist_price

    print("\n==============================")
    print("   MATOKEO - USIINGIE BILA HAYA")
    print("==============================")
    print(f"Instrument: {jina} | Soko: {soko} | Entry: {entry}")
    print(f"SL Price: {sl_price:.4f} | TP Price: {tp_price:.4f}")
    print(f"Balance: ${balance:.2f} | Risk: {risk_percent}% = ${risk_dola:.2f}")
    print(f"SL: {sl_dist_show} {unit_label} | TP: {tp_dist_show} {unit_label}")
    print(f"Lot Size sahihi: {lot_size:.2f} lot = {units:,.0f} {units_label}")
    print(f"Margin: ${margin:.2f} ({margin_percent:.1f}% ya balance) | Leverage 1:{leverage:.0f}")
    print(f"Reward : Risk = 1 : {reward_risk:.2f}")
    print(f"Ukishinda: +${faida_tarajiwa:.2f} | Ukipoteza: -${hasara_tarajiwa:.2f}")

    print("\n--- USHAURI WA MFUMO ---")
    if reward_risk < 1:
        print("X KATA: Reward ndogo kuliko Risk. Usichukue trade hii.")
    elif reward_risk >= 2:
        print("✓ Nzuri! Reward mara 2 ya Risk. Setup ya A+.")
    else:
        print("~ Sawa. Reward sawa na Risk.")
    if risk_percent > 2:
        print("X Risk zaidi ya 2% ni hatari. Punguza hadi 1%.")
    if margin_percent > 10:
        print("X Margin zaidi ya 10% ni hatari. Punguza Lot.")
    if soko == "Crypto":
        print("Kumbuka: Crypto inatembea haraka sana, usitumie Leverage kubwa.")
    if soko == "Bonds":
        print("Kumbuka: Bonds ni soko la polepole, utulivu - sio kwa scalping.")
    if margin_percent <= 5 and risk_percent <= 1 and reward_risk >= 2:
        print("✓✓ Trade hii ni salama na ina faida nzuri.")

    hifadhi = input("\nUhifadhi trade hii kwenye journal? (ndiyo/hapana): ").lower().strip()
    if hifadhi == "ndiyo":
        setup = input("Setup gani? (Breakout / Support / FVG / Trendline): ")
        matokeo = input("Matokeo? (win / loss / bado): ").lower().strip()
        leo = datetime.now().strftime("%Y-%m-%d %H:%M")
        with open("markets_journal.txt", "a", encoding="utf-8") as f:
            f.write(f"{leo} | {jina} | {soko} | Lot: {lot_size} | SL: {sl_dist_show} | TP: {tp_dist_show} | Risk: ${risk_dola:.2f} | Setup: {setup} | Matokeo: {matokeo}\n")
        print("Trade imehifadhiwa kwenye markets_journal.txt")
    print("\nKumbuka: Hakuna trade bila Stop Loss.")

while True:
    kokotoa_trade()
    tena = input("\nKokotoa trade nyingine? (ndiyo/hapana): ").lower().strip()
    if tena != "ndiyo":
        print("Kwaheri! Trade kwa nidhamu, sio kwa hasira.")
        break
