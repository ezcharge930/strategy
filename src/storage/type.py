
from dataclasses import dataclass, asdict

@dataclass
class CoinMartketPrice:
    instType: str
    instId: str
    last: float
    lastSz: float
    askPx: float
    askSz: float
    bidPx: float
    bidSz: float
    open24h: float
    high24h: float
    low24h: float
    volCcy24h: float
    vol24h: float
    ts: float
    sodUtc0: float
    sodUtc8: float
    
    def to_dict(self):
        return asdict(self)