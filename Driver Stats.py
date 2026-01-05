import streamlit as st
import pandas as pd
from drivers import load_drivers

# set page configuration
st.set_page_config(page_title="Driver Statistics", layout="wide")

st.title("Formula 1 Drivers")
st.caption("View career statistics, performance ratings, and contract details for each driver")

# file paths
drivers_csv = "2023_drivers.csv"
ratings_csv = "2023_rating.csv"

# load all drivers
drivers = load_drivers(drivers_csv, ratings_csv)

# dropdown selector for driver
driver_names = sorted(d.name for d in drivers)
selected_name = st.selectbox("Select a driver", driver_names)

driver = next(d for d in drivers if d.name == selected_name)

# display driver header
st.subheader(f"{driver.name} ({driver.abbreviation})")

# create three columns for identity, career stats, and performance
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### Identity")
    st.write("Team:", driver.team)
    st.write("Country:", driver.country)
    st.write("Date of Birth:", driver.date_of_birth)
    st.write("Place of Birth:", driver.place_of_birth)
    st.write("Age:", driver.age)
    st.write("Car Number:", driver.car_number)

with col2:
    st.markdown("### Career Statistics")
    st.write("Grands Prix Entered:", driver.grands_prix_entered)
    st.write("Podiums:", driver.podiums)
    st.write("Points:", driver.points)
    st.write("World Championships:", driver.world_championships)
    st.write("Highest Race Finish:", driver.highest_race_finish)
    st.write("Highest Grid Position:", driver.highest_grid_position)

with col3:
    st.markdown("### Performance Ratings")
    st.metric("Overall Rating", driver.rating)
    st.metric("Experience", driver.experience)
    st.metric("Racecraft", driver.racecraft)
    st.metric("Awareness", driver.awareness)
    st.metric("Pace", driver.pace)

# collapsible contract details section
with st.expander("Contract Details"):
    st.write("Contract Cost:", f"${driver.contract_cost:,}")
    st.write("Salary:", f"${driver.salary:,}")
    st.write("Buyout:", f"${driver.buyout:,}")