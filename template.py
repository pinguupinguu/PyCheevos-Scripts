from pycheevos.core.helpers import *  
from pycheevos.core.constants import *
from pycheevos.core.condition import Condition
from pycheevos.models.set import AchievementSet
from pycheevos.models.achievement import Achievement
from pathlib import Path

set = AchievementSet(game_id=0, title="Template")
platform = "MyPlatform"


# INSERT HERE

dolphinPath = Path("E:\\Dolphin-x64\\RACache\\Data")
pcsx2Path = Path("D:\\RA\\PCSX2")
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
 