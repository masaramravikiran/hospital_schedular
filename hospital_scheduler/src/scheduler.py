

from heapq import heappush, heappop
from datetime import timedelta
from .utils import manhattan, round_hour, hour_slot_index
from collections import defaultdict
import pandas as pd

def allocate_patients_to_hospitals(patients, hospitals, slot_manager, max_delay_hours=4):
    '''
    patients: list of Patient objects (with arrival datetime)
    hospitals: list of Hospital objects
    slot_manager: SlotManager instance with init_slots called (base_hour set)
    max_delay_hours: how many hours we'll try to schedule into future
    Returns DataFrame with schedule rows:
      patient_id, patient_name, assigned_hospital_id, assigned_hour_index, assigned_time (datetime), severity, arrival
    Algorithm (simplified, realistic demo):
    1. Sort patients by arrival time ascending.
    2. For each arrival time batch, build a priority queue ordered by (-severity, arrival_time) (severity high first).
    3. For each patient in priority order, pick nearest hospital by manhattan distance that has an available slot in the same hour.
       If none, search subsequent hours up to max_delay_hours.
    4. If no slot found, mark as 'waitlist' (assigned_hospital_id=None).
    '''
    # ensure patients sorted by arrival
    patients_sorted = sorted(patients, key=lambda p: p.arrival)

    base_hour = slot_manager.base_hour
    rows = []

    # process in arrival order but schedule by severity within same minute window
    # We'll bucket patients by minute to simulate near-simultaneous arrivals
    from itertools import groupby
    get_min = lambda p: p.arrival.replace(second=0, microsecond=0)
    for minute, group in groupby(patients_sorted, key=get_min):
        batch = list(group)
        # build priority queue: (-severity, arrival_time, patient)
        pq = []
        for p in batch:
            heappush(pq, (-p.severity, p.arrival, p))

        while pq:
            _, _, p = heappop(pq)
            # candidate hospitals sorted by distance
            hosp_sorted = sorted(hospitals, key=lambda h: manhattan(p, h))
            assigned = False
            arrival_hour_idx = hour_slot_index(p.arrival, base_hour)
            for h in hosp_sorted:
                # try same hour first, then future hours up to max_delay_hours
                for delta in range(0, max_delay_hours+1):
                    hi = arrival_hour_idx + delta
                    if hi < 0:
                        continue
                    if hi >= slot_manager.horizon:
                        continue
                    if slot_manager.allocate(h.id, hi):
                        assigned_time = base_hour + timedelta(hours=hi)
                        rows.append({
                            "patient_id": p.id,
                            "patient_name": p.name,
                            "severity": p.severity,
                            "arrival": p.arrival,
                            "assigned_hospital_id": h.id,
                            "assigned_hospital_name": h.name,
                            "assigned_hour_index": hi,
                            "assigned_time": assigned_time
                        })
                        assigned = True
                        break
                if assigned:
                    break
            if not assigned:
                # waitlist
                rows.append({
                    "patient_id": p.id,
                    "patient_name": p.name,
                    "severity": p.severity,
                    "arrival": p.arrival,
                    "assigned_hospital_id": None,
                    "assigned_hospital_name": None,
                    "assigned_hour_index": None,
                    "assigned_time": None
                })

    df = pd.DataFrame(rows)
    # sort by assigned time then severity
    df = df.sort_values(by=["assigned_time", "severity"], ascending=[True, False], na_position='last').reset_index(drop=True)
    return df
