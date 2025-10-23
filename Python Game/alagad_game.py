# Filename: alagad_game.py
# Description: COMPLETE SINGLE FILE for ALAGAD: Rise of the Forgotten.
# Includes Pygame setup, all constants, map loading, dialogue, and player movement.

import pygame
import sys
import csv # Needed for reading the map CSV

# --- Constants & Initialization ---
TILE_SIZE = 32
SCREEN_WIDTH = 800  
SCREEN_HEIGHT = 640 
FPS = 60
MAP_FILENAME = "STARTMAPNCR.csv"

# --- Game States ---
MENU = 0
INTRODUCTION = 1
LUZON_MAP = 2
BATTLE = 3
VISAYAS_MAP = 4

CURRENT_STATE = MENU

# --- Character & Dialogue Placeholders ---
PLAYER_NAME = "Bayani"
PLAYER_COLOR = (50, 50, 180) # Blue (Fallback color)
ENKANTRA_NAME = "Diwata"
ENKANTRA_COLOR = (255, 180, 50) # Gold
ENKANTRA_LEVEL = 1

# --- Global Player Variables ---
PLAYER_X = SCREEN_WIDTH // 2
PLAYER_Y = SCREEN_HEIGHT // 2
PLAYER_SPEED = 4
player_sprite = None # The actual loaded image
tile_images = {}     # Dictionary to hold tile surfaces
MAP_DATA = []        # The 2D array of tile GIDs

# --- Tiled Global IDs (GIDs) ---
# NOTE: These numbers MUST correspond to the non-zero tile IDs in your STARTMAPNCR.csv
GID_BRICK_PAVEMENT_A = 1    
GID_BRICK_PAVEMENT_B = 3    
GID_BUILDING_A = 213        
GID_BUILDING_B = 393        
GID_BUILDING_C = 733        
GID_ROAD = 111              
GID_GRASS = 2601            

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("ALAGAD: Rise of the Forgotten")
clock = pygame.time.Clock()

# Fonts and UI
FONT_LG = pygame.font.Font(None, 48)
FONT_MD = pygame.font.Font(None, 36)
FONT_SM = pygame.font.Font(None, 24)

# ----------------------------------------------------------------------
# Asset Loading Functions
# ----------------------------------------------------------------------
def load_player_assets():
    """Loads and scales the player character sprite."""
    global player_sprite
    try:
        # NEW: Assuming the sprite is next to alagad_game.py
        image_path = 'Bob_idle_16x16.png' 
        
        player_sprite = pygame.image.load(image_path).convert_alpha()
        # # ... rest of the function ...
        # # Scale up the 16x16 sprite to better fit the 32x32 tiles
        player_sprite = pygame.transform.scale(player_sprite, (TILE_SIZE, TILE_SIZE))
        print(f"Loaded player sprite: {image_path}")
    except pygame.error as e:
        print(f"Error loading player sprite: {e}. Player will be represented by a circle.")


def load_tiles():
    """Loads tile images (currently colored surfaces for demonstration using GIDs)."""
    
    # Define a color for every GID defined above
    colors = {
        GID_BRICK_PAVEMENT_A: (150, 150, 150),  # Light Gray
        GID_BRICK_PAVEMENT_B: (120, 120, 120),  # Medium Gray
        GID_BUILDING_A: (180, 50, 50),          # Red
        GID_BUILDING_B: (100, 100, 50),         # Yellow-Brown
        GID_BUILDING_C: (50, 50, 100),          # Dark Blue
        GID_ROAD: (70, 70, 90),                 # Dark Gray (Road)
        GID_GRASS: (100, 200, 100),             # Green (Grass)
        0: (0, 0, 0), # GID 0 is the empty tile (Black)
    }
    
    for tile_id, color in colors.items():
        surf = pygame.Surface((TILE_SIZE, TILE_SIZE))
        surf.fill(color)
        tile_images[tile_id] = surf


def load_map_from_csv(filename=MAP_FILENAME):
    """Reads tile IDs (GIDs) from a CSV file and populates the global MAP_DATA."""
    global MAP_DATA
    try:
        with open(filename, newline='') as csvfile:
            reader = csv.reader(csvfile, delimiter=',')
            for row in reader:
                MAP_DATA.append([int(tile_id) for tile_id in row if tile_id]) 
        print(f"Successfully loaded map data ({len(MAP_DATA)} rows) from {filename}.")
    except FileNotFoundError:
        print(f"FATAL ERROR: Map file '{filename}' not found.")
        # Create a small default map to prevent crash
        MAP_DATA = [[0, 0], [0, 0]]
    except Exception as e:
        print(f"ERROR reading map CSV: {e}")
        MAP_DATA = [[0, 0], [0, 0]]

# Load all assets and map data when the script starts
load_tiles()
load_map_from_csv()
load_player_assets()

# ----------------------------------------------------------------------
# Game Functions (Drawing and Dialogue)
# ----------------------------------------------------------------------

