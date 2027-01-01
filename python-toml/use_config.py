"""Access settings from the config package."""

from config import tic_tac_toe as CFG

print(CFG["server"]["url"])
print(CFG["constant"]["board_size"])
print(CFG["user"]["player_o"])
print(CFG["user"]["player_x"]["color"])
