import pandas as pd

def compute_baseline_laptimes(results_csv, multiplier=1.05):
    """
    compute baseline lap time per track based on the fastest lap of each race
    multiplier > 1 slightly slows the time for a realistic race pace
    returns a dictionary with track names as keys and baseline lap time in seconds as values
    """
    df = pd.read_csv(results_csv)

    baseline_dict = {}
    grouped = df.groupby('Track')

    for track, group in grouped:
        # select only the rows where the driver set the fastest lap
        fastest_rows = group[group['Set Fastest Lap'] == 'Yes']
        if fastest_rows.empty:
            continue

        # function to convert a lap time string to seconds
        def lap_time_to_seconds(lap_str):
            if ':' not in str(lap_str):
                return float(lap_str)
            minutes, seconds = lap_str.split(':')
            return int(minutes) * 60 + float(seconds)

        lap_seconds = fastest_rows['Fastest Lap Time'].apply(lap_time_to_seconds)
        avg_lap = lap_seconds.mean() * multiplier
        baseline_dict[track] = avg_lap

    return baseline_dict


if __name__ == "__main__":
    results_csv = "2023_results.csv"
    baseline_times = compute_baseline_laptimes(results_csv)

    # print baseline lap times for verification
    print("baseline lap times per track:")
    for track, lap_time in baseline_times.items():
        print(f"{track}: {lap_time:.3f} s")