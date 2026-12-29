
from escape_room.objects import letter_data

# the module defines layout and objects for each room

# initial room (start room for game)
start_room = {  
        "room_name": "start_room",
        "room_coordinates": "square room",
        "room": (2,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [[(6, 0, 2.8), "black", "right", "black_door", True, 
                  True, True, "riddle_key_room","door1"],   # door1: player door, can be opened, always open
                 [(3.5, 0, 4), "white", "front", "white_door", True, 
                  True, True, "mystery_room","door2"], 
                 [(2, 0, 1.5), "red", "left", "red_door", True, 
                  True, True, "living_room_221b","door3"], 
                ], 
        "picture": [
                    {"coord":(3.65,2.95,4.0),"image": "harry-potter-logo.jpg", "is_riddle": False, 
                     "unique_id": "picture1", "pic_move_coord": (971,495)},   
                    {"coord":(2,2.95,1.65),"image": "sherlock_logo.png", "is_riddle": False, 
                     "unique_id": "picture1", "pic_move_coord": (642,343),"direction": "left"},   
                    {"coord":(6,2.95,2.65),"image": "ghost_logo.png", "is_riddle": False, 
                     "unique_id": "picture3", "pic_move_coord": (1257,379),"direction": "right"}                              
                ],
}


# from initial room -> left door 
mystery_room = {  
        "room_name": "mystery_room",
        "room_coordinates": "normal_room",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [[(8, 0, 2.8), "black", "right", "black_door", True, 
                  True, True, "start_room","door1"],   # door1: player door, can be opened
                 [(3.2, 0, 4), "white", "front", "white_door", True, 
                  True, True, "doorway","door2"],   # door2: player door, can be opened
                ],                
        "light": [[(3.89, 3, 1.92),"light1"] # light1
                ],
        "table": [[(4.75, 0.67, 2.75),"table1"] # table 1 7.55
                ],
        "chair": [ [(1.50,0,1.35),"right","chair1"] #  
                ],
        "wardrobe": [[(5.9, 0, 4),"right","wardrobe1"]  # wardrobe 1
                ],
}

# from mystery room -> front door 
doorway = {  
        "room_name": "doorway",
        "room_coordinates": "hotel_doorway",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [[(3.2, 0, 4), "white", "front", "white_door", True, 
                  True, True, "doorway","door1"],   # door1: player door, can be opened
                ],                 
}

# from mystery room -> front door 
living_room_221b = {  
        "room_name": "living_room_221b",
        "room_coordinates": "normal_room",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "role": ["sherlock","watson"],
        "door": [[(8, 0, 2), "brown", "right", "red_door", True, True, True, "start_room","door1"],
                 [(0, 0, 1), "green", "left", "green_door", True, True, False, # door2: player door, can be opened
                  "","door2","postman_appears"], # door2: no next_room, trigger action sequence 
                [(6.5, 0, 4), "brown", "front", "brown_door", True, True, False, "","door4"],
                [(8, 0, 3.8), "black", "right", "black_door", True, True, True, "hotel_entrance","door3"],
                ],                         
        "table": [[(8, 0, 4),"table1"]
                ],
        "chair": [[(4.00,0,2.00),"front","chair1"] 
                ],
        "key": [{"coord": (0.5,1.25,5.0),"unique_id": "key1",
                 "check_action_draw": "check_safe_open","allow_transfer": True}, 
                {"coord": (4, 0.6, 3.90),"unique_id": "key2",
                 "check_action_draw": "check_metal_cassette_open","allow_transfer": True}
                ],
        "picture": [{"coord":(1.35, 2.35, 3.985),"image": "riddle_not_readable.png", "is_riddle": True, 
                     "direction": "front","unique_id": "picture1", "needed_inventory": "magnifier", "is_clickable": True}, 
                    {"coord":(8, 2, 2),"image": "room_bell.png", "is_riddle": False,  # (door bell to call for Mrs. Hudson)
                     "direction": "right","unique_id": "picture2", "pic_move_coord": (1450,550), "draw_frame": False,
                     "check_activation": "check_room_bell_activation", "is_clickable": True,
                     "action_sequence": "call_mrs_hudson"}               
                ],
        "safe": [[(1.0, 1.0, 4.0),"key1", "picture1", "safe1"] # safe 1, contains key1, unique name is safe1, associated picture is picture 1
                ],
        "letter":[[(3.7, 0.6, 2.3),"letter1",letter_data.letter_to_holmes, # letter text
                   letter_data.choices_letter_to_holmes,
                   "check_client_not_yet_in_room","check_client_not_yet_in_room"], # check action (if not fulfilled, letter is not shown)
                  [(1.2, 1.0, 1.0),"letter2",letter_data.letter_from_moriarty,None,"check_postman_in_room"],
                ],
        "clock":[[(5, 0.42, 4.00)]
                ],
        "revolver":[{"coord": (-1,0, 3.1), "unique_id": "revolver1","role": "watson", "allow_transfer": False} # revolver only available for role watson
                ],
        "bench": [[(1, 0.4, 1.8),"left","bench1",("x",1)] # movement vector: in x direction move 1 meter
                ],
        "fireplace":[[(2.8, 0, 4), "fireplace1", "metal_cassette1", "mrs_hudson_disappears"]
                ],
        "water_glass":[{"coord": (4.5,1.1,2.4), "unique_id": "water_glass1", "check_action": "check_mrs_hudson_in_room"},
                ],
        "window":[[(0, 1, 1.8)]
                ],
        "poker":[{"coord": (1.8, 0, 3.5), "unique_id": "poker1"}
                ],
        "metal_cassette":[[(3.78, 0.37, 3.50), "metal_cassette1", "diamond1", "key2", "check_secret_compartment_opened"]
                ],
        "diamond": [{"coord": (1.07, 0.34, 3.50), "unique_id": "diamond1","check_action_draw": "check_metal_cassette_open"}
                ]
}

# from start_room -> riddle key room 
riddle_key_room = {  
        "room_name": "riddle_key_room",
        "room_coordinates": "normal_room",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [[(3.2, 0, 4), "brown", "front", "red_door", False, True, False,"","door1"], # door1: not player door, can be opened
                 [(0, 0, 1.5), "green", "left", "green_door", True, True, True,"start_room","door2"], # door2: player door, can be opened, next_room = mystery_room
                 [(8, 0, 3.1), "blue", "right", "blue_door", False, False, False, "","door3"]   # door3: not player door, cannot be opened
                ],               
        "light": [[(3.88, 3, 1.92),"light1"] # light1 => global identifier for the light
                ],
        "table": [[(7.55, 0.67, 3.75),"table1",("z",-1)] # movement vector in z-direction
                ],
        "chair": [ [(5.00,0,2.35),"right","chair1",("x",-1)] # movement vector in x-direction
                ],
        "key": [{"coord": (5.3,1.25,5.0),"unique_id": "key1", "allow_transfer": True} # key 1 => key1 is a global identifier of the key!
                ],
        "picture": [{"coord":(6.05, 2.35, 3.985),"image": "riddle_not_readable.png", "is_riddle": True, 
                     "direction": "front","unique_id": "picture1", "is_clickable": True},
                ],
        "bookshelf": [[(0, 0, 4)]  # bookshelf 1
                ],
        "safe": [[(5.0, 1.0, 4.0),"key1", "picture1", "safe1"] # safe 1, contains key1, unique name is safe1, associated picture is picture 1
                ],  
}


# from mystery room -> front door 
hotel_entrance = {  
        "room_name": "hotel_entrance",
        "room_coordinates": "hotel_door",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [[(0, 0, 0.7), "brown", "left", "red_door", True, True, True, "living_room_221b","door1"],
                ],                         
        "hotel_door": [[(3.2, 0, 4),"hotel_door1","hotel_lobby","front","check_hotel_door_activation"],  # -> next room
                ], 
        "picture": [
                    {"coord":(0.5,1,2),"image": "hotel_logo.png", "is_riddle": False,  
                     "direction": "front","unique_id": "picture1", "pic_move_coord": (400,400), 
                     "pic_resize": (190,90), # original size: 380,180
                     "draw_frame": False},
                    {"coord":(0.5,1,2),"image": "potted_plant.png", "is_riddle": False,  
                     "direction": "front","unique_id": "picture2", "pic_move_coord": (370,540), 
                     "pic_resize": (300,450), # original size: 430, 645
                     "draw_frame": False},               
                    {"coord":(0.5,1,2),"image": "potted_plant.png", "is_riddle": False,  
                     "direction": "front","unique_id": "picture3", "pic_move_coord": (1350,540), 
                     "pic_resize": (300,450), # original size: 430, 645
                     "is_clickable": True, "movement_vector":("x",100), "draw_frame": False,
                     "trigger_object_draw": ("coin","coin1")}               
                ],
        "coin": [{"coord": (2.2,0,5.5),"unique_id": "coin1", 
                  "check_action_draw": "check_plant_moved"}, 
                ],                
        "action_sequence": [ "hotel_portier_appears"
                ]
}

hotel_lobby = {  
        "room_name": "hotel_lobby",
        "room_coordinates": "lobby_room",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)     
        "pillar": [[(1, 0, 8),"pillar1","left"], [(1, 0, 2),"pillar2","left"], [(13, 0, 8),"pillar3","right"], [(13, 0, 2),"pillar4","right"],
                ],
        "reception_desk": [[(2.5, 0, 9),"reception_desk1"],
                ],
        "carpet": [["#91261f", (2.5, 0, 8),(2.5, 0, 6.5),(9.5, 0, 6.5),(9.5, 0, 8),"carpet1"],["#91261f", (6.5, 0, 0),(8.5, 0, 0),(8.5, 0, 8),(6.5, 0, 8),"carpet2"],
                   ["#91261f", (0, 0, 4),(6.5, 0, 4),(6.5, 0, 5.5),(0, 0, 5.5),"carpet3"], ["#91261f", (8.5, 0, 3.2),(15, 0, 3.2),(15, 0, 5.2),(8.5, 0, 5.2),"carpet4"],
                ],
        "chandelier": [[(6, 8, 6),"chandelier1"],
                ],        
        "key_shelf": [[(2.5, 1.5, 10.0),"key_shelf1","key3"],
                ],
        "key": [{"coord": (0.5,1.25,5.0),"unique_id": "key3",
                 "check_action_draw": "check_key_shelf_open","allow_transfer": True,"change_size":(30,40)}
                ],
        "picture": [{"coord":(2, 1.1, 9),"image": "desk_bell.png", "is_riddle": False,  # (desk bell to call for hotel receptionist)
                     "direction": "right","unique_id": "picture1", "pic_move_coord": (1040,625), "draw_frame": False,
                     "is_clickable": True,"pic_resize": (35,41),
                     "action_sequence": "call_hotel_receptionist"},
                    {"coord":(0.5,1,2),"image": "grand_piano.png", "is_riddle": False,  
                     "direction": "front","unique_id": "piano1", "pic_move_coord": (1150,570),
                     "pic_resize": (400, 267),
                     "draw_frame": False},
                    {"coord":(0.5,1,2),"image": "lounge_set.png", "is_riddle": False,  
                    "direction": "front","unique_id": "piano1", "pic_move_coord": (280,750),
                    "pic_resize": (400, 267),
                    "draw_frame": False},
                ],
        "lift_door": [[(0, 0, 4),"lift_door1",4,"hotel_lift","check_lift_door_activation"],
                ],
        "hotel_door": [[(13.8, 0, 4.2),"hotel_door1","hotel_entrance","right",None], 
                ], 
}

