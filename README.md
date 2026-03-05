# PREMIER LEAGUE 2025-2026 TITLE RACE PREDICTOR
#### Video Demo: <https://youtu.be/aAkeIgUChhc>
#### Description:

The **Premier League 2025-2026 Title Race Predictor** is a Python-based data analysis tool designed to forecast the final standings of the English Premier League. As a football enthusiast, I wanted to create a system that moves beyond current points and looks at the mathematical trajectory of each team based on their performance throughout the season.

This project uses the **Points Per Game (PPG)** model to estimate how many points a team will accumulate by the end of the 38-game season. It is particularly useful during the latter stages of the league (around weeks 28-30) when teams have played an unequal number of matches, making the current table somewhat misleading.



### Project Structure and Files

1.  **`project.py`**: This is the core of the application. It contains the main logic, including:
    * `load_league_data()`: Responsible for reading the `leaguetable.csv` file and converting raw string data into structured Python lists and integers.
    * `process_projections()`: The mathematical engine that calculates the PPG and projects the final points. It handles edge cases like ensuring no division by zero if a team has played zero games.
    * `get_champion()`: A logic function that sorts the teams. It implements a tie-breaker system where if two teams have the same projected points, the winner is determined by Goal Difference (GD), mirroring real-world Premier League rules.

2.  **`test_project.py`**: This file contains the test suite executed via `pytest`. It ensures that the mathematical formulas remain accurate even if the underlying data changes. It tests for PPG calculations, tie-breaker logic, and data integrity.

3.  **`leaguetable.csv`**: A comma-separated values file acting as our database. It stores the team names, current points, matches played, and goal differences for the 2025-2026 season.

4.  **`requirements.txt`**: Lists the external dependencies, specifically the `tabulate` library, which is used to render the final results in a clean, professional grid format in the terminal.

### Design Choices

During the development process, I made several key design decisions:

* **CSV over User Input**: I decided to use a CSV file for data input instead of manual `input()` prompts. This allows for bulk data processing and ensures that the standings can be updated easily by modifying a single text file without touching the source code.
* **The PPG Model**: I chose the Points Per Game model because it is a fair representation of a team's current form and strength. While more complex models exist (like xG or strength of schedule), PPG is the industry standard for quick season-end projections.
* **Tie-Breaking Logic**: In the `get_champion` function, I used a lambda sort key: `key=lambda x: (x[4], x[3])`. This ensures that Goal Difference is the secondary sorting factor, which is critical for an authentic football simulation.



### How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the main program: `python project.py`
3. Run tests: `pytest test_project.py`

This project marks the culmination of my journey in CS50P, demonstrating my ability to handle file I/O, implement complex sorting logic, and maintain high standards of software testing.
