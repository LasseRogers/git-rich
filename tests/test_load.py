import pandas as pd

from gitrich.lol.load import _upsert_series


def test_no_games_means_no_series():
    # A season's file holding only its header. The database is never reached, hence no connection.
    games = pd.DataFrame(columns=["game_id", "league", "played_at", "game_number",
                                  "blue_team_id", "red_team_id", "winner_side"])
    assert _upsert_series(None, games) == 0