hotel_lift = {  
        "room_name": "hotel_lift",
        "room_coordinates": "hotel_lift",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)     
        "lift": [[(0.02, 0.10, 0.30),"lift1",
                  0,"hotel_lobby",
                  1,"hotel_floor1",
                  2,"hotel_floor2",
                  3,"hotel_floor3",
                  4,"hotel_floor4",
                  5,"hotel_floor5"],
                ],
        "picture": [{"coord":(0.5,1,2),"image": "Lift_lamp.png", "is_riddle": False,  
                     "direction": "front","unique_id": "picture1", "pic_move_coord": (960,290), 
                     "pic_resize": (135,202), # original size: 270,404
                     "draw_frame": False},
                    {"coord":(0.5,1,2),"image": "lift_control_element.png", "is_riddle": False,  
                     "direction": "front","unique_id": "picture2", "pic_move_coord": (523,440), 
                     "pic_resize": (110,346), # original size: 155,346
                     "draw_frame": False},     
                    {"coord":(0.5,1,2),"image": "floor_indicator.png", "is_riddle": False,  
                     "direction": "front","unique_id": "picture3", "pic_move_coord": (673,260), 
                     "pic_resize": (145,130), # original size: 186,168
                     "draw_frame": False},                                         
                   ],
        "action_sequence": [ "lift_boy_appears"
                ]                   
}

