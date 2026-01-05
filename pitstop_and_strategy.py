from tires import Tire
import random


class PitStop:
    """
    represents a pit stop event that changes tires and
    applies a fixed time penalty to the lap
    """
    def __init__(self, lap, tire: Tire, duration=25.0):
        # lap on which the pit stop occurs
        self.lap = lap

        # new tire fitted during the stop
        self.tire = tire

        # time loss caused by the pit stop
        self.duration = duration

    def apply(self, lap_time):
        """
        applies the pit stop duration penalty to a lap time
        """
        return lap_time + self.duration


class Strategy:
    """
    distance-based deterministic race strategy with probabilistic
    pit stops influenced by tire wear and driver experience
    """
    def __init__(self, driver_name, experience, race_laps, lap_distance, initial_tire: Tire):
        # driver identifier used for logging and output
        self.driver_name = driver_name

        # experience rating used to influence pit stop decisions
        self.experience = experience

        # total number of laps in the race
        self.race_laps = race_laps

        # length of a single lap in kilometers
        self.lap_distance = lap_distance

        # tire currently fitted to the car
        self.current_tire = initial_tire

        # recorded lap times for the race
        self.lap_times = []

        # list of laps on which pit stops occurred
        self.pit_laps = []

    def choose_tire_for_distance(self, remaining_distance):
        """
        selects a tire compound that can reasonably survive
        the remaining race distance
        """
        for compound in ["soft", "medium", "hard"]:
            if remaining_distance <= Tire.TIRE_COMPOUNDS[compound]["durability_km"] * 0.85:
                return Tire(compound)

        # fallback to hard tires for very long remaining distances
        return Tire("hard")

    def simulate(self, base_lap_time):
        """
        simulates an entire race lap by lap, handling tire degradation,
        pit stop decisions, and lap time generation
        """
        for lap in range(1, self.race_laps + 1):
            # degrade the tire based on lap distance
            self.current_tire.degrade(self.lap_distance)
            wear_ratio = self.current_tire.wear / self.current_tire.max_wear

            # probabilistic pit stop model that activates past mid-life
            pit_prob = 0.0
            if wear_ratio >= 0.5:
                pit_prob = min(
                    0.7,
                    ((wear_ratio - 0.5) ** 1.5) * 1.2 + (self.experience - 50) / 300
                )

            # forced pit if tire is near the cliff or punctured
            force_pit = False
            if wear_ratio >= 0.95 or self.current_tire.punctured:
                force_pit = True
                if self.current_tire.punctured:
                    # apply a severe lap time penalty due to puncture
                    base_lap_time += 25.0
                    print(f"Puncture occurred on {self.driver_name}'s tire at lap {lap}!")

            # decide whether a pit stop happens on this lap
            if force_pit or random.random() < pit_prob:
                remaining_distance = (self.race_laps - lap) * self.lap_distance
                new_tire = self.choose_tire_for_distance(remaining_distance)
                lap_time = PitStop(lap, new_tire).apply(
                    base_lap_time / self.current_tire.performance()
                )
                self.current_tire = new_tire
                self.pit_laps.append(lap)
            else:
                lap_time = base_lap_time / self.current_tire.performance()

            # small randomness to avoid perfectly deterministic lap times
            lap_time *= random.uniform(0.997, 1.003)
            self.lap_times.append(lap_time)

        return self.lap_times