
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Hospital:
    id: str
    name: str
    x: float
    y: float
    capacity_per_hour: int

@dataclass
class Patient:
    id: str
    name: str
    arrival: datetime
    severity: int   # 1..10, 10 = most severe
    x: float
    y: float
