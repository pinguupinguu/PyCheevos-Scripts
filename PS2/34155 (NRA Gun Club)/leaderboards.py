from pycheevos.core.condition import *
from variables import *
from pycheevos.models.leaderboard import Leaderboard
from pycheevos.core.constants import LeaderboardFormat
from pathlib import Path
def get_leaderboards():
    lb = Leaderboard(
        "Shooting Gallery Pro",
        "Highest score before time runs out",
        id=0,
        format=LeaderboardFormat.SCORE,
        lower_is_better=False
    )
    lb.set_start(
        [
            check_in_game,
            current_subevent == ChallengeSubEvent.SHOOTING_GALLERY,
            game_state.delta() == GameState.UI_LOAD,
            game_state == GameState.GUN_LOAD
        ]
    )
    logic = []   
    lb.set_cancel(
        [
            or_next(check_in_menu),
            game_state == GameState.LOADING 
        ]
    )
    lb.set_submit(
        [
            check_in_game,
            current_subevent == ChallengeSubEvent.SHOOTING_GALLERY,
            game_state.delta() == GameState.GUN_LOAD,
            game_state == GameState.ROUND_END
        ]
    )
    lb.set_value(measured(points))
    return lb