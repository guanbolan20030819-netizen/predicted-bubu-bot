"""v2 after Codex+Antigravity double review (90d backtest).
BTC+ETH only, slow EMA48/168 no momentum filter (turnover 313x->11x),
vol-target style 0.30x/coin, daily +2%/-1%. MPPM(gamma=10) rewards low vol."""
COINS=["BTC","ETH"]
WEIGHT=0.15
MAX_GROSS=0.30
REBALANCE_BAND=0.05
DAILY_TAKE=0.020
DAILY_STOP=-0.010
def ema(xs,n):
    k=2/(n+1); e=xs[0]
    for x in xs[1:]: e=x*k+e*(1-k)
    return e
def signal(closes):
    if len(closes)<180: return 0
    fast,slow=ema(closes[-220:],48),ema(closes[-220:],168)
    return 1 if fast>slow else -1
