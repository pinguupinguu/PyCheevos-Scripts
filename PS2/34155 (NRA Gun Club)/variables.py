from pycheevos.core.helpers import *  
from pycheevos.core.constants import *
from pycheevos.core.condition import Condition
from enum import IntEnum

#Pointer Base Addresses
ptr_game_manager = dword(0x00599e98)
ptr_certification_data = dword(0x0060d6b0)
ptr_player_info = dword(0x005db240)

# Misc
ptr_game_data = ptr_game_manager >> dword(0x2c)
check_in_menu = ptr_game_data == 0
check_in_game = ptr_game_data != 0
game_state = ptr_game_data >> byte(0x4)
current_subevent = ptr_game_data >> byte(0x5)
player_count = ptr_player_info >> dword(0x4)
shots_taken = ptr_game_data >> dword(0xc)
points = ptr_game_data >> dword(0x164) >> dword(0x60)
points_delta = dword(0x60).delta()
ptr_gun_zoom = ptr_game_data >> dword(0x164) >> dword(0x08) >> dword(0x0c) >> dword(0x98) >> dword(0x10) >> dword(0x10)
boolean_gun_zoom =  ptr_gun_zoom >> dword(0x10)
darts_golf_last_shot = ptr_game_data >> dword(0x2c0)
current_frame = ptr_game_data >> dword(0x264)
bowling_last_score = ptr_game_data >> dword(0x1f0) >> dword(0x0) >> dword(0xe4)
ptr_pigeon_toss = ptr_game_data >> dword(0x1f4) >> dword(0x0)
pigeontoss_selected_rounds = ptr_pigeon_toss >> dword(0x0)
pigeontoss_current_round = ptr_pigeon_toss >> dword(0x8)
pigeontoss_attempt_count = ptr_pigeon_toss >> dword(0xc)
class GameState(IntEnum):
    LOADING = 0x00
    IN_GAME = 0x01
    BLACK_FADE = 0x02
    COURSE_PREVIEW = 0x03
    SETTLE_FADE = 0x04
    MATCH_RULES = 0x05
    MATCH_START = 0x06
    UI_LOAD = 0x07
    GUN_LOAD = 0x08
    ROUND_END = 0x09
    ROUND_NEXT_LOAD = 0x0a
    ROUND_FADE = 0x0b
    INIT_RESULTS = 0x0c
    RESULTS = 0x0d
    UPDATE_MEDAL = 0x0f
    PASS_SHOT = 0x1b
    SELECT_PIGEONS = 0x1f

class ChallengeSubEvent(IntEnum):
    DARTS_ATC = 0x1A
    DARTS_GOLF = 0x1D
    BOWLING = 0x1F
    PIGEON_TOSS = 0x20
    SHOOTING_GALLERY = 0x21
    

'''
   
    0x1A: {"Name": "Darts ATC", "ID": 0x1A},
    0x1B: {"Name": "Darts Cricket", "ID": 0x1B},
    0x1C: {"Name": "Darts Baseball", "ID": 0x1C},
    0x1D: {"Name": "Darts Golf", "ID": 0x1D},
    0x1E: {"Name": "Darts TicTacToe", "ID": 0x1E},
    0x1F: {"Name": "Bowling", "ID": 0x1F},
    0x20: {"Name": "Clay Pigeon Toss", "ID": 0x20},
    0x21: {"Name": "Shooting Gallery", "ID": 0x21}
'''