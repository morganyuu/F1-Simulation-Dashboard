import pandas as pd


class Team:
    """
    represents a formula 1 constructor and stores static team information
    loaded from the teams csv file
    """
    def __init__(
        self,
        team,
        full_team_name,
        base,
        team_chief,
        technical_chief,
        chassis,
        power_unit,
        first_team_entry,
        world_championships,
        highest_race_finish,
        pole_positions,
        fastest_laps
    ):
        # short team identifier used throughout the project
        self.team = team

        # full official team name
        self.full_team_name = full_team_name

        # team headquarters location
        self.base = base

        # leadership and technical staff
        self.team_chief = team_chief
        self.technical_chief = technical_chief

        # car and engine information
        self.chassis = chassis
        self.power_unit = power_unit

        # historical performance data
        self.first_team_entry = first_team_entry
        self.world_championships = world_championships
        self.highest_race_finish = highest_race_finish
        self.pole_positions = pole_positions
        self.fastest_laps = fastest_laps


def load_teams(csv_path):
    """
    loads team data from the teams csv file and returns a dictionary
    of team objects keyed by the team short name
    """
    df = pd.read_csv(csv_path)
    teams = {}

    # iterate through each row and create a team object
    for _, row in df.iterrows():
        team = Team(
            team=row['Team'],
            full_team_name=row['Full Team Name'],
            base=row['Base'],
            team_chief=row['Team Chief'],
            technical_chief=row['Technical Chief'],
            chassis=row['Chassis'],
            power_unit=row['Power Unit'],
            first_team_entry=row['First Team Entry'],
            world_championships=row['World Championships'],
            highest_race_finish=row['Highest Race Finish'],
            pole_positions=row['Pole Positions'],
            fastest_laps=row['Fastest Laps']
        )

        # store the team using the short team name as key
        teams[row['Team']] = team

    # return all loaded teams
    return teams


if __name__ == '__main__':
    # manual test to verify team loading
    csv_path = '2023_teams.csv'
    teams = load_teams(csv_path)

    for team_name, team in teams.items():
        print(
            f'Team: {team_name} | '
            f'Base: {team.base} | '
            f'Chassis: {team.chassis} | '
            f'Power Unit: {team.power_unit}'
        )