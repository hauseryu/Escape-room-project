from src.escape_room.objects import speech_data
from src.escape_room.actions import action
from src.escape_room.actions.action import figure_talks

# action sequences including check actions that return a value
check_postman_in_room = [
    [action.check_figure_in_room,"Postman"]
]

check_mrs_hudson_in_room = [
    [action.check_figure_in_room,"MrsHudson"]
]

check_room_bell_activation = [
    [action.check_object_state,"picture","picture2","active"]
]

check_hotel_door_activation = [
    [action.check_object_state,"hotel_door","hotel_door1","active"]
]

check_lift_door_activation = [
    [action.check_object_state,"lift_door","lift_door1","active"]
]

check_secret_compartment_opened = [
    [action.check_object_state,"fireplace","fireplace1","secret compartment opened"]
]

check_plant_moved = [
    [action.check_object_state,"picture","picture3","moved"]
]

check_safe_open = [
    [action.check_object_state,"safe","safe1","OPEN"] 
]

check_drawer_open = [
    [action.check_object_state,"picture","picture2","OPEN"] # bedside table drawer is open
]

check_metal_cassette_open = [
    [action.check_object_state,"metal_cassette","metal_cassette1","opened"] 
]

check_key_shelf_open = [
    [action.check_object_state,"key_shelf","key_shelf1","active"]]

check_client_not_yet_in_room = [
    [action.check_figure_not_yet_in_room,"Mortimer Jackson"] 
]

check_hotel_room = [
    [action.check_hotel_room,"key3"]
]

# specific action sequences
sherlock_client_talk = [
    [action.figure_talks,"Mortimer Jackson",speech_data.story_mortimer_jackson, "Sherlock Holmes", 
     "sherlock_client_disappears"],
]

hotel_portier_talk = [
    [action.stop_sequence_conditionally,action.check_object_state,"hotel_door","hotel_door1",None],
    [action.figure_talks,"Hotel_portier",speech_data.story_hotel_portier, "Sherlock Holmes", None,
        None,False], # no button text, no entry field, 
]

lift_boy_talk = [
    [action.figure_talks,"Lift_Boy",speech_data.story_lift_boy, "Sherlock Holmes", None,
        None,False,None, # no button text, no entry field, no speech text
        speech_data.choices_story_lift_boy, # choices for the dialog box
        "lift_moves"], # action sequence to be executed after the choice is made
]

hotel_receptionist_talk = [
    [action.skip_actions_if_false,1,action.check_inventory_contains,"book","book1"],
    [action.figure_talks,"Hotel_Receptionist",speech_data.story_hotel_receptionist1, "Sherlock Holmes", 
        "hotel_receptionist_give_guestbook","End Dialog",True,None,None,
                 None,1], 
    [action.figure_talks,"Hotel_Receptionist",speech_data.story_hotel_receptionist2, "Sherlock Holmes",None,
     "End Dialog",True,None,None,None,2,True,speech_data.guests_room_numbers[3]],
]

hotel_receptionist_give_guestbook = [
    [action.show_speechbubble,"Here is the guestbook. It may help you with your investigation."],
    [action.put_item_in_inventory,"book","book1"],
]

call_hotel_receptionist = [
    [action.play_sound,"room_bell.wav"],
    [action.figure_appears,"Hotel_Receptionist","hotel_receptionist.png",
            1100,580,120,180, "hotel_receptionist_talk"]
]

sherlock_client_appears = [
    [action.time_elapse,3,"clock_tick.wav"], # 3 hours to pass until client comes, w/ sound
    [action.figure_appears,"Mortimer Jackson","sherlock_client.png",
        880,660,160,300,"sherlock_client_talk"], # client of Sherlock! x + y coordinates, width, height
]

sherlock_client_disappears = [
    [action.skip_actions_if_false,2,action.check_role,"sherlock"], # skip next 2 actions if role is not sherlock
    [action.show_speechbubble,"Thanks Mr. Holmes.\nAs a present, I want to give you my magnifier.\nHope it helps you! Good bye!"], 
    [action.put_item_in_inventory,"magnifier","magnifier1"],
    [action.time_elapse,1], # 1 hour to pass until client disappears
    [action.figure_disappears,"Mortimer Jackson"], # client of Sherlock! 
    [action.remove_letter,"letter1"],
    [action.time_elapse,5,"clock_tick.wav"], # 5 hours to pass until postman arrives
    [action.play_sound,"bell.wav"]
]

