import streamlit as st
import pandas as pd
from championship import constructor_standings, constructor_podiums

# set page title and layout
st.set_page_config(page_title="Constructors Championship", layout="wide")

st.title("Constructors Championship")
st.caption("Final standings including points and podium finishes for the 2023 season")

# create a dataframe with constructor, points, and podium counts
df = pd.DataFrame(
    [
        {
            "Position": pos + 1,
            "Constructor": team_name,
            "Points": points,
            "1st": constructor_podiums[team_name]["1st"],
            "2nd": constructor_podiums[team_name]["2nd"],
            "3rd": constructor_podiums[team_name]["3rd"]
        }
        for pos, (team_name, points) in enumerate(sorted(
            constructor_standings.items(), key=lambda x: x[1], reverse=True
        ))
    ]
)

# reset index to remove the default column
df = df.reset_index(drop=True)

# display the table sorted by points
st.dataframe(
    df,
    use_container_width=True
)