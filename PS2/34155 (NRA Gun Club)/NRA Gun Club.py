from pycheevos.core.helpers import * 
from pycheevos.core.constants import *
from pycheevos.core.condition import Condition
from pycheevos.models.set import AchievementSet
from pycheevos.models.achievement import Achievement
from pathlib import Path
from variables import *
from leaderboards import *
set = AchievementSet(game_id=34155, title="NRA Gun Club")
platform = "PS2"
#Completion Flag Offset = ID * 0x20
sub_events = {
    0x00: {"Title":"Home on the Short Range", "Name": "Plinking Short", "ID": 0x00, "Points":5, "AchID":664403},
    0x01: {"Title":"People Ought to be Armed and Disciplined", "Name": "Plinking Medium", "ID": 0x01, "Points":5, "AchID":664404},
    0x02: {"Title":"I Prefer Dangerous Freedom", "Name": "Plinking Long", "ID": 0x02, "Points":10, "AchID":664405},
    0x03: {"Title":"The Great Object is, That Every Man be Armed", "Name": "Plinking Shotgun", "ID": 0x03, "Points":10, "AchID":664406},
    0x04: {"Title":"Today, We Need a Nation of Minute Men", "Name": "Plinking Multi", "ID": 0x04, "Points":25, "AchID":664407},
    0x05: {"Title":"The Pistol is the Soul of a Soldier", "Name": "Bullseye Pistol Short", "ID": 0x05, "Points":5, "AchID":664408},
    0x06: {"Title":"The Best Defense is a Good Offense", "Name": "Bullseye Pistol Medium", "ID": 0x06, "Points":10, "AchID":664409},
    0x07: {"Title":"I'm Violent to Defend Myself", "Name": "Bullseye Pistol Long", "ID": 0x07, "Points":10, "AchID":664410},
    0x08: {"Title":"One Cannot Resist Aggression Without Equal Force", "Name": "Bullseye Rifle Short", "ID": 0x08, "Points":5, "AchID":664411},
    0x09: {"Title":"Liberty Is Our Legacy", "Name": "Bullseye Rifle Medium", "ID": 0x09, "Points":5, "AchID":664412},
    0x0A: {"Title":"Respect Every Round", "Name": "Bullseye Rifle Long", "ID": 0x0A, "Points":5, "AchID":664413},
    0x0B: {"Title":"The Spirit of 1776 Lives On", "Name": "Practical Conventional Short", "ID": 0x0B, "Points":5, "AchID":664414},
    0x0C: {"Title":"Training Builds Confidence", "Name": "Practical Conventional Medium", "ID": 0x0C, "Points":10, "AchID":664415},
    0x0D: {"Title":"Steel and Stripes", "Name": "Practical Conventional Long", "ID": 0x0D, "Points":25, "AchID":664416},
    0x0E: {"Title":"Precision Meets Patriotism", "Name": "Practical Tactical Short", "ID": 0x0E, "Points":5, "AchID":664417},
    0x0F: {"Title":"Patriot Pride", "Name": "Practical Tactical Medium", "ID": 0x0F, "Points":10, "AchID":664418},
    0x10: {"Title":"Liberty Prevails", "Name": "Practical Tactical Long", "ID": 0x10, "Points":25, "AchID":664419},
    0x11: {"Title":"Shooting is More Than Just Eye-Hand Coordination", "Name": "Trap Singles", "ID": 0x11, "Points":5, "AchID":664670},
    0x12: {"Title":"The Way I Shot, Gives Me Happiness", "Name": "Trap Doubles", "ID": 0x12, "Points":10, "AchID":664671},
    0x13: {"Title":"Big Shots Are Little Shots Who Keep Shooting", "Name": "Trap Championship", "ID": 0x13, "Points":25, "AchID":664672},
    0x14: {"Title":"Pull!", "Name": "Skeet Singles", "ID": 0x14, "Points":5, "AchID":664673},
    0x15: {"Title":"Pull! Pull!", "Name": "Skeet Doubles", "ID": 0x15, "Points":10, "AchID":664674},
    0x16: {"Title":"Pulling Outta Competition", "Name": "Skeet Championship", "ID": 0x16, "Points":25, "AchID":664675}
}
# Generate Certification Progression
for i in range(0x17):
    event = sub_events[i]
    ach = Achievement(
        event["Title"],
        "Obtain certification in the \"" + event["Name"] + "\" event.",
        event["Points"],
        type = AchievementType.PROGRESSION,
        id=event["AchID"]
        
    )
    logic = []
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
    0:{"Title":"Champion of Plinking", "Name":"Plinking", "FlagOffset":0x4f8, "Points":10, "AchID":664420, "Badge":"759063"},
    1:{"Title":"One-Handed Success", "Name":"Bullseye Pistol", "FlagOffset":0x68c, "Points":10, "AchID":664421, "Badge":"759064"},
    2:{"Title":"Scoped In", "Name":"Bullseye Rifle", "FlagOffset":0x6a8,  "Points":10, "AchID":664422, "Badge":"759065"},
    3:{"Title":"Master of the House", "Name":"Trap", "FlagOffset":0x6c4, "Points":10, "AchID":664423, "Badge":"759066"},
    4:{"Title":"Double House Cleaner", "Name":"Skeet", "FlagOffset":0x6e0, "Points":10, "AchID":664424, "Badge":"759067"},
    5:{"Title":"A Convenient Medal Reward", "Name":"Practical Conventional", "FlagOffset":0x718, "Points":10, "AchID":664425, "Badge":"759068"},
    6:{"Title":"Realistic", "Name":"Practical Tactical", "FlagOffset":0x6fc, "Points":10, "AchID":664426, "Badge":"759069"}
}

