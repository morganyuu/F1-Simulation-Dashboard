import pandas as pd


class Circuit:
    """
    represents a formula 1 circuit and stores all static track data
    required for race and championship simulations
    """
    def __init__(
        self,
        round,
        race_date,
        gp_name,
        country,
        city,
        circuit_name,
        laps,
        lap_distance,
        race_distance,
        turns=None,
        drs_zones=None,
        lap_record=None,
        record_owner=None,
        record_year=None,
        baseline_lap_time=None,
    ):
        # general race and circuit identifiers
        self.round = int(round)
        self.race_date = race_date
        self.gp_name = gp_name
        self.country = country
        self.city = city
        self.circuit_name = circuit_name

        # distance and lap information used for timing calculations
        self.laps = int(laps)
        self.lap_distance = float(lap_distance)
        self.race_distance = float(race_distance)

        # optional metadata from the calendar csv
        self.turns = turns
        self.drs_zones = drs_zones
        self.lap_record = lap_record
        self.record_owner = record_owner
        self.record_year = record_year

        # default fallback lap time used only if no baseline is resolved
        self.base_lap_time = 100.0
        self.baseline_lap_time = baseline_lap_time


def load_circuits(csv_path, baseline_dict=None):
    """
    loads circuit data from the season calendar csv and returns
    a dictionary of circuit objects keyed by round number
    """
    df = pd.read_csv(csv_path)

    # determine which column contains the grand prix name
    gp_col = None
    for candidate in ["GP Name", "Grand Prix", "Race Name"]:
        if candidate in df.columns:
            gp_col = candidate
            break

    # stop execution if no suitable gp name column exists
    if gp_col is None:
        raise ValueError("No GP name column found in calendar CSV")

    circuits = {}

    # iterate over each race entry in the calendar
    for _, row in df.iterrows():
        gp_name = row[gp_col]

        # extract lap count safely in case of missing values
        laps = (
            int(row["Number of Laps"])
            if "Number of Laps" in df.columns and not pd.isna(row["Number of Laps"])
            else 0
        )

        # extract circuit length per lap
        lap_distance = (
            float(row["Circuit Length(km)"])
            if not pd.isna(row["Circuit Length(km)"])
            else 0.0
        )

        # extract total race distance
        race_distance = (
            float(row["Race Distance(km)"])
            if not pd.isna(row["Race Distance(km)"])
            else 0.0
        )

        # attempt to match a baseline lap time if a dictionary is provided
        baseline = None
        if baseline_dict:
            for key, val in baseline_dict.items():
                if key.lower() in gp_name.lower():
                    baseline = float(val)
                    break

        # create the circuit object for this round
        circuit = Circuit(
            round=row["Round"],
            race_date=row["Race Date"],
            gp_name=gp_name,
            country=row["Country"],
            city=row["City"],
            circuit_name=row["Circuit Name"],
            laps=laps,
            lap_distance=lap_distance,
            race_distance=race_distance,
            turns=row.get("Turns"),
            drs_zones=row.get("DRS Zones"),
            lap_record=row.get("Lap Record"),
            record_owner=row.get("Record Owner"),
            record_year=row.get("Record Year"),
            baseline_lap_time=baseline,
        )

        # store the circuit using the round number as key
        circuits[int(row["Round"])] = circuit

    # return all circuits indexed by round
    return circuits