import random


class Tire:
    """
    represents a tire compound and models wear, degradation,
    and performance changes over distance
    """

    # static definitions for each tire compound
    TIRE_COMPOUNDS = {
        "soft": {"pace_multiplier": 1.05, "durability_km": 140},
        "medium": {"pace_multiplier": 1.00, "durability_km": 190},
        "hard": {"pace_multiplier": 0.97, "durability_km": 260},
        "intermediate": {"pace_multiplier": 1.02, "durability_km": 160},
        "wet": {"pace_multiplier": 1.01, "durability_km": 140},
    }

    def __init__(self, compound):
        """
        initializes a tire with a given compound and sets
        initial wear and puncture state
        """
        if compound not in self.TIRE_COMPOUNDS:
            raise ValueError(f"Unknown tire compound: {compound}")

        # compound identifier
        self.compound = compound

        # pace modifier applied to lap time
        self.pace_multiplier = self.TIRE_COMPOUNDS[compound]["pace_multiplier"]

        # maximum distance the tire can handle before severe degradation
        self.max_wear = self.TIRE_COMPOUNDS[compound]["durability_km"]

        # accumulated wear in kilometers
        self.wear = 0.0

        # puncture flag used by race logic
        self.punctured = False

    def degrade(self, distance_km):
        """
        increases tire wear based on distance traveled and
        introduces a small puncture risk past the wear cliff
        """
        WEAR_SCALER = 0.8
        self.wear += distance_km * WEAR_SCALER
        wear_ratio = self.wear / self.max_wear

        # small chance of puncture after passing durability limit
        if wear_ratio > 1.05:
            puncture_chance = (wear_ratio - 1.05) * 0.1
            if random.random() < puncture_chance:
                self.punctured = True

    def performance(self):
        """
        returns a smooth, decreasing performance factor based on wear,
        with a sharp drop once the tire passes its durability limit
        """
        wear_ratio = self.wear / self.max_wear

        if wear_ratio < 1.0:
            # gradual performance loss before the cliff
            return self.pace_multiplier * (1 - (wear_ratio ** 1.8) * 0.5)
        else:
            # severe performance loss after the cliff
            return self.pace_multiplier * 0.5