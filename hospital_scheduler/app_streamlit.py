
import streamlit as st
from src.utils import load_hospitals, load_patients, round_hour
from src.slot_manager import SlotManager
from src.scheduler import allocate_patients_to_hospitals
import pandas as pd
import tempfile, os

st.set_page_config(page_title="Hospital Scheduler", layout="wide")
st.title("🏥 Hospital Patient Scheduling System (Demo)")

st.sidebar.header("Inputs")
hosp_file = st.sidebar.file_uploader("Hospitals JSON (optional)", type=["json"])
pat_file = st.sidebar.file_uploader("Patients JSON (optional)", type=["json"])
use_sample = st.sidebar.checkbox("Use sample data", value=True)

if st.sidebar.button("Run scheduling"):
    # write uploaded files to temp if provided
    tmpd = tempfile.mkdtemp()
    if hosp_file:
        hpath = os.path.join(tmpd, "hospitals.json")
        with open(hpath, "wb") as f:
            f.write(hosp_file.read())
    else:
        hpath = "sample_data/hospitals.json"
    if pat_file:
        ppath = os.path.join(tmpd, "patients.json")
        with open(ppath, "wb") as f:
            f.write(pat_file.read())
    else:
        ppath = "sample_data/patients.json"

    hospitals = load_hospitals(hpath)
    patients = load_patients(ppath)

    if not patients or not hospitals:
        st.error("No patients or hospitals loaded.")
    else:
        base = round_hour(min(p.arrival for p in patients))
        slot_manager = SlotManager(hospitals, horizon_hours=24, base_hour=base)
        slot_manager.init_slots(base)
        df = allocate_patients_to_hospitals(patients, hospitals, slot_manager, max_delay_hours=4)
        st.success(f"Scheduled {len(df[df.assigned_hospital_id.notna()])} patients; {len(df[df.assigned_hospital_id.isna()])} waitlisted")
        st.dataframe(df.astype(str))
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download schedule CSV", csv, file_name="schedule.csv", mime="text/csv")
