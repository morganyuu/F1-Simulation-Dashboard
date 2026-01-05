def compute_lap_time(
    base_lap_time,
    tire_performance,
    fuel_load_kg,
    fuel_penalty_per_kg,
    lap_number,
    fuel_burn_per_lap
):
    """
    computes the lap time based on tire performance and fuel load
    """

    # adjust lap time for tire performance (better tires give lower lap time)
    tire_time = base_lap_time / tire_performance

    # adjust lap time for fuel load (heavier car is slower)
    fuel_penalty = fuel_load_kg * fuel_penalty_per_kg

    lap_time = tire_time + fuel_penalty
    return lap_time