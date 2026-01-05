import streamlit as st

st.set_page_config(
    page_title="F1 Race Simulator",
    layout="wide"
)

st.title("Formula 1 Simulation & Analytics")

st.markdown("""
Welcome to the **F1 Simulation Dashboard**.

Use the navigation panel on the left to explore the following sections:

- **Race Results:** View detailed classification, lap times, and pit stops for each Grand Prix.  
- **Driver Statistics:** Explore individual driver profiles, ratings, and career statistics.  
- **Constructor Statistics:** Check team details, historical performance, and technical specifications.  
- **Championship Standings:** Track the progress of the Drivers' and Constructors' Championships throughout the season.
""")