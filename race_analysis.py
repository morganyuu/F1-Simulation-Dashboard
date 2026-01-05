import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

from circuit import load_circuits
from race import simulate_race
from drivers import load_drivers

# baseline lap times per city for unique identification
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

# load circuits from calendar csv
calendar_csv = "2023_calendar.csv"
circuits = load_circuits(calendar_csv, baseline_dict=None)  

# show available rounds
print(f"available rounds: {list(circuits.keys())}")

# prompt user to select a round
while True:
    try:
        round_number = int(input("enter the round number to simulate: "))
        if round_number not in circuits:
            print("invalid round number")
            continue
        break
    except ValueError:
        print("please enter a valid integer")

circuit = circuits[round_number]

# fix baseline lap time by matching city name
if circuit.baseline_lap_time is None:
    city = circuit.city
    if city in baseline_lap_times:
        circuit.baseline_lap_time = baseline_lap_times[city]

# fallback in case no baseline was found
if circuit.baseline_lap_time is None:
    print(f"warning: no baseline found for {circuit.city}, using fallback 100s")
    circuit.baseline_lap_time = 100.0

print(f"\nselected circuit: {circuit.gp_name}")
print(f"baseline lap time (adjusted): {circuit.baseline_lap_time:.3f} s\n")

# run the race simulation
drivers_csv = "2023_drivers.csv"
ratings_csv = "2023_rating.csv"

results, fastest_driver, fastest_tire, fastest_lap_time = simulate_race(
    drivers_csv,
    ratings_csv,
    circuit
)

# load drivers to get abbreviations
drivers_list = load_drivers(drivers_csv, ratings_csv)
driver_abbr_map = {d.name: d.abbreviation for d in drivers_list}

# plot driver lap times
plt.figure(figsize=(14, 7))

for driver_name, _, lap_times, _ in results:
    if not lap_times:
        continue  # skip drivers with no lap times
    line, = plt.plot(
        range(1, len(lap_times)+1),
        lap_times,
        linewidth=1.5,
        label=driver_name
    )
    line.set_path_effects([
        pe.Stroke(linewidth=3, foreground="black"),
        pe.Normal()
    ])

plt.title(f"Driver Lap Times – {circuit.gp_name}")
plt.xlabel("lap")
plt.ylabel("lap time (s)")
plt.grid(True)
plt.legend(fontsize=6, ncol=2)
plt.tight_layout()
plt.show()

# print final classification in a formatted table
print("Final Classification:\n")
name_width = max(len(d.name) for d in drivers_list) + 2
abbr_width = 4
time_width = 15
speed_width = 12
pit_width = 10

# table header
print(f"{'pos':>3} {'driver':<{name_width}} {'abbr':<{abbr_width}} {'time':<{time_width}} {'avg speed':>{speed_width}} {'pit stops':>{pit_width}}")
print("-" * (name_width + abbr_width + time_width + speed_width + pit_width + 15))

for pos, (driver_name, total_time, _, pit_laps) in enumerate(results, start=1):
    abbr = driver_abbr_map.get(driver_name, "n/a")
    hours = int(total_time // 3600)
    minutes = int((total_time % 3600) // 60)
    seconds = total_time % 60
    avg_speed = circuit.race_distance / (total_time / 3600)
    print(f"{pos:>3} {driver_name:<{name_width}} {abbr:<{abbr_width}} "
          f"{hours:02d}:{minutes:02d}:{seconds:06.3f} "
          f"{avg_speed:>{speed_width}.2f} {len(pit_laps):>{pit_width}}")

# print fastest lap info
fastest_minutes = int(fastest_lap_time // 60)
fastest_seconds = fastest_lap_time % 60

print(
    f"\nFastest lap: {fastest_driver} "
    f"({driver_abbr_map.get(fastest_driver, 'n/a')}) "
    f"on {fastest_tire} tire with "
    f"{fastest_minutes:02d}:{fastest_seconds:06.3f}"
)