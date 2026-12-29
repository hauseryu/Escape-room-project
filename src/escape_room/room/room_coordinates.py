
from pathlib import Path
from src.escape_room.application.context_manager import ContextManager

IMAGE_DIR = ContextManager.get_image_path()
FLOOR_TEXTURE = IMAGE_DIR / "weathered_brown_planks1.jpg"
WALL_TEXTURE = IMAGE_DIR / "woodchip_texture.jpg"
DARK_WALL_TEXTURE = IMAGE_DIR / "dark-wall-texture.png"
PEBBLE_FLOOR_TEXTURE = IMAGE_DIR / "pebble_floor_texture.jpg"
SAND_STONE_TEXTURE = IMAGE_DIR / "sand_stone_texture.jpg"
STONE_PAVEMENT_TEXTURE = IMAGE_DIR / "stone_pavement_texture1.jpg"
STONE_PAVEMENT_TEXTURE2 = IMAGE_DIR / "stone_pavement_texture2.jpg"
STONE_WALL_TEXTURE = IMAGE_DIR / "stone_wall_texture.jpg"
BRICK_WALL = IMAGE_DIR / "brick_wall.jpg"
MARBLE_TEXTURE = IMAGE_DIR / "marble_texture.jpg"
MOSAIC_TEXTURE = IMAGE_DIR / "mosaic_texture.jpg"
WOOD_TEXTURE = IMAGE_DIR / "wood_texture.jpg"
LIFT_MARBLE_TEXTURE = IMAGE_DIR / "texture_lift_marble.jpg"
WOOD_PARQUET_TEXTURE = IMAGE_DIR / "Texture_Wood_parquet.jpg"
WALLPAPER_CLASSIC = IMAGE_DIR / "wallpaper_classic.jpg"