def draw_map(surface, game_map):
    """Draws the map tiles based on the loaded GID array."""
    for row_index, row in enumerate(game_map):
        for col_index, tile_id in enumerate(row):
            # Culling (only draw what fits on screen)
            if row_index * TILE_SIZE >= SCREEN_HEIGHT or \
               col_index * TILE_SIZE >= SCREEN_WIDTH:
                continue

            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE
            
            tile_image = tile_images.get(tile_id)
            if tile_image:
                surface.blit(tile_image, (x, y))

def draw_dialogue_box(surface, speaker, text_line):
    """Draws a basic dialogue box at the bottom of the screen."""
    box_height = 100
    box_rect = pygame.Rect(50, SCREEN_HEIGHT - box_height - 20, SCREEN_WIDTH - 100, box_height)
    pygame.draw.rect(surface, (0, 0, 0), box_rect)
    pygame.draw.rect(surface, (255, 255, 255), box_rect, 3)
    
    speaker_color = PLAYER_COLOR if speaker == PLAYER_NAME else ENKANTRA_COLOR
    speaker_surface = FONT_MD.render(speaker + ":", True, speaker_color)
    surface.blit(speaker_surface, (box_rect.left + 15, box_rect.top + 10))
    
    text_surface = FONT_MD.render(text_line, True, (255, 255, 255))
    surface.blit(text_surface, (box_rect.left + 15, box_rect.top + 50))


# --- Dialogue Script for Introduction ---
intro_script = [
    (PLAYER_NAME, "I need to find the ancient power of the Alagad."),
    (PLAYER_NAME, "This Luzon city, with its contrasts, is where we start our adventure."),
    (ENKANTRA_NAME, "Mabuhay, Bayani. I am here to guide you."),
    (ENKANTRA_NAME, f"My current power level is only {ENKANTRA_LEVEL}. We must seek foods and power-ups."),
    (PLAYER_NAME, "Understood. The boss awaits us in the NCR parking lot."),
    (ENKANTRA_NAME, "Let's prepare! Press [SPACE] to start exploring the map."),
]
dialogue_index = 0

# --- State Logic and Drawing Functions (continued) ---

def update_game_state(current_state, event):
    """Handles logic specific to the current game state and player movement."""
    global CURRENT_STATE, dialogue_index, PLAYER_X, PLAYER_Y
    
    if current_state == MENU:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            CURRENT_STATE = INTRODUCTION
            
    elif current_state == INTRODUCTION:
        if event.type == pygame.KEYDOWN and (event.key == pygame.K_SPACE or event.key == pygame.K_RETURN):
            dialogue_index += 1
            if dialogue_index >= len(intro_script):
                CURRENT_STATE = LUZON_MAP

    elif current_state == LUZON_MAP:
        # Handle continuous movement based on keys currently held down
        keys = pygame.key.get_pressed()
        
        new_x = PLAYER_X
        new_y = PLAYER_Y
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            new_x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            new_x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            new_y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            new_y += PLAYER_SPEED
            
        # Boundary Checking
        player_width = player_sprite.get_width() if player_sprite else TILE_SIZE
        player_height = player_sprite.get_height() if player_sprite else TILE_SIZE
        
        new_x = max(0, min(new_x, SCREEN_WIDTH - player_width))
        new_y = max(0, min(new_y, SCREEN_HEIGHT - player_height))
        
        PLAYER_X = new_x
        PLAYER_Y = new_y
    
    return CURRENT_STATE

def draw_game_state(surface, current_state):
    """Draws content specific to the current game state."""
    
    if current_state == MENU:
        surface.fill((20, 20, 40)) 
        title = FONT_LG.render("ALAGAD: Rise of the Forgotten", True, (255, 255, 255))
        prompt = FONT_MD.render("Press ENTER to Start", True, (180, 180, 180))
        surface.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 200))
        surface.blit(prompt, (SCREEN_WIDTH//2 - prompt.get_width()//2, 300))
        
    elif current_state == INTRODUCTION:
        draw_map(surface, MAP_DATA)
        if dialogue_index < len(intro_script):
            speaker, line = intro_script[dialogue_index]
            draw_dialogue_box(surface, speaker, line)

    elif current_state == LUZON_MAP:
        draw_map(surface, MAP_DATA)
        
        # Player Drawing: Draw the loaded sprite
        if player_sprite:
            surface.blit(player_sprite, (PLAYER_X, PLAYER_Y))
        else:
             # Fallback
             pygame.draw.circle(surface, PLAYER_COLOR, (PLAYER_X + 16, PLAYER_Y + 16), 16)
        
        # UI Placeholder
        pygame.draw.rect(surface, (255, 255, 0), (10, 10, 200, 40), 0)
        ui_text = FONT_SM.render(f"ENKANTRA LVL: {ENKANTRA_LEVEL} | LUZON", True, (0, 0, 0))
        surface.blit(ui_text, (15, 20))


# ----------------------------------------------------------------------
# Main Game Loop
# ----------------------------------------------------------------------

def main():
    running = True
    
    while running:
        # --- 1. Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # The update_game_state handles all game logic and movement
            update_game_state(CURRENT_STATE, event)

        # --- 2. Drawing (Render) ---
        screen.fill((0, 0, 0)) 
        draw_game_state(screen, CURRENT_STATE)
        
        # Update the full display
        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()