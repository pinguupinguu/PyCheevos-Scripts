from pycheevos.core.helpers import * 
from pycheevos.core.constants import *
from pycheevos.core.condition import Condition
from pycheevos.models.set import AchievementSet
from pycheevos.models.achievement import Achievement
from pathlib import Path
from variables import *

set = AchievementSet(game_id=34155, title="NRA Gun Club")
platform = "PS2"

#Completion Flag Offset = ID * 0x20
sub_events = {
    0x00: {"Name": "Plinking Short", "ID": 0x00, "Points":5},
    0x01: {"Name": "Plinking Medium", "ID": 0x01, "Points":5},
    0x02: {"Name": "Plinking Long", "ID": 0x02, "Points":10},
    0x03: {"Name": "Plinking Shotgun", "ID": 0x03, "Points":10},
    0x04: {"Name": "Plinking Multi", "ID": 0x04, "Points":25},
    0x05: {"Name": "Bullseye Pistol Short", "ID": 0x05, "Points":5},
    0x06: {"Name": "Bullseye Pistol Medium", "ID": 0x06, "Points":10},
    0x07: {"Name": "Bullseye Pistol Long", "ID": 0x07, "Points":10},
    0x08: {"Name": "Bullseye Rifle Short", "ID": 0x08, "Points":5},
    0x09: {"Name": "Bullseye Rifle Medium", "ID": 0x09, "Points":5},
    0x0A: {"Name": "Bullseye Rifle Long", "ID": 0x0A, "Points":5},
    0x0B: {"Name": "Practical Conventional Short", "ID": 0x0B, "Points":5},
    0x0C: {"Name": "Practical Conventional Medium", "ID": 0x0C, "Points":10},
    0x0D: {"Name": "Practical Conventional Long", "ID": 0x0D, "Points":25},
    0x0E: {"Name": "Practical Tactical Short", "ID": 0x0E, "Points":5},
    0x0F: {"Name": "Practical Tactical Medium", "ID": 0x0F, "Points":10},
    0x10: {"Name": "Practical Tactical Long", "ID": 0x10, "Points":25},
    0x11: {"Name": "Trap Singles", "ID": 0x11, "Points":5},
    0x12: {"Name": "Trap Doubles", "ID": 0x12, "Points":10},
    0x13: {"Name": "Trap Championship", "ID": 0x13, "Points":25},
    0x14: {"Name": "Skeet Singles", "ID": 0x14, "Points":5},
    0x15: {"Name": "Skeet Doubles", "ID": 0x15, "Points":10},
    0x16: {"Name": "Skeet Championship", "ID": 0x16, "Points":25}
}

# Generate Certification Progression
for i in range(0x17):
    event = sub_events[i]
    ach = Achievement(
        event["Name"],
        "Obtain certification in the \"" + event["Name"] + "\" event.",
        event["Points"],
        type = AchievementType.PROGRESSION
    )
    logic = []
    print(event["Name"])
    logic.extend(
        [
            check_in_game,
            player_count == 1,
            game_state == GameState.RESULTS,
            current_subevent == i,
            ptr_certification_data >> byte(0x20 * i) > byte(0x20 * i).delta()
        ]
    )
    ach.add_core(logic)
    set.add_achievement(ach)    
    
    

gold_medal_data = {
    0:{"Name":"Plinking", "FlagOffset":0x4f8, "Points":10},
    1:{"Name":"Bullseye Pistol", "FlagOffset":0x68c, "Points":10},
    2:{"Name":"Bullseye Rifle", "FlagOffset":0x6a8,  "Points":10},
    3:{"Name":"Trap", "FlagOffset":0x6c4, "Points":10},
    4:{"Name":"Skeet", "FlagOffset":0x6e0, "Points":10},
    5:{"Name":"Practical Conventional", "FlagOffset":0x718, "Points":10},
    6:{"Name":"Practical Tactical", "FlagOffset":0x6fc, "Points":10}
}

