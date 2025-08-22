
# Hospital Patient Scheduling System

A simple, local system to simulate and schedule patients to hospital appointment slots
based on severity, arrival time, and slot availability.

Features:
- Priority scheduling by severity (higher severity -> higher priority).
- Time-slot allocation with availability tracking (Fenwick-like).
- Streamlit UI to simulate live arrivals and view resulting schedule.
- CLI for batch scheduling from JSON files.
- Simple nearest-hospital allocation by Manhattan distance (for demo).

Run:
1. Create & activate venv
2. pip install -r requirements.txt
3. streamlit run app_streamlit.py
4. or: python main.py --patients sample_data/patients.json --hospitals sample_data/hospitals.json --out schedule.csv

This is a demo project — extend with real geo calculations, persistent DB, multi-resource scheduling, and triage rules.