# doorway to hotel floor 1
hotel_floor1 = {  
        "room_name": "hotel_floor1",
        "room_coordinates": "hotel_doorway",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [
                 [(2, 0, 2.2), "brown", "left", "door1", 
                  True, True, False, "hotel_room","door_10",None,"check_hotel_room"], # door1: player door, can be opened
                 [(3.8, 0, 4), "brown", "front", "door2", True, True, False, "hotel_room","door_11",None,"check_hotel_room"],
                 [(6.3, 0, 2), "brown", "front", "door3", True, True, False, "hotel_room","door_12",None,"check_hotel_room"],
                 [(8, 0, 1.5), "brown", "right", "door4", True, True, False, "hotel_room","door_13",None,"check_hotel_room"],
                ],      
        "lift_door": [[(0, 0, 0.2),"lift_door1",1,"hotel_lift",None,1], # 1 => set lift floor to 1 (hotel floor 1) when lift door is opened
                ],       
        "chandelier": [[(3.5, 3, 1.5),"chandelier1"],
                ],                   
        "picture": [
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_10_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (2,2.45,2.15), 
                  "pic_resize": (88,104), # original size: 353, 198 -> 211,250
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_11.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (3.7,2.6,4), 
                  "pic_resize": (113,60), # original size: 347, 186
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_12.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (6.2,2.6,2), 
                  "pic_resize": (190,102), # original size: 347, 186
                  "draw_frame": False},    
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_13_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (8,3,1.6), 
                  "pic_resize": (308,205), # original size: 308, 205
                  "draw_frame": False},       
                 {"coord":(0.3,3,2),"image": "painting_young_woman.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (0.3,2.4,2), 
                  "pic_resize": (228,284), # original size
                  "draw_frame": False},       
                ]
}

