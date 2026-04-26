from dataclasses import dataclass


@dataclass
class URLCheck:
    url: str
    risk_level: str
    reason: str