for medal in gold_medal_data.values():
    rank_offset = medal["FlagOffset"] + (4 if medal["Name"] == "Plinking" else 8)
    rank_location = ptr_certification_data >> dword(rank_offset)
    medal_offset_delta = dword(rank_offset).delta()
    ach = Achievement(
        medal["Title"],
        "Achieve a gold medal for the \"" + medal["Name"] + "\" category!",
        points=medal["Points"],
        id=medal["AchID"],
        badge=medal["Badge"]
    )
    logic = []
    logic.extend (
        [
            save_check,
            player_count == 1,
            ptr_certification_data >> byte(medal["FlagOffset"]) == 1,
            rank_location != medal_offset_delta,
            rank_location == 3
        ]
    )
    ach.add_core(logic)
    set.add_achievement(ach)
dart_modes = {
    0x17: {"Title":"A Gun a Day Keeps the Doctor Away", "Name": "\"Darts 301\"", "ID": 0x17, "Points":5, "AchID":664427},
    0x18: {"Title":"Shooting Your Shot", "Name": "\"Darts 501\"", "ID": 0x18, "Points":10, "AchID":664428},
    0x19: {"Title":"Leonard Gates' Final Challenge", "Name": "\"Darts 701\"", "ID": 0x19, "Points":25, "AchID":664429}
}
for game in dart_modes.values():
    ach = Achievement(
        game["Title"],
        "Complete a game of " + game["Name"],
        points=game["Points"],
        id=game["AchID"]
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
    "Complete a game of \"Darts: ATC\"",
    points=10,
    id=664430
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
    "Hickory, Dickory Dock, the Bullet Ran Up the Clock",
    "Complete a game of Darts: ATC without zooming in and missing a single shot",
    points=10,
    id=664431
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
    "Tiger Woods' New Course",
    "Score a perfect game by hitting 18 hole-in-ones in the \"Darts - Golf\" minigame",
    points=10,
    id=664432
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
    0:{"Name":"PBA Tour's All New Course", "Target":125, "Points":10, "AchID":664433},
    1:{"Name":"Belmonte's Bowling Bonanza", "Target":250, "Points":25, "AchID":664434}
}
for framechallenge in bowling_values.values():
    ach = Achievement(
        framechallenge["Name"],
        f"Score {framechallenge["Target"]} or more points in the Bowling minigame",
        points=framechallenge["Points"],
        id=framechallenge["AchID"]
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
    "Ten Times a Charm",
    "Complete a game of \"Clay Pigeon Toss\" on a ten round attempt.",
    points=10,
    id=664435
)
logic = []
logic.extend(
    [
        check_in_game,
        player_count == 1,
        current_subevent == ChallengeSubEvent.PIGEON_TOSS,
        pigeontoss_selected_rounds == 0xa,
        game_state.delta() == GameState.INIT_RESULTS,
        game_state == GameState.RESULTS
    ]
)
set.add_achievement(ach.add_core(logic))
ach = Achievement(
    "Clay Pigeon Pro",
    "On an eight clay pigeon attempt, complete a game of \"Clay Pigeon Toss\" without missing a single pigeon.",
    points=25,
    id=664436,
    badge="759079"
)
logic = []
logic.extend(
    [
        pause_if(check_in_menu),
        pause_if(player_count != 1),
        pause_if(current_subevent != ChallengeSubEvent.PIGEON_TOSS),
        and_next(ptr_pigeon_toss_root != dword(0x1f4).delta()),
        reset_if(ptr_pigeon_toss_root == 0),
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
    0:{"Title":"Finally, An Appropriate Source of Minigame Play!", "Amount":"500", "Target":500, "Points":5, "AchID":664437},
    1:{"Title":"Carnival Practice!", "Amount":"1,000", "Target":1000, "Points":10, "AchID":664438}
}
for shooting in gallery_values.values():
    ach = Achievement(
        shooting["Title"],
        f"Score {shooting["Amount"]} or more points in the Shooting Gallery",
        points=shooting["Points"],
        id=shooting["AchID"]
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
set.add_leaderboard(get_leaderboards())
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