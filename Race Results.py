import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from circuit import load_circuits
from race import simulate_race

st.title("Race Results")

# file paths for the CSVs
calendar_csv = "2023_calendar.csv"
drivers_csv = "2023_drivers.csv"
ratings_csv = "2023_rating.csv"

# load circuits from the calendar
circuits = load_circuits(calendar_csv, baseline_dict=None)

# allow user to select the round
round_number = st.selectbox(
    "Select Round",
    options=sorted(circuits.keys())
)

circuit = circuits[round_number]

# ensure baseline lap time is set to avoid NoneType errors
baseline_lap_times = {
    "Sakhir": 91.343,
    "Jeddah": 98.696,
    "Melbourne": 84.247,
    "Baku": 108.539,
    "Miami": 94.193,
    "Imola": 89.326,
    "Monaco": 79.433,
    "Catalunya": 80.147,
    "Montréal": 78.205,
    "Spielberg": 70.363,
    "Silverstone": 94.789,
    "Budapest": 84.529,
    "Spa-Francorchamps": 112.670,
    "Zandvoort": 77.529,
    "Monza": 89.326,
    "Singapore": 100.660,
    "Suzuka": 98.892,
    "Lusail": 88.535,
    "Austin": 103.046,
    "Mexico City": 85.401,
    "São Paulo": 76.110,
    "Las Vegas": 100.265,
    "Yas Island": 91.343
}

# set baseline lap time from city mapping
if circuit.baseline_lap_time is None:
    city = circuit.city
    if city in baseline_lap_times:
        circuit.baseline_lap_time = baseline_lap_times[city]

# final fallback if still None
if circuit.baseline_lap_time is None:
    st.warning(f"No baseline found for {circuit.city}. Using default value of 100s.")
    circuit.baseline_lap_time = 100.0

# run the race simulation for the selected round
results, fastest_driver, fastest_tire, fastest_lap = simulate_race(
    drivers_csv,
    ratings_csv,
    circuit
)

# create a DataFrame to display race results
df = pd.DataFrame(
    [(d, t, len(p)) for d, t, _, p in results],
    columns=["Driver", "Total Time (s)", "Pit Stops"]
)

st.subheader("Race Classification")
st.dataframe(df, use_container_width=True)

# display the fastest lap information
st.metric(
    "Fastest Lap",
    f"{fastest_driver}",
    f"{fastest_lap:.3f}s ({fastest_tire} tire)"
)