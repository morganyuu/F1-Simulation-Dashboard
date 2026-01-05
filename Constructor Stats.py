import streamlit as st
from teams import load_teams

# set page configuration
st.set_page_config(page_title="Constructor Statistics", layout="wide")

st.title("Formula 1 Constructors")
st.caption("Explore technical, historical, and organizational data for each team")

# file path
teams_csv = "2023_teams.csv"

# load all teams
teams = load_teams(teams_csv)

# dropdown selector for team
team_names = sorted(teams.keys())
selected_team = st.selectbox("Select a team", team_names)

team = teams[selected_team]

# display team header
st.subheader(team.full_team_name)

# create three columns for organization, car & power unit, and achievements
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### Organization")
    st.write("Base:", team.base)
    st.write("Team Chief:", team.team_chief)
    st.write("Technical Chief:", team.technical_chief)
    st.write("First Team Entry:", team.first_team_entry)

with col2:
    st.markdown("### Car & Power Unit")
    st.write("Chassis:", team.chassis)
    st.write("Power Unit:", team.power_unit)

with col3:
    st.markdown("### Achievements")
    st.metric("World Championships", team.world_championships)
    st.metric("Pole Positions", team.pole_positions)
    st.metric("Fastest Laps", team.fastest_laps)
    st.write("Highest Race Finish:", team.highest_race_finish)