for medal in gold_medal_data.values():
    rank_offset = medal["FlagOffset"] + (4 if medal["Name"] == "Plinking" else 8)
    rank_location = ptr_certification_data >> dword(rank_offset)
    medal_offset_delta = dword(rank_offset).delta()
    ach = Achievement(
        medal["Name"],
        "Achieve a gold medal for the \"" + medal["Name"] + "\" category!",
        points=medal["Points"]
    )
    print("Achieve a gold medal for the \"" + medal["Name"] + "\" category!")
    logic = []
    logic.extend (
        [
            check_in_game,
            player_count == 1,
            ptr_certification_data >> byte(medal["FlagOffset"]) == 1,
            rank_location != medal_offset_delta,
            rank_location == 3
        ]
    )
    ach.add_core(logic)
    set.add_achievement(ach)
dart_modes = {
    0x17: {"Name": "Darts 301", "ID": 0x17, "Points":5},
    0x18: {"Name": "Darts 501", "ID": 0x18, "Points":10},
    0x19: {"Name": "Darts 701", "ID": 0x19, "Points":25}
}
for game in dart_modes.values():
    ach = Achievement(
        game["Name"],
        "Complete a game of " + game["Name"],
        points=game["Points"]
    )
    logic = []
    logic.extend(
        [
            check_in_game,
            player_count == 1,
            current_subevent == game["ID"],
            points == 0,
            game_state.delta() == GameState.INIT_RESULTS,
            game_state == GameState.RESULTS,
        ]
    )
    ach.add_core(logic)
    set.add_achievement(ach)
ach = Achievement(
    "Rocking Around the Clock",
    "Complete a game of Darts: ATC",
    points=10
)
logic = []
logic.extend(
    [
        check_in_game,
        player_count == 1,
        current_subevent == ChallengeSubEvent.DARTS_ATC,
        game_state.delta() == GameState.INIT_RESULTS,
        game_state == GameState.RESULTS
    ]
)
ach.add_core(logic)
set.add_achievement(ach)
ach = Achievement(
    "Darts ATC No Misses",
    "Complete a game of Darts: ATC without zooming in and missing a single shot",
    points=10
)
logic = []
logic.extend(
    [
        pause_if(check_in_menu),
        pause_if(player_count != 1),
        and_next(shots_taken < dword(0xc).delta()),
        reset_next_if(points == points_delta),
        and_next(current_subevent == ChallengeSubEvent.DARTS_ATC),
        and_next(points.delta() == 0),
        (points == 1).with_hits(1),
        trigger(game_state.delta() == GameState.INIT_RESULTS),
        trigger(game_state == GameState.RESULTS),
        reset_if(points < points_delta),
        and_next(game_state == GameState.GUN_LOAD), #Without validating state first, logic resets challenge when intializing.
        reset_if(boolean_gun_zoom > dword(0x10).delta())
    ]
)
ach.add_core(logic)
ach.add_alt(
    [
        and_next(ptr_game_data.delta() != 0),
        reset_if(ptr_game_data == 0)
    ]
)
set.add_achievement(ach)
ach = Achievement(
    "Darts Golf Hole in Ones",
    "Score a perfect game by hitting 18 hole-in-ones in the \"Darts - Golf\" minigame",
    points=10
)
logic = []
logic.extend(
    [
        pause_if(check_in_menu),
        pause_if(player_count != 1),
        and_next(shots_taken == 0),
        sub_source(points),
        reset_if(current_frame != 1),
        and_next(current_subevent == ChallengeSubEvent.DARTS_GOLF),
        and_next(current_frame == 1),
        and_next(shots_taken.delta() == 0),
        (shots_taken == 3).with_hits(1),
        trigger(game_state.delta() == GameState.INIT_RESULTS),
        trigger(game_state == GameState.RESULTS)
    ]
)
set.add_achievement(ach.add_core(logic))
bowling_values = {
    0:{"Name":"125 Points", "Target":125, "Points":10},
    1:{"Name":"250 Points", "Target":250, "Points":25}
}
for framechallenge in bowling_values.values():
    ach = Achievement(
        framechallenge["Name"],
        f"Score {framechallenge["Target"]} points in the Bowling minigame",
        points=framechallenge["Points"]
    )
    logic = []
    logic.extend(
        [
            check_in_game,
            player_count == 1,
            current_subevent == ChallengeSubEvent.BOWLING,
            bowling_last_score.delta() < framechallenge["Target"],
            bowling_last_score >= framechallenge["Target"]
        ]
    )
    set.add_achievement(ach.add_core(logic))