# hotel_doorway to hotel floor 2
hotel_floor2 = {  
        "room_name": "hotel_floor2",    
        "room_coordinates": "hotel_doorway",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [
                 [(2, 0, 2.2), "brown", "left", "door1", 
                  True, True, False, "hotel_room","door_20",None,"check_hotel_room"], # door1: player door, can be opened
                 [(3.8, 0, 4), "brown", "front", "door2", True, True, False, "hotel_room","door_21",None,"check_hotel_room"],
                 [(6.3, 0, 2), "brown", "front", "door3", True, True, False, "hotel_room","door_22",None,"check_hotel_room"],
                 [(8, 0, 1.5), "brown", "right", "door4", True, True, False, "hotel_room","door_23",None,"check_hotel_room"],
                ],      
        "lift_door": [[(0, 0, 0.2),"lift_door1",2,"hotel_lift",None,2], # 2 => set lift floor to 2 (hotel floor 2) when lift door is opened                          
                ],    
        "chandelier": [[(3.5, 3, 1.5),"chandelier1"],
                ],                   
        "picture": [
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_20_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (2,2.45,2.15), 
                  "pic_resize": (88,104), # original size: 353, 198 -> 211,250
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_21.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (3.7,2.6,4), 
                  "pic_resize": (113,60), # original size: 347, 186
                  "draw_frame": False},      
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_22.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (6.2,2.6,2), 
                  "pic_resize": (190,102), # original size: 347, 186
                  "draw_frame": False},    
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_23_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (8,3,1.6), 
                  "pic_resize": (308,205), # original size: 308, 205
                  "draw_frame": False},        
                 {"coord":(0.3,3,2),"image": "painting_rich_man.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (0.3,2.4,2), 
                  "pic_resize": (229,269), # original size
                  "draw_frame": False},       
                ]            
}

