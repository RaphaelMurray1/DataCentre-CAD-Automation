import streamlit as st
import subprocess
import sys
import os

import pandas as pd

from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="DataCentre CAD Automation",
    page_icon="🏢",
    layout="wide"
)

st.title("DataCentre CAD Automation")

st.caption(
    "Conceptual engineering design and QA/QC prototype"
)

st.sidebar.header("Project Information")

st.sidebar.write("Room length: 20 m")
st.sidebar.write("Room width: 15 m")
st.sidebar.write("Server racks: 24")
st.sidebar.write("Rack rows: 3")
st.sidebar.write("IT load: 192 kW")

st.sidebar.info(
    "This application currently uses the verified "
    "24-rack baseline configuration."
)

st.header("Project Generation")

scripts = [
    "generator.py",
    "preview.py",
    "validation.py",
    "schedule.py",
    "electrical.py",
    "mechanical.py",
    "cable_routing.py",
    "cable_preview.py",
    "cable_validation.py",
    "cable_schedule.py"
]

if st.button(
    "Generate Complete DataCentre Project",
    type="primary"
):

    logs = []

    environment = os.environ.copy()
    environment["MPLBACKEND"] = "Agg"

    for script in scripts:

        st.write(f"Running {script}...")

        result = subprocess.run(
            [sys.executable, str(PROJECT_DIR / script)],
            cwd=PROJECT_DIR,
            capture_output=True,
            text=True,
            env=environment
        )

        logs.append(
            f"FILE: {script}\n"
            f"{result.stdout}\n"
            f"{result.stderr}"
        )

        if result.returncode != 0:

            st.error(f"{script} failed.")

            st.code(
                result.stdout + result.stderr
            )

            break

    else:

        st.success(
            "All project generation scripts completed."
        )

    st.session_state["logs"] = logs

st.divider()

# Project visualisations

st.header("Engineering Drawings")

tab1, tab2, tab3, tab4 = st.tabs([
    "General Layout",
    "Electrical",
    "Mechanical",
    "Cable Routing"
])

drawings = [
    "datacentre_preview.png",
    "electrical_sld.png",
    "mechanical_preview.png",
    "datacentre_cable_preview.png"
]

with tab1:

    image = PROJECT_DIR / drawings[0]

    if image.exists():
        st.image(str(image), width="stretch")
    else:
        st.info("Generate the project to view this drawing.")

with tab2:

    image = PROJECT_DIR / drawings[1]

    if image.exists():
        st.image(str(image), width="stretch")
    else:
        st.info("Electrical drawing not generated yet.")

with tab3:

    image = PROJECT_DIR / drawings[2]

    if image.exists():
        st.image(str(image), width="stretch")
    else:
        st.info("Mechanical drawing not generated yet.")

with tab4:

    image = PROJECT_DIR / drawings[3]

    if image.exists():
        st.image(str(image), width="stretch")
    else:
        st.info("Cable-routing drawing not generated yet.")

# Engineering schedules

st.divider()

st.header("Engineering Schedules")

schedule_files = [
    "equipment_schedule.csv",
    "electrical_schedule.csv",
    "mechanical_schedule.csv",
    "cable_schedule.csv"
]

for schedule in schedule_files:

    file_path = PROJECT_DIR / schedule

    if file_path.exists():

        with st.expander(schedule):

            dataframe = pd.read_csv(file_path)

            st.dataframe(
                dataframe,
                width="stretch"
            )

# Execution logs

st.divider()

st.header("Execution Logs")

if "logs" in st.session_state:

    for log in st.session_state["logs"]:

        with st.expander("View execution details"):

            st.code(log)

else:

    st.info(
        "Click the project generation button to run the modules."
    )