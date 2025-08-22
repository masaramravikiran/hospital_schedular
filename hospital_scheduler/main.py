
import argparse
from src.utils import load_hospitals, load_patients, round_hour
from src.slot_manager import SlotManager
from src.scheduler import allocate_patients_to_hospitals
import pandas as pd

def main():
    ap = argparse.ArgumentParser(description="Hospital Patient Scheduling CLI")
    ap.add_argument("--patients", required=True, help="Path to patients JSON")
    ap.add_argument("--hospitals", required=True, help="Path to hospitals JSON")
    ap.add_argument("--out", default="schedule.csv", help="Output CSV")
    ap.add_argument("--horizon_hours", type=int, default=24, help="Hours to initialize slots for")
    ap.add_argument("--max_delay_hours", type=int, default=4, help="How many future hours to try scheduling into")
    args = ap.parse_args()

    hospitals = load_hospitals(args.hospitals)
    patients = load_patients(args.patients)
    if not hospitals or not patients:
        raise SystemExit("No hospitals or patients loaded.")

    base = round_hour(min(p.arrival for p in patients))
    slot_manager = SlotManager(hospitals, horizon_hours=args.horizon_hours, base_hour=base)
    slot_manager.init_slots(base)
    df = allocate_patients_to_hospitals(patients, hospitals, slot_manager, max_delay_hours=args.max_delay_hours)
    df.to_csv(args.out, index=False)
    print(f"Saved schedule to {args.out}")
    print(df.to_string(index=False))

if __name__ == '__main__':
    main()