# doorway to hotel floor 3
hotel_floor3 = {  
        "room_name": "hotel_floor3",    
        "room_coordinates": "hotel_doorway",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [
                 [(2, 0, 2.2), "brown", "left", "door1", 
                  True, True, False, "hotel_room","door_30",None,"check_hotel_room"], # door1: player door, can be opened
                 [(3.8, 0, 4), "brown", "front", "door2", True, True, False, "hotel_room","door_31",None,"check_hotel_room"],
                 [(6.3, 0, 2), "brown", "front", "door3", True, True, False, "hotel_room","door_32",None,"check_hotel_room"],
                 [(8, 0, 1.5), "brown", "right", "door4", True, True, False, "hotel_room","door_33",None,"check_hotel_room"],
                ],      
        "lift_door": [[(0, 0, 0.2),"lift_door1",3,"hotel_lift",None,3], # 3 => set lift floor to 3 (hotel floor 3) when lift door is opened                          
                ],   
        "chandelier": [[(3.5, 3, 1.5),"chandelier1"],
                ],                   
        "picture": [
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_30_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (2,2.45,2.15), 
                  "pic_resize": (88,104), # original size: 353, 198 -> 211,250
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_31.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (3.7,2.6,4), 
                  "pic_resize": (113,60), # original size: 347, 186
                  "draw_frame": False},              
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_32.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (6.2,2.6,2), 
                  "pic_resize": (190,102), # original size: 347, 186
                  "draw_frame": False},      
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_33_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (8,3,1.6), 
                  "pic_resize": (308,205), # original size: 308, 205
                  "draw_frame": False},      
                 {"coord":(0.3,3,2),"image": "painting_mona_lisa.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (0.3,2.4,2), 
                  "pic_resize": (230,303), # original size
                  "draw_frame": False},                                                      
                ]               
}

# doorway to hotel floor 4
hotel_floor4 = {  
        "room_name": "hotel_floor4",    
        "room_coordinates": "hotel_doorway",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [
                 [(2, 0, 2.2), "brown", "left", "door1", 
                  True, True, False, "hotel_room","door_40",None,"check_hotel_room"], # door1: player door, can be opened
                 [(3.8, 0, 4), "brown", "front", "door2", True, True, False, "hotel_room","door_41",None,"check_hotel_room"],
                 [(6.3, 0, 2), "brown", "front", "door3", True, True, False, "hotel_room","door_42",None,"check_hotel_room"],
                 [(8, 0, 1.5), "brown", "right", "door4", True, True, False, "hotel_room","door_43",None,"check_hotel_room"],
                ],      
        "lift_door": [[(0, 0, 0.2),"lift_door1",4,"hotel_lift",None,4], # 4 => set lift floor to 4 (hotel floor 4) when lift door is opened                        
                ],       
        "chandelier": [[(3.5, 3, 1.5),"chandelier1"],
                ],                   
        "picture": [
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_40_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (2,2.45,2.15), 
                  "pic_resize": (88,104), # original size: 353, 198 -> 211,250
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_41.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (3.7,2.6,4), 
                  "pic_resize": (113,60), # original size: 347, 186
                  "draw_frame": False},        
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_42.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (6.2,2.6,2), 
                  "pic_resize": (190,102), # original size: 347, 186
                  "draw_frame": False},      
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_43_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (8,3,1.6), 
                  "pic_resize": (308,205), # original size: 308, 205
                  "draw_frame": False},      
                 {"coord":(0.3,3,2),"image": "painting_woman_pearl_earring.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (0.3,2.4,2), 
                  "pic_resize": (185,210), # original size
                  "draw_frame": False},                                                  
                ]              
}

