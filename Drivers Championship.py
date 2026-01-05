import streamlit as st
import pandas as pd
from championship import championship_standings, podiums, driver_abbr_map

# set page title and layout
st.set_page_config(page_title="Drivers Championship", layout="wide")

st.title("Drivers Championship")
st.caption("Final standings including points and podium finishes for the 2023 season")

# create a dataframe with driver, abbreviation, points, and podium counts
df = pd.DataFrame(
    [
        {
            "Position": pos + 1,
            "Driver": driver_name,
            "Abbreviation": driver_abbr_map.get(driver_name, "N/A"),
            "Points": points,
            "1st": podiums[driver_name]["1st"],
            "2nd": podiums[driver_name]["2nd"],
            "3rd": podiums[driver_name]["3rd"]
        }
        for pos, (driver_name, points) in enumerate(sorted(
            championship_standings.items(), key=lambda x: x[1], reverse=True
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