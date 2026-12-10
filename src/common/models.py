from dataclasses import dataclass


@dataclass
class Rule:
    type: str
    value: str
    source: str = ""
    target: str = "REJECT"