# doorway to hotel floor 5      
hotel_floor5 = {  
        "room_name": "hotel_floor5",    
        "room_coordinates": "hotel_doorway",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [
                 [(2, 0, 2.2), "brown", "left", "door1", 
                  True, True, False, "hotel_room","door_50",None,"check_hotel_room"], # door1: player door, can be opened
                 [(3.8, 0, 4), "brown", "front", "door2", True, True, False, "hotel_room","door_51",None,"check_hotel_room"],
                 [(6.3, 0, 2), "brown", "front", "door3", True, True, False, "hotel_room","door_52",None,"check_hotel_room"],
                 [(8, 0, 1.5), "brown", "right", "door4", True, True, False, "hotel_room","door_53",None,"check_hotel_room"],
                ],      
        "lift_door": [[(0, 0, 0.2),"lift_door1",5,"hotel_lift",None,5], # 5 => set lift floor to 5 (hotel floor 5) when lift door is opened                          
                ],       
        "chandelier": [[(3.5, 3, 1.5),"chandelier1"],
                ],
        "picture": [
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_50_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (2,2.45,2.15), 
                  "pic_resize": (88,104), # original size: 353, 198 -> 211,250
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_51.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (3.7,2.6,4), 
                  "pic_resize": (113,60), # original size: 347, 186
                  "draw_frame": False},         
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_52.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (6.2,2.6,2), 
                  "pic_resize": (190,102), # original size: 347, 186
                  "draw_frame": False},        
                 {"coord":(0.5,1,2),"image": "hotel_door_plate_53_proj.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (8,3,1.6), 
                  "pic_resize": (308,205), # original size: 308, 205
                  "draw_frame": False},                                 
                 {"coord":(0.3,3,2),"image": "painting_bridge_over_pond.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (0.3,2.4,2), 
                  "pic_resize": (229,223), # original size
                  "draw_frame": False},                                                      
                ]             
}

