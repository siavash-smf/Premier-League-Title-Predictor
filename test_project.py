from project import load_league_data, process_projections, get_champion
import pytest
import os

def test_process_projections():
    sample_data = [["Test FC", 20, 10, 5]]
    result = process_projections(sample_data)
    assert result[0][4] == 76

def test_get_champion_logic():
    data = [
        ["Team A", 50, 30, 10, 70],
        ["Team B", 55, 30, 15, 80]
    ]
    winner = get_champion(data)
    assert winner[0] == "Team B"

def test_get_champion_tie_breaker():
    data = [
        ["Arsenal", 60, 30, 25, 85],
        ["Man City", 60, 30, 30, 85]
    ]
    winner = get_champion(data)
    assert winner[0] == "Man City"

def test_load_league_data_integrity():
    if os.path.exists("leaguetable.csv"):
        data = load_league_data("leaguetable.csv")
        assert isinstance(data[0][1], int)
        assert isinstance(data[0][2], int)
