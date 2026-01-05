import pandas as pd
import matplotlib.pyplot as plt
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

# csv paths for calendar, drivers, and ratings
calendar_csv = "2023_calendar.csv"
drivers_csv = "2023_drivers.csv"
ratings_csv = "2023_rating.csv"

# load circuits and drivers
circuits = load_circuits(calendar_csv, baseline_dict=baseline_lap_times)
drivers_list = load_drivers(drivers_csv, ratings_csv)

# f1 2023 points system
points_system = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]

# initialize championship tracking
# start everyone at 0 before round 1
championship_progress = {d.name: [0] for d in drivers_list}
constructor_progress = {d.team: [0] for d in drivers_list}

driver_points = {d.name: 0 for d in drivers_list}
constructor_points = {d.team: 0 for d in drivers_list}

# loop through each round in the championship
for round_number, circuit in circuits.items():
    # ensure baseline lap time is set
    if circuit.baseline_lap_time is None:
        for key, val in baseline_lap_times.items():
            if key.lower() in circuit.gp_name.lower() or key.lower() in circuit.city.lower():
                circuit.baseline_lap_time = val
                break

    if circuit.baseline_lap_time is None:
        circuit.baseline_lap_time = circuit.base_lap_time

    # simulate the race for this round
    results, _, _, _ = simulate_race(drivers_csv, ratings_csv, circuit)

    # assign points
    for pos, (driver_name, _, _, _) in enumerate(results):
        if pos < len(points_system):
            pts = points_system[pos]
            driver_points[driver_name] += pts

            driver_team = next(d.team for d in drivers_list if d.name == driver_name)
            constructor_points[driver_team] += pts

    # store cumulative points AFTER this round
    for driver_name in championship_progress:
        championship_progress[driver_name].append(driver_points[driver_name])

    for team_name in constructor_progress:
        constructor_progress[team_name].append(constructor_points[team_name])

# rounds axis (includes round 0)
rounds = list(range(len(next(iter(championship_progress.values())))))

# plot drivers championship progress
plt.figure(figsize=(14, 7))
for driver_name, points_history in championship_progress.items():
    plt.plot(rounds, points_history, label=driver_name)

plt.title("Drivers' Championship Progress – 2023")
plt.xlabel("Round")
plt.ylabel("Points")
plt.xticks(rounds)
plt.grid(True)
plt.legend(fontsize=6, ncol=2)
plt.tight_layout()
plt.show()

# plot constructors championship progress
plt.figure(figsize=(14, 7))
for team_name, points_history in constructor_progress.items():
    plt.plot(rounds, points_history, label=team_name)

plt.title("Constructors' Championship Progress – 2023")
plt.xlabel("Round")
plt.ylabel("Points")
plt.xticks(rounds)
plt.grid(True)
plt.legend(fontsize=8)
plt.tight_layout()
plt.show()