postman_appears = [
    [action.time_elapse,1], # 1 hours to pass until postman comes
    [action.figure_appears,"Postman","postman.png",
            115,605,240,480,None], # client of Sherlock! x + y coordinates, width, height
    [action.play_sound,"man_saying_hello.wav"],
    [action.letter_appears,"letter2","postman_disappears"], # trigger action sequence postman disappears after dialog box is closed
    [action.set_object_state,"picture","picture2","active"] # set the room bell to active
]

postman_disappears = [
    [action.time_elapse,1], # 1 hour to pass until postman disappears
    [action.figure_disappears,"Postman"], 
    [action.set_object_state,"letter","letter2","removed"],
    [action.remove_letter,"letter2"]
]

mrs_hudson_disappears = [
    [action.time_elapse,1], # 1 hour to pass until postman disappears
    [action.figure_disappears,"MrsHudson"]
]

hotel_portier_appears = [
    [action.figure_appears,"Hotel_portier","hotel_portier.png", # appears at hotel entrance
            560,440,400,600,
            "hotel_portier_talk", # action sequence for talk
            "hotel_portier_receive_coin"],  # generic sequence
]

hotel_portier_receive_coin = [
    [action.stop_sequence_conditionally,action.check_is_selected_inventory,"coin","coin1"],
    [action.set_object_state,"hotel_door","hotel_door1","active"],
    [action.remove_selected_item_from_inventory],
    [action.figure_talks,"Hotel_portier",speech_data.story_hotel_portier_thanks, "Sherlock Holmes", None,
        None,False] # no button text, no entry field, 
]

call_mrs_hudson = [
    [action.stop_sequence_conditionally,action.check_role,"watson"],
    [action.play_sound,"room_bell.wav"],
    [action.time_elapse,1], # 1 hours to pass until Mrs. Hudson comes
    [action.figure_appears,"MrsHudson","Mrs_Hudson_with_tablet.png",
            1200,605,340,480],
    [action.inventory_item_appears,"water_glass","water_glass1","water_glass.png",(50, 100),(40, 80)]
]

lift_moves_to_ground = [
    [action.lift_floor_change,-4,"room_bell.wav"],    
]

lift_moves = [
    [action.lift_room_floor_change,"room_bell.wav"],    
]

lift_boy_appears = [
    [action.figure_appears,"Lift_Boy","lift_boy1.png", # appears at hotel entrance
            798,320,274,1000, # original: 755x1507 -> 590,320 -> 500,1000
            "lift_boy_talk", # action sequence for talk
            None ], 
    [action.figure_appears,"Lift_Boy","lift_boy2.png", # appears at hotel entrance
            590,531,207,102, # original: 755x1507 -> 590,320
            None, 
            None ], 
]

open_bedside_table_drawer = [
    [action.play_sound,"open_rusty_drawer.wav"],
    [action.set_object_state,"picture","picture2","OPEN"], # set the drawer to open
    [action.time_elapse,1], 
    [action.show_picture,"picture2"],
    [action.show_picture,"picture6"],
    [action.show_inventory,"magnet","magnet1"],    
]

unlock_picture = [
    [action.stop_sequence_conditionally,action.check_is_selected_inventory,"magnet","magnet1"],    
    [action.set_object_state_complex,"picture","picture10","opened","closed","picture","picture13",True,
     [(98,45,111,56),(118,59,137,73),(49,84,55,90),(86,74,100,85),(30,34,46,49)]], # unlock picture (complex action)
    [action.stop_sequence_conditionally,action.check_object_state,"picture","picture10","opened"],
    [action.play_sound,"mechanics_creak.wav"],
    [action.time_elapse,1], 
    [action.stop_sequence_conditionally,action.check_object_state,"picture","picture13",{0:"opened",1:"opened",2:"opened",3:"opened",4:"opened"}],
    [action.play_sound,"long_creak.wav"],
    [action.hide_picture,"picture10"], # hide painting
    [action.show_picture,"picture14"], # show open painting
]

