import pandas as pd
from circuit import load_circuits
from race import simulate_race
from drivers import load_drivers

# baseline lap times per track for f1 2023
baseline_lap_times = {
    "Abu Dhabi": 91.343,
    "Australia": 84.247,
    "Austria": 70.363,
    "Azerbaijan": 108.539,
    "Bahrain": 98.696,
    "Belgium": 112.670,
    "Brazil": 76.110,
    "Canada": 78.205,
    "Great Britain": 94.789,
    "Hungary": 84.529,
    "Italy": 89.326,
    "Japan": 98.892,
    "Las Vegas": 100.265,
    "Mexico": 85.401,
    "Miami": 94.193,
    "Monaco": 79.433,
    "Netherlands": 77.529,
    "Qatar": 88.535,
    "Saudi Arabia": 96.501,
    "Singapore": 100.660,
    "Spain": 80.147,
    "United States": 103.046
}

# csv paths for calendar, drivers and ratings
calendar_csv = "2023_calendar.csv"
drivers_csv = "2023_drivers.csv"
ratings_csv = "2023_rating.csv"

# load circuits and drivers
circuits = load_circuits(calendar_csv, baseline_dict=baseline_lap_times)
drivers_list = load_drivers(drivers_csv, ratings_csv)
driver_abbr_map = {d.name: d.abbreviation for d in drivers_list}

# points system for f1 2023
points_system = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]

# initialize championship standings and podium counts
championship_standings = {d.name: 0 for d in drivers_list}
podiums = {d.name: {"1st": 0, "2nd": 0, "3rd": 0} for d in drivers_list}

constructor_standings = {d.team: 0 for d in drivers_list}
constructor_podiums = {d.team: {"1st": 0, "2nd": 0, "3rd": 0} for d in drivers_list}

# loop through each round of the championship
for round_number, circuit in circuits.items():
    # ensure baseline lap time is set
    if circuit.baseline_lap_time is None:
        for key, val in baseline_lap_times.items():
            if key.lower() in circuit.gp_name.lower() or key.lower() in circuit.city.lower():
                circuit.baseline_lap_time = val
                break
    if circuit.baseline_lap_time is None:
        circuit.baseline_lap_time = circuit.base_lap_time

    # run the race simulation for the round
    results, fastest_driver, fastest_tire, fastest_lap_time = simulate_race(
        drivers_csv,
        ratings_csv,
        circuit
    )

    # assign points and track podiums for drivers and constructors
    for pos, (driver_name, _, _, _) in enumerate(results):
        # add points to driver
        if pos < len(points_system):
            championship_standings[driver_name] += points_system[pos]

        # update driver podium counts
        if pos == 0:
            podiums[driver_name]["1st"] += 1
        elif pos == 1:
            podiums[driver_name]["2nd"] += 1
        elif pos == 2:
            podiums[driver_name]["3rd"] += 1

        # add points to constructor
        driver_team = next(d.team for d in drivers_list if d.name == driver_name)
        if pos < len(points_system):
            constructor_standings[driver_team] += points_system[pos]

        # update constructor podium counts
        if pos == 0:
            constructor_podiums[driver_team]["1st"] += 1
        elif pos == 1:
            constructor_podiums[driver_team]["2nd"] += 1
        elif pos == 2:
            constructor_podiums[driver_team]["3rd"] += 1

# print final driver championship standings in a formatted table
sorted_standings = sorted(championship_standings.items(), key=lambda x: x[1], reverse=True)
print("\n=== 2023 Drivers' Championship ===\n")
print(f"{'pos':>3}  {'driver':<25} {'abbr':<5} {'points':>6}  {'1st':>3}  {'2nd':>3}  {'3rd':>3}")
print("-" * 55)
for pos, (driver_name, points) in enumerate(sorted_standings, start=1):
    abbr = driver_abbr_map.get(driver_name, "n/a")
    p1 = podiums[driver_name]["1st"]
    p2 = podiums[driver_name]["2nd"]
    p3 = podiums[driver_name]["3rd"]
    print(f"{pos:>3}  {driver_name:<25} {abbr:<5} {points:>6}  {p1:>3}  {p2:>3}  {p3:>3}")

# print final constructor championship standings in a formatted table
sorted_constructors = sorted(constructor_standings.items(), key=lambda x: x[1], reverse=True)
print("\n=== 2023 Constructors' Championship ===\n")
print(f"{'pos':>3}  {'constructor':<25} {'points':>6}  {'1st':>4}  {'2nd':>3}  {'3rd':>3}")
print("-" * 55)
for pos, (team_name, points) in enumerate(sorted_constructors, start=1):
    wins = constructor_podiums[team_name]["1st"]
    second = constructor_podiums[team_name]["2nd"]
    third = constructor_podiums[team_name]["3rd"]
    print(f"{pos:>3}  {team_name:<25} {points:>6}  {wins:>4}  {second:>3}  {third:>3}")