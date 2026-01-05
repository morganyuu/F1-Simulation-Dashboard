# drivers.py
import pandas as pd

class Driver:
    """
    represents a formula 1 driver and stores static career data
    combined with rating attributes used in the simulation
    """
    def __init__(self, name, abbreviation, number, team, country, 
                 podiums, points, grands_prix_entered, world_championships,
                 highest_race_finish, highest_grid_position, date_of_birth,
                 place_of_birth, nationality, age, car_number, rating, experience,
                 racecraft, awareness, pace, contract_cost, salary, buyout):
        # basic driver identity and career statistics from the drivers csv
        self.name = name
        self.abbreviation = abbreviation
        self.number = number
        self.team = team
        self.country = country
        self.podiums = podiums
        self.points = points
        self.grands_prix_entered = grands_prix_entered
        self.world_championships = world_championships
        self.highest_race_finish = highest_race_finish
        self.highest_grid_position = highest_grid_position
        self.date_of_birth = date_of_birth
        self.place_of_birth = place_of_birth
        
        # performance and rating attributes from the ratings csv
        self.nationality = nationality
        self.age = age
        self.car_number = car_number
        self.rating = rating
        self.experience = experience
        self.racecraft = racecraft
        self.awareness = awareness
        self.pace = pace
        self.contract_cost = contract_cost
        self.salary = salary
        self.buyout = buyout


def load_drivers(drivers_csv, ratings_csv):
    """
    loads driver information from two csv files and merges them
    into a list of driver objects matched by driver name
    """
    drivers_df = pd.read_csv(drivers_csv)
    ratings_df = pd.read_csv(ratings_csv)
    
    all_drivers = []
    
    # iterate over each driver entry in the drivers csv
    for _, row in drivers_df.iterrows():
        # locate the corresponding rating row for the same driver
        rating_match = ratings_df[ratings_df['Driver'] == row['Driver']]
        if rating_match.empty:
            print(f"Warning: No rating found for driver {row['Driver']}")
            continue
        rating_row = rating_match.iloc[0]
        
        # create a driver object combining static data and rating data
        driver = Driver(
            name=row['Driver'],
            abbreviation=row['Abbreviation'],
            number=row['No'],
            team=row['Team'],
            country=row['Country'],
            podiums=row['Podiums'],
            points=row['Points'],
            grands_prix_entered=row['Grands Prix Entered'],
            world_championships=row['World Championships'],
            highest_race_finish=row['Highest Race Finish'],
            highest_grid_position=row['Highest Grid Position'],
            date_of_birth=row['Date of Birth'],
            place_of_birth=row['Place of Birth'],
            nationality=rating_row['Nationality'],
            age=rating_row['Age'],
            car_number=rating_row['Car Number'],
            rating=rating_row['RTG'],
            experience=rating_row['EXP'],
            racecraft=rating_row['RAC'],
            awareness=rating_row['AWA'],
            pace=rating_row['PAC'],
            contract_cost=rating_row['Contract Cost'],
            salary=rating_row['Salary'],
            buyout=rating_row['Buyout']
        )
        all_drivers.append(driver)
    
    # return the full list of loaded driver objects
    return all_drivers


# allow this file to be run directly for quick inspection or debugging
if __name__ == "__main__":
    drivers_csv = "2023_drivers.csv"
    ratings_csv = "2023_rating.csv"
    all_drivers = load_drivers(drivers_csv, ratings_csv)
    
    # print a summary line for each loaded driver
    for d in all_drivers:
        print(f"{d.name} ({d.abbreviation}, #{d.number}) | Team: {d.team} | Age: {d.age} | Rating: {d.rating} | Experience: {d.experience} | Racecraft: {d.racecraft} | Pace: {d.pace}")