close_window_curtains = [
    [action.play_sound,"curtain_closing.wav"],
    [action.time_elapse,1], 
    [action.show_picture,"picture12"], # close curtains (show roman blind closed picture)
    [action.skip_actions_if_true,1,action.check_object_state,"picture","picture13",{0:"opened",1:"opened",2:"opened",3:"opened",4:"opened"}],  
    [action.show_picture,"picture13"], # show hints for painting
    [action.darken_room,"gray75"], # darken the room to 50% brightness
    [action.set_dark_mode_picture,"picture12"],
    [action.set_object_state,"picture","picture7","closed"], # set the window curtains to closed
    [action.stop_sequence_conditionally,action.check_object_state,"picture","picture8","moved_twice"],
    [action.show_picture,"picture21"], # show trapdoor hints
]


open_window_curtains = [
    [action.play_sound,"curtain_closing.wav"],
    [action.time_elapse,1], # 1 hour to pass until postman disappears
    [action.hide_picture,"picture12"], # close curtains (show roman blind closed picture)
    [action.hide_picture,"picture13"], # close curtains (show roman blind closed picture)
    [action.lighten_room], # lighten the room
    [action.set_object_state,"picture","picture7","open"], # set the window curtains to closed
    [action.stop_sequence_conditionally,action.check_object_state,"picture","picture8","moved_twice"],
    [action.hide_picture,"picture21"], # show trapdoor hints
]

show_picture_hints = [
    [action.stop_sequence_conditionally,action.check_is_selected_inventory,"magnifier","magnifier1"], # check if magnifier is selected in inventory
    [action.show_picture,"picture16"], # show magnifying glass big  
    [action.show_picture,"picture17"], # show picture with hints    
]

hide_picture_hints = [
    [action.hide_picture,"picture16"], # hide magnifying glass
    [action.hide_picture,"picture17"], # hide picture with hints    
]

move_carpet = [
    [action.play_sound,"slush.wav"],
    [action.time_elapse,1],
    [action.show_picture,"picture18"], # show riddle picture 
    [action.show_picture,"picture9"], # show table  
    [action.show_picture,"picture11"], # show chair
]

move_carpet2 = [
    [action.play_sound,"slush.wav"],
    [action.time_elapse,1],
    [action.show_picture,"picture9"], # show table  
    [action.show_picture,"picture11"], # show chair
    [action.show_picture,"picture23"], # show trapdoor outline
    [action.stop_sequence_conditionally,action.check_object_state,"picture","picture7","closed"],
    [action.hide_picture,"picture23"], # hide trapdoor outline
    [action.show_picture,"picture21"], # show trapdoor hints
]

show_number_riddle = [
    [action.stop_sequence_conditionally,action.check_is_selected_inventory,"magnifier","magnifier1"], # check if magnifier is selected in inventory
    [action.show_picture,"picture19"], # show magnifying glass big  
    [action.show_picture,"picture20"], # show riddle    
]

hide_number_riddle = [
    [action.hide_picture,"picture19"], # hide magnifying glass   
    [action.hide_picture,"picture20"], # hide riddle
]

unlock_trapdoor = [
    [action.stop_sequence_conditionally,action.check_is_selected_inventory,"poker","poker1"],    
    [action.set_object_state_complex,"picture","picture21","opened","closed","picture","picture23",False,
     [(27,14,45,31),(189,22,205,40),(38,84,57,101),(166,71,184,91),(245,100,262,117)]], # unlock trapdoor (complex action)
    [action.stop_sequence_conditionally,action.check_object_state,"picture","picture21","opened"],
    [action.play_sound,"mechanics_creak.wav"],
    [action.time_elapse,1], 
    [action.stop_sequence_conditionally,action.check_object_state,"picture","picture23",{0:"opened",1:"opened",2:"opened",3:"opened",4:"opened"}],
    [action.play_sound,"long_creak.wav"],
    [action.hide_picture,"picture21"], # hide trapdoor hints
    [action.show_picture,"picture22"], # show trapdoor
]

next_room_secret_room = [
    [action.stop_sequence_conditionally,action.check_is_selected_inventory,"key","key3"], # check if magnifier is selected in inventory
    [action.hide_picture,"picture22"], # hide trapdoor hints
    [action.show_picture,"picture24"], # show magnifying glass big  
    [action.time_elapse,2],
    [action.goto_next_room,"secret_room"],
]

