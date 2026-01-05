import pandas as pd
from drivers import Driver
from pitstop_and_strategy import Strategy
from tires import Tire

def simulate_race(drivers_csv, ratings_csv, circuit):
    """
    simulates a race for all drivers on a given circuit
    returns the race results, fastest driver, fastest tire, and fastest lap time
    """
    drivers_df = pd.read_csv(drivers_csv)
    ratings_df = pd.read_csv(ratings_csv)

    results = []
    fastest_lap_time = float("inf")
    fastest_driver = None
    fastest_tire = None

    for _, row in drivers_df.iterrows():
        # find the matching rating row for this driver
        rating_row = ratings_df[ratings_df["Driver"] == row["Driver"]].iloc[0]

        # create driver object with all stats
        driver = Driver(
            name=row["Driver"],
            abbreviation=row["Abbreviation"],
            number=row["No"],
            team=row["Team"],
            country=row["Country"],
            podiums=row["Podiums"],
            points=row["Points"],
            grands_prix_entered=row["Grands Prix Entered"],
            world_championships=row["World Championships"],
            highest_race_finish=row["Highest Race Finish"],
            highest_grid_position=row["Highest Grid Position"],
            date_of_birth=row["Date of Birth"],
            place_of_birth=row["Place of Birth"],
            nationality=rating_row["Nationality"],
            age=rating_row["Age"],
            car_number=rating_row["Car Number"],
            rating=rating_row["RTG"],
            experience=rating_row["EXP"],
            racecraft=rating_row["RAC"],
            awareness=rating_row["AWA"],
            pace=rating_row["PAC"],
            contract_cost=rating_row["Contract Cost"],
            salary=rating_row["Salary"],
            buyout=rating_row["Buyout"]
        )

        # adjust lap time based on driver rating and circuit baseline
        adjusted_lap_time = circuit.baseline_lap_time / (1 + (driver.rating - 75) / 400)

        # create strategy object with soft tire as initial
        strategy = Strategy(
            driver.name,
            driver.experience,
            circuit.laps,
            circuit.lap_distance,
            Tire("soft")
        )

        # simulate laps and total race time
        lap_times = strategy.simulate(adjusted_lap_time)
        total_time = sum(lap_times)

        # check if this driver has the fastest lap
        driver_fastest = min(lap_times)
        if driver_fastest < fastest_lap_time:
            fastest_lap_time = driver_fastest
            fastest_driver = driver.name
            fastest_tire = strategy.current_tire.compound

        # store results including pit stop laps
        results.append((driver.name, total_time, lap_times, strategy.pit_laps))

    # sort drivers by total race time
    results.sort(key=lambda x: x[1])
    return results, fastest_driver, fastest_tire, fastest_lap_time