hotel_room = {  
        "room_name": "hotel_room",
        "room_coordinates": "hotel_room",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "door": [
                 [(0, 0, 0), "brown", "left", "door1", 
                  True, True, True, "","door1","return_to_hotel_floor"], # door1: player door, can be opened
                ],
        "key":  [{"coord": (7.2,1.5,2.0),"unique_id": "key3",
                 "check_action_draw": "check_safe_open","allow_transfer": False}], 
        "safe": [[(7.0, 1.3, 2.0),"key3", "", "safe1","929193818391"] # safe 1, contains key1, unique name is safe1, no associated picture
                ],
        "magnet": [{"coord": (-5.2,1.43,4),"unique_id": "magnet1", 
                    "check_action_draw": "check_drawer_open"}, 
                  ],                
        "picture": [
                 {"coord":(0,2,4),"image": "bedside_table.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (-0.3,0.7,4), 
                  "pic_resize": (113,118), # original size 793, 826
                  "draw_frame": False, "action_sequence": "open_bedside_table_drawer", "is_clickable": True,
                  "trigger_object_draw": ("magnet","magnet1")},                                                      
                 {"coord":(0,2,4),"image": "bedside_table_drawer_open.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture2", "pic_move_coord": (-0.3,0.7,4), 
                  "pic_resize": (113,118), # original size 793, 826
                  "draw_frame": False, "show": False},
                 {"coord":(0,2,4),"image": "bedside_lamp.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture3", "pic_move_coord": (-0.3,1.7,4), 
                  "pic_resize": (84,130), # original size 591, 912
                  "draw_frame": False},                                                      
                 {"coord":(4,2,4),"image": "bedside_table.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture4", "pic_move_coord": (4.3,0.7,4), 
                  "pic_resize": (113,118), # original size 793, 826
                  "draw_frame": False},                                                      
                 {"coord":(0,2,4),"image": "bedside_lamp.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture5", "pic_move_coord": (4.3,1.7,4), 
                  "pic_resize": (84,130), # original size 591, 912
                  "draw_frame": False},                                                      
                 {"coord":(0,2,4),"image": "hotel_bed.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture6", "pic_move_coord": (0.5,1.5,4), 
                  "pic_resize": (384,256), # original size 1536, 1024
                  "draw_frame": False},                                                      
                 {"coord":(0,2,4),"image": "window_with_curtains.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture7", "pic_move_coord": (5,3,2), 
                  "pic_resize": (341,512), # original size 1024, 1536
                  "draw_frame": False, "is_clickable": True, "action_sequence": "close_window_curtains"},      
                 {"coord":(0,2,4),"image": "roman_blind_closed.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture12", "pic_move_coord": (1597,483), 
                  "pic_resize": (109,294), # original size 1024, 1536
                  "draw_frame": False, "show": False, "is_clickable": True, "action_sequence": "open_window_curtains",
                  "clickable_in_dark": True},      
                 {"coord":(-2,0,3),"image": "carpet.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture8", "pic_move_coord": (680,941), # (0,0,2)
                  "pic_resize": (1650,328), # original size 2484, 495
                  "is_clickable": True, "movement_vector":("x",220), "movement_vector2":("x",420), 
                  "action_sequence_after_movement": "move_carpet",
                  "action_sequence_after_movement2": "move_carpet2",
                  "draw_frame": False},         
                 {"coord":(-2,0,3),"image": "hotel_table.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture9", "pic_move_coord": (6.6,0.6,3.3), 
                  "pic_resize": (332,274), # original size 897, 742
                  "draw_frame": False},                                                      
                 {"coord":(-2,0,3),"image": "painting_flower_fruits.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture10", "pic_move_coord": (6.92, 1.7, 2.0), 
                  "pic_resize": (163,139), # original size 245, 209
                  "draw_frame": False, "is_clickable": True, "action_sequence": "unlock_picture"},                                                      
                 {"coord":(-2,0,3),"image": "painting_flower_fruits_hints.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture13", "pic_move_coord": (6.92, 1.7, 2.0), 
                  "pic_resize": (163,139), # original size 245, 209
                  "draw_frame": False, "show": False},                                                      
                 {"coord":(-2,0,3),"image": "painting_flower_fruits_open.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture14", "pic_move_coord": (1750, 550), 
                  "pic_resize": (54,239), # original size 54, 239
                  "draw_frame": False, "show": False},                                                      
                 {"coord":(-2,0,3),"image": "hotel_chair.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture11", "pic_move_coord": (9.7,1,3.8), 
                  "pic_resize": (237,395), # original size 594, 988
                  "draw_frame": False},                                                      
                 {"coord":(-2,0,3),"image": "unlocking_hints.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture15", "pic_move_coord": (1240, 550), 
                  "pic_resize": (50,35), # original size 186, 132
                  "draw_frame": False, "is_clickable": True, "action_sequence": "show_picture_hints"},                                                      
                 {"coord":(-2,0,3),"image": "magnifying_glass_big.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture16", "pic_move_coord": (1070, 430), 
                  "pic_resize": (500,550), # original size 1223, 1286
                  "draw_frame": False, "show": False, "is_clickable": True, "action_sequence": "hide_picture_hints"},                                                      
                 {"coord":(-2,0,3),"image": "unlocking_hints.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture17", "pic_move_coord": (1180, 500), 
                  "pic_resize": (186,132), # original size 186, 132
                  "draw_frame": False, "show": False},                                                      
                 {"coord":(-2,0,3),"image": "number_riddle_flat.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture18", "pic_move_coord": (760,1000), 
                  "pic_resize": (204,77), # original size 1639, 618
                  "is_clickable": True, "action_sequence": "show_number_riddle",
                  "draw_frame": False, "show": False},                                                      
                 {"coord":(-2,0,3),"image": "magnifying_glass_big.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture19", "pic_move_coord": (570, 640), 
                  "pic_resize": (800,880), # original size 1223, 1286
                  "draw_frame": False, "show": False, "is_clickable": True, "action_sequence": "hide_number_riddle"},                                                      
                 {"coord":(-2,0,3),"image": "number_riddle.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture20", "pic_move_coord": (750,800), 
                  "pic_resize": (300,200), # original size 1536, 1024
                  "draw_frame": False, "show": False},                                                      
                 {"coord":(-2,0,3),"image": "trapdoor.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture22", "pic_move_coord": (1020,970), 
                  "pic_resize": (300,130), # original size 1247, 420
                  "draw_frame": False, "show": False, "is_clickable": True, "action_sequence": "next_room_secret_room"},
                 {"coord":(-2,0,3),"image": "trapdoor_hints.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture21", "pic_move_coord": (1020,970), 
                  "pic_resize": (300,130), # original size 1247, 420
                  "draw_frame": False, "show": False},                                                      
                 {"coord":(-2,0,3),"image": "trapdoor_outline.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture23", "pic_move_coord": (1020,970), 
                  "pic_resize": (300,130), # original size 1247, 420
                  "draw_frame": False, "show": False, "is_clickable": True, "action_sequence": "unlock_trapdoor"},                                                      
                 {"coord":(-2,0,3),"image": "trapdoor_open.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture24", "pic_move_coord": (960,870), 
                  "pic_resize": (400,300), # original size 1913, 1008
                  "draw_frame": False, "show": False},                                                      
                ]              
}


