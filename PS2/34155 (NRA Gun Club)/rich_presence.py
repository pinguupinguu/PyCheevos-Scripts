from pycheevos.models.rich_presence import *
from pycheevos.core.condition import *
from variables import *
from leaderboards import *

rp = RichPresence()
rp.add_format("Digit")
rp.add_lookup("Certification", {
    0x00: "Plinking Short",
    0x01: "Plinking Medium",
    0x02: "Plinking Long",
    0x03: "Plinking Shotgun",
    0x04: "Plinking Multi",
    0x05: "Bullseye Pistol Short",
    0x06: "Bullseye Pistol Medium",
    0x07: "Bullseye Pistol Long",
    0x08: "Bullseye Rifle Short",
    0x09: "Bullseye Rifle Medium",
    0x0A: "Bullseye Rifle Long",
    0x0B: "Practical Conventional Short",
    0x0C: "Practical Conventional Medium",
    0x0D: "Practical Conventional Long",
    0x0E: "Practical Tactical Short",
    0x0F: "Practical Tactical Medium",
    0x10: "Practical Tactical Long",
    0x11: "Trap Singles",
    0x12: "Trap Doubles",
    0x13: "Trap Championship",
    0x14: "Skeet Singles",
    0x15: "Skeet Doubles",
    0x16: "Skeet Championship"
})
rp.add_lookup("DartsNorm", {
    0x17: "Darts 301",
    0x18: "Darts 501",
    0x19: "Darts 701",
    0x1A: "Darts ATC",
    0x1B: "Darts Cricket",
    0x1C: "Darts Baseball",
    0x1E: "Darts TicTacToe"
    }
)
rp.add_display(
    [check_in_game, current_subevent == ChallengeSubEvent.SHOOTING_GALLERY],
    f"Playing a game in the Shooting Gallery | Score: @Digit({measured(points)}) | Time Left: @Seconds({measured(timer)})"
)
rp.add_display(
    [check_in_game, current_subevent == ChallengeSubEvent.PIGEON_TOSS],
    f"Playing a @Digit({measured(pigeontoss_selected_rounds)}) round Pigeon Toss Game | Attempting: @Digit({measured(pigeontoss_current_round)})/@Digit({measured(pigeontoss_selected_rounds)}) | Total Attempts: @Digit({measured(pigeontoss_attempt_count)})"
)
rp.add_display(
    [check_in_game, current_subevent == ChallengeSubEvent.BOWLING],
    f"Playing a game of Bowling | Frame: @Digit(A:1_{measured(current_frame)}) | Score: @Digit({measured(bowling_last_score)})"
)
rp.add_display(
    [check_in_game, current_subevent == 0x1D, game_state == GameState.ROUND_END],
    f"Viewing results in Darts: Golf"
)
rp.add_display(
    [check_in_game, current_subevent == 0x1D],
    f"Playing a game of Darts: Golf | Hole: @Digit({measured(current_frame)}) | Shot: @Digit({add_source(shots_taken * -1)}_{measured(value(4))})")
rp.add_display(
    [check_in_game, current_subevent > 0x16, current_subevent <= 0x1e],
    f"Playing a game of @DartsNorm({measured(current_subevent)}) | Shots: @Digit({measured(shots_taken)})"
)
rp.add_display(
    [check_in_game, current_subevent <= 0x16], 
    f"Getting certified in the @Certification({measured(current_subevent)}) event | Points: @Digit({measured(points)})" 
)
rp.add_display(
    ptr_game_manager != 0,
    "In the Main Menu"
)
rp.add_display(None, "Loading...")
pcsx2Path = Path("D:\\RA\\PCSX2\\RACache\\Data")
rp.save(game_id=34155, title="NRA Gun Club", path=pcsx2Path)