ach = Achievement(
    "Clay Pigeon Clear",
    "Complete a game of \"Clay Pigeon Toss\" on a ten round attempt.",
    points=10
)
logic = []
logic.extend(
    [
        check_in_game,
        player_count == 1,
        current_subevent == ChallengeSubEvent.PIGEON_TOSS,
        pigeontoss_selected_rounds == 0x8,
        game_state.delta() == GameState.INIT_RESULTS,
        game_state == GameState.RESULTS
    ]
)
set.add_achievement(ach.add_core(logic))
ach = Achievement(
    "Clay Pigeon Pro",
    "On an eight clay pigeon attempt, complete a game of \"Clay Pigeon Toss\" without missing a single pigeon.",
    points=25,
    id=664436
)
logic = []
logic.extend(
    [
        pause_if(check_in_menu),
        pause_if(player_count != 1),
        pause_if(current_subevent != ChallengeSubEvent.PIGEON_TOSS),
        and_next(game_state != byte(0x4).delta()),
        reset_if(game_state == GameState.LOADING),
        and_next(game_state.delta() == GameState.GUN_LOAD),
        and_next(game_state == GameState.ROUND_NEXT_LOAD),
        sub_source(points),
        reset_next_if(pigeontoss_current_round != 0),
        and_next(game_state.delta() == GameState.SELECT_PIGEONS),
        and_next(game_state == GameState.MATCH_RULES),
        (pigeontoss_selected_rounds == 8).with_hits(1),
        trigger(game_state.delta() == GameState.INIT_RESULTS),
        trigger(game_state == GameState.RESULTS),
    ]
)
ach.add_core(logic)
logic = []
logic.extend(
    [
        and_next(ptr_game_data.delta() != 0),
        reset_if(check_in_menu)
    ]
)
ach.add_alt(logic)
set.add_achievement(ach)


gallery_values = {
    0:{"Name":"500 Points", "Target":500, "Points":5},
    1:{"Name":"1000 Points", "Target":1000, "Points":10}
}
for shooting in gallery_values.values():
    ach = Achievement(
        f"Shooting Gallery {shooting["Name"]}",
        f"Score {shooting["Target"]} points in the Shooting Gallery",
        points=shooting["Points"]
    )
    logic = []
    logic.extend(
        [
            check_in_game,
            player_count == 1,
            current_subevent == ChallengeSubEvent.SHOOTING_GALLERY,
            points.delta() < shooting["Target"],
            points >= shooting["Target"]
        ]
    )
    set.add_achievement(ach.add_core(logic))



dolphinPath = Path("E:\\Dolphin-x64\\RACache\\Data")
pcsx2Path = Path("D:\\RA\\PCSX2\\RACache\\Data")
laptopPath = Path("D:\\RetroAchievements\\RALibretro\\RACache\\Data")
pcPath = Path("D:\\Games\\Emulation\\RetroAchievements\\RALibretro\\RACache\\Data")

match platform:
    case "Wii":
        if dolphinPath.exists():
            set.save(dolphinPath)
    case "PS2":
        if pcsx2Path.exists():
            set.save(pcsx2Path)
    case default:
        if laptopPath.exists():
            set.save(laptopPath)
        elif pcPath.exists():
            set.save(pcPath)
        else:
            set.save()
 