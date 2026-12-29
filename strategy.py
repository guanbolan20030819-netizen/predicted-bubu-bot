"""Low-volatility trend strategy for predicted.gg crypto race.
MPPM(gamma=10) punishes volatility: small steady daily gains, hard stops."""
COINS=["BTC","ETH","SOL"]
WEIGHT=0.40          # target notional per coin, fraction of equity
MAX_GROSS=1.20
REBALANCE_BAND=0.10  # only trade if position off target by >10% equity
DAILY_TAKE=0.020     # bank the day at +2%
DAILY_STOP=-0.025    # flatten and stop at -2.5%
def ema(xs,n):
    k=2/(n+1); e=xs[0]
    for x in xs[1:]: e=x*k+e*(1-k)
    return e
def signal(closes):
    """+1 long, -1 short, 0 flat. EMA12/48 trend must agree with 24h momentum."""
    if len(closes)<60: return 0
    fast,slow=ema(closes[-60:],12),ema(closes[-60:],48)
    mom=closes[-1]/closes[-25]-1
    if fast>slow and mom>0.002: return 1
    if fast<slow and mom<-0.002: return -1
    return 0