secret_room = {  
        "room_name": "secret_room",
        "room_coordinates": "secret_room",
        "room": (0,0,0), #front: corner left bottom (x/y/z coordinates)
        "picture": [
                 {"coord":(0.5,1,2),"image": "ladder_scaled.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture1", "pic_move_coord": (280,230), 
                  "pic_resize": (303,920), # original size: 455, 1381 
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "scales.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture2", "pic_move_coord": (700,620), 
                  "pic_resize": (211,211), # original size: 1246, 1246 
                  "draw_frame": False},  
                 {"coord":(0.5,1,2),"image": "hotel_manager_portray.jpg", "is_riddle": False,  
                  "direction": "front","unique_id": "picture3", "pic_move_coord": (1400,500), 
                  "pic_resize": (180,180), # original size: 564, 564 
                  "draw_frame": False, "is_clickable": True, "action_sequence": "set_manager_portray"},  
                 {"coord":(0.5,1,2),"image": "hotel_receptionist_portray.jpg", "is_riddle": False,  
                  "direction": "front","unique_id": "picture4", "pic_move_coord": (1600,500), 
                  "pic_resize": (180,180), # original size: 564, 564 
                  "draw_frame": False, "is_clickable": True, "action_sequence": "set_receptionist_portray"},  
                 {"coord":(0.5,1,2),"image": "hotel_portier_portray.jpg", "is_riddle": False,  
                  "direction": "front","unique_id": "picture5", "pic_move_coord": (1400,700), 
                  "pic_resize": (180,180), # original size: 564, 564 
                  "draw_frame": False, "is_clickable": True, "action_sequence": "set_portier_portray"},  
                 {"coord":(0.5,1,2),"image": "chambermaid_portray.jpg", "is_riddle": False,  
                  "direction": "front","unique_id": "picture6", "pic_move_coord": (1600,700), 
                  "pic_resize": (180,180), # original size: 564, 564 
                  "draw_frame": False, "is_clickable": True, "action_sequence": "set_chambermaid_portray"},  
                 {"coord":(0.5,1,2),"image": "room_bell.png", "is_riddle": False,  
                  "direction": "front","unique_id": "picture7", "pic_move_coord": (1880,500), 
                  "pic_resize": (99,183), # original size: 99, 183 
                  "draw_frame": False, "is_clickable": True, "action_sequence": "ring_secret_room_bell"},  
                  ],
        "table": [[(3, 0.5, 3),"table1",] 
                ],
        "square": [[(1, 3, 1), "square1",
                    ["#3F0202",
                     (0.3, 3, 1),
                     (1.3, 3, 1),
                     (1.3, 3, 1.6),
                     (0.3, 3, 1.6)]],
                   [(1, 3, 1), "square2",
                    ["#0C0C0C",
                     (0.35, 3, 1.05),
                     (1.25, 3, 1.05),
                     (1.25, 3, 1.55),
                     (0.35, 3, 1.55)]],
                ]
}
        
all_rooms = {
        "start_room": start_room,
        "mystery_room": mystery_room,
        "doorway": doorway,
        "riddle_key_room": riddle_key_room,
        "living_room_221b": living_room_221b,
        "hotel_entrance": hotel_entrance,
        "hotel_lobby": hotel_lobby,
        "hotel_lift": hotel_lift,
        "hotel_floor1": hotel_floor1,
        "hotel_floor2": hotel_floor2,
        "hotel_floor3": hotel_floor3,
        "hotel_floor4": hotel_floor4,
        "hotel_floor5": hotel_floor5,
        "secret_room": secret_room,
        "hotel_room": hotel_room
}
