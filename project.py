import csv
import sys
from tabulate import tabulate

def main():
    filename = "leaguetable.csv"

    try:
        raw_data = load_league_data(filename)
        processed_table = process_projections(raw_data)
        winner = get_champion(processed_table)

        headers = ["Team", "Points", "Played", "GD", "Projected Pts"]
        print("\n--- Premier League 2025-2026 Title Race ---")
        print(tabulate(processed_table, headers=headers, tablefmt="grid"))

        print(f"\n🏆 Predicted Champion: {winner[0]} with {winner[4]} points!")

    except FileNotFoundError:
        sys.exit(f"Error: Could not find {filename}")
    except Exception as e:
        sys.exit(f"An error occurred: {e}")

def load_league_data(file_path):
    teams = []
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            teams.append([
                row['team'],
                int(row['points']),
                int(row['played']),
                int(row['goal_diff'])
            ])
    return teams

def process_projections(teams_list, total_games=38):
    updated_list = []
    for team in teams_list:
        name, pts, played, gd = team
        if played == 0: continue

        ppg = pts / played
        remaining_games = total_games - played
        projected_pts = pts + round(remaining_games * ppg)

        updated_list.append(team + [projected_pts])
    return updated_list

def get_champion(processed_list):
    sorted_teams = sorted(processed_list, key=lambda x: (x[4], x[3]), reverse=True)
    return sorted_teams[0]

if __name__ == "__main__":
    main()
