# Filename: map_loader.py
# Description: Function to load map data (2D array of GIDs) from the Tiled .csv file.

import csv

# Assuming your CSV file is in the same directory as this script.
MAP_FILENAME = "STARTMAPNCR.csv"

def load_map_from_csv(filename=MAP_FILENAME):
    """Reads tile IDs (GIDs) from a CSV file and returns the map grid."""
    
    map_grid = []
    try:
        # Open the CSV file provided by the user
        with open(filename, newline='') as csvfile:
            reader = csv.reader(csvfile, delimiter=',')
            for row in reader:
                # Convert string IDs to integers, ignoring empty cells if any
                map_grid.append([int(tile_id) for tile_id in row if tile_id]) 
        
        print(f"Successfully loaded map data ({len(map_grid)} rows) from {filename}.")
        return map_grid
        
    except FileNotFoundError:
        print(f"FATAL ERROR: Map file '{filename}' not found. Check filename and folder.")
        # Returning a default grid to prevent a crash
        return [[0, 0], [0, 0]]
    except Exception as e:
        print(f"ERROR reading map CSV: {e}")
        return [[0, 0], [0, 0]]