room_coord = {
    "normal_room": {
                    "vanishing_point": {"x": 4},
                    "coord": [
                    [("white",FLOOR_TEXTURE),
                     (0,0,0), # floor
                     (8,0,0), 
                     (8,0,4), 
                     (0,0,4)], 
                    ["white",
                     (0,3,0), # ceiling
                     (8,3,0), 
                     (8,3,4), 
                     (0,3,4)],                
                    ["white",
                     (0,0,0), # wall left
                     (0,3,0),
                     (0,3,4), 
                     (0,0,4)],               
                    ["white",
                     (8,0,0), # wall right
                     (8,3,0), 
                     (8,3,4), 
                     (8,0,4)],                 
                    ["white", # back wall
                     (0, 0, 4), 
                     (8, 0, 4), 
                     (8, 3, 4), 
                     (0, 3, 4)]
                     ]
                     },
    "hotel_doorway": {
                    "vanishing_point": {"x": 4},
                    "coord": [    # part 1: 1m in front
                    [("white",WOOD_PARQUET_TEXTURE), # #8B4513
                     (0,0,0), # floor
                     (8,0,0), 
                     (8,0,2), 
                     (0,0,2)],
                    [("white",WALLPAPER_CLASSIC),
                     (0,0,0), # wall left
                     (0,3,0), 
                     (0,3,2), 
                     (0,0,2)],
                    [("white",WALLPAPER_CLASSIC),
                     (8,0,0), # wall right
                     (8,3,0), 
                     (8,3,2), 
                     (8,0,2)],
                    ["white",
                     (0,3,0), # ceiling
                     (8,3,0), 
                     (8,3,2), 
                     (0,3,2)],
                    # part 2: wall left & right
                    [("white",WALLPAPER_CLASSIC),
                     (0,0,2), # wall left upfront
                     (2,0,2), 
                     (2,3,2), 
                     (0,3,2)],
                    [("white",WALLPAPER_CLASSIC),
                     (8,0,2), # wall right upfront
                     (6,0,2), 
                     (6,3,2), 
                     (8,3,2)],
                     # part 3: doorway
                     [("white",WOOD_PARQUET_TEXTURE), # #8B4513
                     (2,0,2), # floor
                     (6,0,2), 
                     (6,0,4), 
                     (2,0,4)],
                    [("white",WALLPAPER_CLASSIC),
                     (2,0,2), # wall left
                     (2,3,2), 
                     (2,3,4), 
                     (2,0,4)],
                    [("white",WALLPAPER_CLASSIC),
                     (6,0,2), # wall right
                     (6,3,2), 
                     (6,3,4), 
                     (6,0,4)],
                    ["white",
                     (2,3,2), # ceiling
                     (6,3,2), 
                     (6,3,4), 
                     (2,3,4)],
                    [("white",WALLPAPER_CLASSIC), # back wall
                     (2, 0, 4), 
                     (6, 0, 4), 
                     (6, 3, 4), 
                     (2, 3, 4)]                     
                    ]
                    },
    "square room": {
                    "vanishing_point": {"x": 4},
                    "coord": [
                    [("white", PEBBLE_FLOOR_TEXTURE), # floor
                    (2, 0, 0),
                    (6, 0, 0),
                    (6, 0, 4),
                    (2, 0, 4)],
                    [("white", DARK_WALL_TEXTURE), # ceiling
                    (2, 3, 0), # ceiling
                    (6, 3, 0),
                    (6, 3, 4),
                    (2, 3, 4)],
                    [("white", DARK_WALL_TEXTURE),
                    (2,0,0),
                    (2,3,0), # wall left
                    (2,3,4),
                    (2,0,4)],
                    [("white", DARK_WALL_TEXTURE),
                    (6,0,0), # wall right
                    (6,3,0),
                    (6,3,4),
                    (6,0,4)],
                    [("white", DARK_WALL_TEXTURE),
                    (2, 0, 4), # back wall
                    (6, 0, 4),
                    (6, 3, 4),
                    (2, 3, 4)]
                    ]
                    },
    "hotel_door": {    # part 1: 1m in front
                    "vanishing_point": {"x": 4},
                    "coord": [
                    [("white",STONE_PAVEMENT_TEXTURE2), # #8B4513
                     (0,0,0), # floor
                     (8,0,0), 
                     (8,0,2), 
                     (0,0,2)],
                    [("white",BRICK_WALL),
                     (0,0,0), # wall left
                     (0,3,0), 
                     (0,3,2), 
                     (0,0,2)],
                    [("white",BRICK_WALL),
                     (8,0,0), # wall right
                     (8,3,0), 
                     (8,3,2), 
                     (8,0,2)],
                    [("white",MARBLE_TEXTURE),
                     (0,3,0), # ceiling
                     (8,3,0), 
                     (8,3,2), 
                     (0,3,2)],
                    # part 2: wall left & right
                    [("white",MARBLE_TEXTURE),
                     (0,0,2), # wall left upfront
                     (2,0,2), 
                     (2,3,2), 
                     (0,3,2)],
                    [("white",MARBLE_TEXTURE),
                     (8,0,2), # wall right upfront
                     (6,0,2), 
                     (6,3,2), 
                     (8,3,2)],
                     # part 3: doorway
                     [("white",STONE_PAVEMENT_TEXTURE), # #8B4513
                     (2,0,2), # floor
                     (6,0,2), 
                     (6,0,4), 
                     (2,0,4)],
                    [("white",MARBLE_TEXTURE),
                     (2,0,2), # wall left
                     (2,3,2), 
                     (2,3,4), 
                     (2,0,4)],
                    [("white",MARBLE_TEXTURE),
                     (6,0,2), # wall right
                     (6,3,2), 
                     (6,3,4), 
                     (6,0,4)],
                    [("white",MARBLE_TEXTURE),
                     (2,3,2), # ceiling
                     (6,3,2), 
                     (6,3,4), 
                     (2,3,4)],
                    [("white",MARBLE_TEXTURE), # back wall
                     (2, 0, 4), 
                     (6, 0, 4), 
                     (6, 3, 4), 
                     (2, 3, 4)]                     
                    ],
                    },
    "lobby_room": {
                    "vanishing_point": {"x": 7.5},
                    "coord": [
                    [("white",MOSAIC_TEXTURE),
                     (0,0,0), # floor
                     (15,0,0), 
                     (15,0,10), 
                     (0,0,10)], 
                    [("white",WOOD_TEXTURE),
                     (0,8,0), # ceiling
                     (15,8,0), 
                     (15,8,10), 
                     (0,8,10)],                
                    [("white",MARBLE_TEXTURE),
                     (0,0,0), # wall left
                     (0,8,0),
                     (0,8,10), 
                     (0,0,10)],               
                    [("white",MARBLE_TEXTURE),
                     (15,0,0), # wall right
                     (15,8,0), 
                     (15,8,10), 
                     (15,0,10)],                 
                    [("white",MARBLE_TEXTURE), # back wall
                     (0, 0, 10), 
                     (15, 0, 10), 
                     (15, 8, 10), 
                     (0, 8, 10)]                     
                     ],
                    },
    "hotel_lift": {
                    "vanishing_point": {"x": 1}, #4
                    "coord": [

                    # Floor
                    [("white",LIFT_MARBLE_TEXTURE), (0, 0, 0), (2, 0, 0),
                    (2, 0, 2), (0, 0, 2)],

                    # Ceiling
                    [("white",LIFT_MARBLE_TEXTURE), (0, 3, 0), (2, 3, 0),
                    (2, 3, 2), (0, 3, 2)],

                    # Back wall
                    ["#38251B", (0, 0, 2), (2, 0, 2),
                    (2, 3, 2), (0, 3, 2)],

                    # Left wall
                    ["#D8D6D1", (0, 0, 0), (0, 0, 2),
                    (0, 3, 2), (0, 3, 0)],

                    # Right wall
                    ["#38251B", (2, 0, 0), (2, 0, 2),
                    (2, 3, 2), (2, 3, 0)],                    
                                ]
                     },
    "hotel_room": {
                    "vanishing_point": {"x": 2},
                    "coord": [
                    [("white",WOOD_PARQUET_TEXTURE), # #8B4513
                     (0,0,0), # floor 
                     (8,0,0), 
                     (8,0,2), 
                     (0,0,2)],
                    [("white",WALLPAPER_CLASSIC),
                     (0,0,0), # wall left (until 4 meters deep)
                     (0,3,0), 
                     (0,3,4), 
                     (0,0,4)],
                    [("white",WALLPAPER_CLASSIC),
                     (8,0,0), # wall right
                     (8,3,0), 
                     (8,3,2), 
                     (8,0,2)],
                    ["white",
                     (0,3,0), # ceiling
                     (8,3,0), 
                     (8,3,2), 
                     (0,3,2)],
                    # part 2: wall right
                    [("white",WALLPAPER_CLASSIC),
                     (8,0,2), # wall right upfront
                     (5,0,2), 
                     (5,3,2), 
                     (8,3,2)],
                     # part 3: back part of room
                     [("white",WOOD_PARQUET_TEXTURE), # #8B4513
                     (0,0,2), # floor
                     (5,0,2), 
                     (5,0,4), 
                     (0,0,4)],
                    [("white",WALLPAPER_CLASSIC),
                     (5,0,2), # wall right
                     (5,3,2), 
                     (5,3,4), 
                     (5,0,4)],
                    ["white",
                     (0,3,2), # ceiling
                     (5,3,2), 
                     (5,3,4), 
                     (0,3,4)],
                    [("white",WALLPAPER_CLASSIC), # back wall
                     (0, 0, 4), 
                     (5, 0, 4), 
                     (5, 3, 4), 
                     (0, 3, 4)]                     
                    ]
                     },                                    
    "secret_room": {
                    "vanishing_point": {"x": 3},
                    "coord": [
                    [("white",PEBBLE_FLOOR_TEXTURE), # #8B4513
                     (0,0,0), # floor 
                     (8,0,0), 
                     (8,0,2), 
                     (0,0,2)],
                    [("white",STONE_WALL_TEXTURE),
                     (0,0,0), # wall left (until 4 meters deep)
                     (0,3,0), 
                     (0,3,3), 
                     (0,0,3)],
                    [("white",STONE_WALL_TEXTURE),
                     (8,0,0), # wall right
                     (8,3,0), 
                     (8,3,2), 
                     (8,0,2)],
                    [("white",SAND_STONE_TEXTURE),
                     (0,3,0), # ceiling
                     (8,3,0), 
                     (8,3,2), 
                     (0,3,2)],
                    # part 2: wall right
                    [("white",STONE_WALL_TEXTURE),
                     (8,0,2), # wall right upfront
                     (5,0,2), 
                     (5,3,2), 
                     (8,3,2)],
                     # part 3: back part of room
                     [("white",PEBBLE_FLOOR_TEXTURE), # #8B4513
                     (0,0,2), # floor
                     (5,0,2), 
                     (5,0,3), 
                     (0,0,3)],
                    [("white",STONE_WALL_TEXTURE),
                     (5,0,2), # wall right
                     (5,3,2), 
                     (5,3,3), 
                     (5,0,3)],
                    [("white",SAND_STONE_TEXTURE),
                     (0,3,2), # ceiling
                     (5,3,2), 
                     (5,3,3), 
                     (0,3,3)],
                    [("white",STONE_WALL_TEXTURE), # back wall
                     (0, 0, 3), 
                     (5, 0, 3), 
                     (5, 3, 3), 
                     (0, 3, 3)]                     
                    ]
                     },                          
}
