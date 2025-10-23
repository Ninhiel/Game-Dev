# Filename: config.py
# Description: Defines all global constants, tile IDs (GIDs), and initial game states.

import pygame

# --- Game Constants ---
TILE_SIZE = 32
# NOTE: Adjusted screen size for a typical monitor display. 
# You may need to scroll or adjust TILE_SIZE if your map is very large.
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 640
FPS = 60

# --- Game States ---
MENU = 0
INTRODUCTION = 1
LUZON_MAP = 2
BATTLE = 3
VISAYAS_MAP = 4

CURRENT_STATE = MENU

# --- Character & Dialogue Placeholders ---
PLAYER_NAME = "Bayani"
PLAYER_COLOR = (50, 50, 180) # Blue
ENKANTRA_NAME = "Diwata"
ENKANTRA_COLOR = (255, 180, 50) # Gold
ENKANTRA_LEVEL = 1

# Filename: config.py (UPDATE THIS SECTION)

# --- Tiled Global IDs (GIDs) ---
# IMPORTANT: These IDs MUST exist in this file.
# The numbers are based on the tilesets found in your TMX file.
# We include many GIDs to ensure your map shows some color.

GID_BRICK_PAVEMENT_A = 1    # Pavement/Bricks (Starting GID of a tileset)
GID_BRICK_PAVEMENT_B = 3    # Pavement/Bricks (Starting GID of a tileset)
GID_BUILDING_A = 213        # Building Block 1
GID_BUILDING_B = 393        # Building Block 2
GID_BUILDING_C = 733        # Building Block 3
GID_ROAD = 111              # Road tile (Assumed GID based on TMX snippet)
GID_GRASS = 2601            # Grass/Deco tile (Starting GID of a tileset)

# Dictionary to hold the loaded tile images (Surfaces)
tile_images = {}