ring_secret_room_bell = [
    [action.figure_disappears,"Hotel_Receptionist"], 
    [action.figure_disappears,"Hotel_Manager"], 
    [action.figure_disappears,"Hotel_Chambermaid"], 
    [action.figure_disappears,"Hotel_Portier"],    
    [action.skip_actions_if_false,2,action.check_object_state,"picture","picture7","receptionist"], # skip next action if receptionist is not present
    [action.figure_appears,"Hotel_Receptionist","hotel_receptionist.png",
            300,200,1024,1536,"secret_room_talk_hotel_receptionist"],
    [action.skip_actions_if_true,8,action.check_object_state,"picture","picture7","receptionist"], # skip next action if receptionist is not present
    [action.skip_actions_if_false,2,action.check_object_state,"picture","picture7","manager"], # skip next action if manager is not present
    [action.figure_appears,"Hotel_Manager","hotel_manager.png",
            300,200,1024,1536,"secret_room_talk_hotel_manager"],
    [action.skip_actions_if_true,5,action.check_object_state,"picture","picture7","manager"], # skip next action if receptionist is not present
    [action.skip_actions_if_false,2,action.check_object_state,"picture","picture7","chambermaid"], # skip next action if chambermaid is not present
    [action.figure_appears,"Hotel_Chambermaid","chambermaid.png",
            300,200,1024,1536,"secret_room_talk_hotel_chambermaid"],
    [action.skip_actions_if_true,2,action.check_object_state,"picture","picture7","chambermaid"], # skip next action if receptionist is not present
    [action.skip_actions_if_false,1,action.check_object_state,"picture","picture7","portier"], # skip next action if chambermaid is not present
    [action.figure_appears,"Hotel_Portier","hotel_portier.png",
            300,200,1024,1536,"secret_room_talk_hotel_portier"],
    [action.play_sound,"room_bell.wav"],
]

secret_room_talk_hotel_receptionist = [
    [action.figure_talks,"Hotel_Receptionist",speech_data.story_secret_room_receptionist, "Sherlock Holmes", 
     "secret_room_receptionist_disappears"],
]

secret_room_receptionist_disappears = [
    [action.figure_disappears,"Hotel_Receptionist"], # client of Sherlock! 
]

secret_room_talk_hotel_manager = [
    [action.figure_talks,"Hotel_Manager",speech_data.story_secret_room_manager, "Sherlock Holmes", 
     "secret_room_manager_disappears"],
]

secret_room_manager_disappears = [
    [action.figure_disappears,"Hotel_Manager"], # client of Sherlock! 
]

secret_room_talk_hotel_chambermaid = [
    [action.figure_talks,"Hotel_Chambermaid",speech_data.story_secret_room_chambermaid, "Sherlock Holmes", 
     "secret_room_chambermaid_disappears"],
]

secret_room_chambermaid_disappears = [
    [action.figure_disappears,"Hotel_Chambermaid"], # client of Sherlock!   
]

secret_room_talk_hotel_portier = [
    [action.figure_talks,"Hotel_Portier",speech_data.story_secret_room_portier, "Sherlock Holmes", 
     "secret_room_portier_disappears"],
]

secret_room_portier_disappears = [
    [action.figure_disappears,"Hotel_Portier"], # client of Sherlock!
]

set_manager_portray = [
    [action.play_sound,"footstep.wav"],
    [action.set_object_state,"picture","picture7","manager"] # set the room bell to active
]

set_receptionist_portray = [
    [action.play_sound,"footstep.wav"],
    [action.set_object_state,"picture","picture7","receptionist"] # set the room bell to active
]

set_portier_portray = [
    [action.play_sound,"footstep.wav"],
    [action.set_object_state,"picture","picture7","portier"] # set the room bell to active
]

set_chambermaid_portray = [
    [action.play_sound,"footstep.wav"],
    [action.set_object_state,"picture","picture7","chambermaid"] # set the room bell to active
]

return_to_hotel_floor = [
    [action.goto_next_room], # return to hotel floor (no specific door, just return to previous room
]

game_over = [
    [action.game_over]
]

