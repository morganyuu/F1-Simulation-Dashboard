import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from tires import Tire
from lap_time_model import compute_lap_time

# define colors for each tire compound
COMPOUND_COLORS = {
    'soft': 'red',
    'medium': 'yellow',
    'hard': 'white',
    'intermediate': 'green',
    'wet': 'blue'
}

# fuel and penalty constants
START_FUEL_KG = 110.0
FUEL_BURN_PER_LAP = 2.45
FUEL_PENALTY_PER_KG = 0.035
PUNCTURE_PENALTY = 25.0
COMPOUNDS = ['soft', 'medium', 'hard', 'intermediate', 'wet']

def simulate_stint(compound, circuit, base_lap_time):
    """
    simulates a stint for a given tire compound on a circuit
    returns lap times, the lap where plateau is reached, and if tire punctured
    """
    tire = Tire(compound)
    fuel = START_FUEL_KG
    lap_times = []
    plateau_reached = False
    plateau_lap = None

    for lap in range(1, circuit.laps + 1):
        # degrade tire based on lap distance
        tire.degrade(circuit.lap_distance)

        # check if tire has reached its cliff
        wear_ratio = tire.wear / tire.max_wear
        if wear_ratio >= 1.0 and not plateau_reached:
            plateau_reached = True
            plateau_lap = lap

        # calculate lap time based on tire status and fuel
        if tire.punctured:
            lap_time = base_lap_time + PUNCTURE_PENALTY + fuel * FUEL_PENALTY_PER_KG
            tire = Tire(compound)  # reset tire after puncture
        else:
            lap_time = compute_lap_time(
                base_lap_time=base_lap_time,
                tire_performance=tire.performance(),
                fuel_load_kg=fuel,
                fuel_burn_per_lap=FUEL_BURN_PER_LAP,
                lap_number=lap,
                fuel_penalty_per_kg=FUEL_PENALTY_PER_KG
            )

        lap_times.append(lap_time)
        fuel -= FUEL_BURN_PER_LAP

        # stop recording lap times after plateau or puncture to show cliff
        if plateau_reached or tire.punctured:
            break

    return lap_times, plateau_lap, tire.punctured

if __name__ == '__main__':
    from circuit import load_circuits
    calendar_csv = '2023_calendar.csv'
    circuits = load_circuits(calendar_csv)
    circuit = circuits[13]

    plt.figure(figsize=(12,6))
    for compound in COMPOUNDS:
        lap_times, plateau_lap, punctured = simulate_stint(compound, circuit, base_lap_time=circuit.base_lap_time)
        laps = range(1, len(lap_times)+1)
        line, = plt.plot(laps, lap_times, label=compound.capitalize(),
                         color=COMPOUND_COLORS[compound], linewidth=2)
        line.set_path_effects([pe.Stroke(linewidth=4, foreground='black'), pe.Normal()])

        # annotate plateau or puncture
        if plateau_lap:
            plt.scatter(plateau_lap, lap_times[-1], color='black', s=60, zorder=5)
            plt.text(plateau_lap, lap_times[-1]+0.5, f'Plateau', ha='center', color='black', fontsize=8)
        if punctured:
            plt.scatter(len(lap_times), lap_times[-1], color='red', s=60, zorder=5)
            plt.text(len(lap_times), lap_times[-1]+0.5, f'Puncture', ha='center', color='red', fontsize=8)

    plt.title(f'Lap Time Degradation – {circuit.gp_name}')
    plt.xlabel('Lap')
    plt.ylabel('Lap Time (s)')
    plt.xlim(1, circuit.laps)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()