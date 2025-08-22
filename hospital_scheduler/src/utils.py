
from datetime import datetime, timedelta
import json
from .models import Hospital, Patient
from dateutil import parser

def load_hospitals(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return [Hospital(**h) for h in data]

def load_patients(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    patients = []
    for p in data:
        p2 = p.copy()
        p2['arrival'] = parser.isoparse(p['arrival']) if isinstance(p['arrival'], str) else p['arrival']
        patients.append(Patient(**p2))
    return patients

def manhattan(a, b):
    return abs(a.x - b.x) + abs(a.y - b.y)

def round_hour(dt):
    return dt.replace(minute=0, second=0, microsecond=0)

def hour_slot_index(dt, base):
    # returns integer hour offset from base (e.g., 08:00 -> 0)
    delta = dt - base
    return int(delta.total_seconds() // 3600)
