from src.escape_room.application.context_manager import ContextManager
from src.escape_room.application.game_over_screen import GameOverScreen
from src.escape_room.application.start_screen import StartScreen
from src.escape_room.objects.clock import Clock
from escape_room.objects.letter import Letter
from src.escape_room.objects.inventory_item import InventoryItem
from src.escape_room.objects.figure import Figure
from src.escape_room.gui_utilities.speech_bubble import SpeechBubble
from src.chatbot.dialog import Dialog
import winsound

# parameter container, used to pass parameters to callback functions
parameter_container = {}

# specific actions
def game_over(action_mgr):
    canvas = ContextManager().get_canvas()
    game_over_screen = GameOverScreen(canvas,None,None)
    game_over_screen.draw()
    print("[DEBUG] Game over!")

ELAPSE_TIME = 1500
def time_elapse(action_mgr,time,sound=None):
    print(f"[DEBUG] Time elapses: {time} hours.")    
    clock = ContextManager().get_clock()
    canvas = ContextManager().get_canvas()
    counter = time
    if clock != None and canvas != None and counter>0:
        canvas.after(ELAPSE_TIME,time_elapse_callback,action_mgr,counter-1,clock,canvas,sound)
    else:
        action_mgr.execute_next_action()

def lift_floor_change(action_mgr,floor,sound=None):
    print(f"[DEBUG] Lift floor changes to: {floor}")    
    lift_door = ContextManager().get_lift_door()
    canvas = ContextManager().get_canvas()
    counter = floor  # Assuming a fixed time for lift movement
    
    if lift_door != None and canvas != None and counter != 0:
        if counter<0:
            canvas.after(ELAPSE_TIME,lift_floor_change_callback,action_mgr,counter,lift_door,canvas,sound)
        else:
            canvas.after(ELAPSE_TIME,lift_floor_change_callback,action_mgr,counter,lift_door,canvas,sound)
    else:
        action_mgr.execute_next_action()

def lift_room_floor_change(action_mgr,sound=None):
    floor = parameter_container.get("choice")
    print(f"[DEBUG] Lift floor changes to: {floor}")    
    lift = ContextManager().get_lift()
    canvas = ContextManager().get_canvas()
    current_floor = lift.get_floor()
    if lift != None and canvas != None and floor != current_floor:
        canvas.after(ELAPSE_TIME,lift_room_floor_change_callback,action_mgr,lift,canvas,sound)
    else:
        action_mgr.execute_next_action()

def figure_appears(action_mgr,figure,image_name,x_xoord,y_coord,width,height,
                   action_sequence_talk=None,action_sequence_generic=None):
    print(f"[DEBUG] Person appears: {figure}")
    image = ContextManager().get_image_path() / image_name
    figure = Figure(figure,image,x_xoord,y_coord,width,height,action_sequence_talk,action_sequence_generic)
    ContextManager().get_room().add_figure(figure)
    figure.draw_image(ContextManager().get_canvas())
    action_mgr.execute_next_action()

def show_picture(action_mgr,unique_id):
    print(f"[DEBUG] Show picture: {unique_id}")
    room = ContextManager().get_room()
    pictures = room.getObjectList("picture")
    for picture in pictures:
        if picture.unique_id == unique_id:
            picture.show = True
            picture.draw(ContextManager().get_canvas(),"picture")
            break
    action_mgr.execute_next_action()

def hide_picture(action_mgr,unique_id):
    print(f"[DEBUG] Hide picture: {unique_id}")
    room = ContextManager().get_room()
    pictures = room.getObjectList("picture")
    for picture in pictures:
        if picture.unique_id == unique_id:
            picture.show = False
            canvas = ContextManager().get_canvas()
            canvas.delete(picture.unique_id)
            break
    action_mgr.execute_next_action()

def show_inventory(action_mgr,name,unique_id):
    print(f"[DEBUG] Show inventory: {unique_id}")
    room = ContextManager().get_room()
    obj_list = room.getObjectList(name)
    for obj in obj_list:
        if obj.unique_id == unique_id:
            obj.draw(ContextManager().get_canvas())
            break
    action_mgr.execute_next_action()

def set_dark_mode_picture(action_mgr,unique_id):
    print(f"[DEBUG] Set dark mode picture: {unique_id}")
    room = ContextManager().get_room()
    pictures = room.getObjectList("picture")
    for picture in pictures:
        if picture.unique_id == unique_id:
            picture.set_dark_mode(True)
            break
    action_mgr.execute_next_action()

def figure_disappears(action_mgr,figure):
    print(f"[DEBUG] Person disappears: {figure}")
    obj = ContextManager().get_room().get_figure(figure)
    if obj != None:
        obj.remove_image(ContextManager().get_canvas())
        ContextManager().get_room().remove_figure(figure)
    action_mgr.execute_next_action()
                   
def figure_talks(action_mgr,figure,speech,player_role,action_data=None,
                 button_text="End Dialog",entry_field=True,speech_text=None,speech_choices=None,
                 speech_choices_action_sequence=None,speech_number=None,add_info=False,check_string=None):
    print(f"[DEBUG] Person talks: {figure}")
    parameter_container["speech_choices_action_sequence"] = speech_choices_action_sequence
    if speech_text!=None:
        speech_bubble = SpeechBubble([speech_text],speech_choices,choice_callback,action_mgr) 
    elif speech!=None:
        speech_bubble = SpeechBubble([speech['text']],speech_choices,choice_callback,action_mgr) 
    speech_bubble.show_bubble(ContextManager().get_canvas(),"top")
    ContextManager().set_current_speech_bubble(speech_bubble)
    bubble_entry=None
    if entry_field:
        speech_bubble2 = SpeechBubble(["You:"])
        bubble_entry = speech_bubble2.show_bubble(ContextManager().get_canvas(),skip_overlay=True,
                                                entry_field=entry_field,position="bottom",
                                                button_text=button_text,action_data=action_data)
    if bubble_entry!=None:
        bubble_entry.bind("<Return>", lambda event: process_entry(action_mgr,event, bubble_entry, speech_bubble, 
                                                                  figure, player_role,speech,speech_number,add_info,check_string, action_data))

def letter_appears(action_mgr,unique_id,action_sequence=None):
    print(f"[DEBUG] Letter appears: {unique_id}")
    room = ContextManager().get_room()
    room_data = room.room_data
    obj = None
    canvas = ContextManager().get_canvas()
    for index,letter in enumerate(room_data["letter"]):
        if letter[1] == unique_id:
            obj = Letter(room_data,index,canvas,action_sequence=action_sequence)
            room.addObject(obj)
            break
    if obj != None:
        obj.draw(canvas)
    action_mgr.execute_next_action()

def remove_letter(action_mgr,unique_id):
    room = ContextManager().get_room()
    letter = room.get_letter(unique_id)
    letter.delObject()
    room.removeObject(letter)

def inventory_item_appears(action_mgr,name,unique_id,image,resize_room=None,resize_inventory=None):
    print(f"[DEBUG] Inventory item appears: {unique_id}")
    room_data = ContextManager().get_room().room_data
    player_name = ContextManager().get_player_name()
    obj = None
    canvas = ContextManager().get_canvas()
    inventory = ContextManager().get_inventory()
    room_state = ContextManager().get_room_state()
    for index,inventory_item in enumerate(room_data[name]):
        if inventory_item["unique_id"] == unique_id:
            obj = InventoryItem(name,room_data,index,inventory,room_state,
                                resize_room=resize_room,resize_inventory=resize_inventory)  
            obj.object_owner = player_name
    if obj != None:
        obj.draw(canvas)
    action_mgr.execute_next_action()

def put_item_in_inventory(action_mgr,name,unique_id, object_owner=None):
    inventory = ContextManager().get_inventory()
    if inventory.inventoryIsFull():
        print("[DEBUG] Inventory is full. Cannot add item.")
        action_mgr.execute_next_action()
        return
    room_state = ContextManager().get_room_state()
    canvas = ContextManager().get_canvas()
    if object_owner == None:
        object_owner = ContextManager().get_player_name()
    # select attributes depending on item type
    if name=="magnifier": 
        obj = InventoryItem("magnifier",None,None,
                            inventory,room_state, unique_id=unique_id, 
                            object_owner = object_owner, resize_inventory=(100, 50))    
    if name=="key": 
        obj = InventoryItem("key",None,None,
                            inventory,room_state, unique_id=unique_id, 
                            sound="grab_key.wav", object_owner = object_owner, resize_inventory=(100, 50)) 
    
    if name=="diamond": 
        obj = InventoryItem("diamond",None,None,
                            inventory,room_state, unique_id=unique_id, 
                            object_owner = object_owner, 
                            resize_room=(30, 50), resize_inventory=(50, 70))  
    if name=="revolver": 
        obj = InventoryItem("revolver",None,None,
                            inventory,room_state, unique_id=unique_id, 
                            object_owner = object_owner, resize_inventory=(100, 50))
    if name=="water_glass": 
        obj = InventoryItem("water_glass",None,None,
                            inventory,room_state, unique_id=unique_id, 
                            object_owner = object_owner, resize_room=(50, 100), 
                            resize_inventory=(40, 80))       
    if name=="poker": 
        obj = InventoryItem("poker",None,None,
                            inventory,room_state, unique_id=unique_id, 
                            object_owner = object_owner, resize_room=(70, 130), 
                            resize_inventory=(40, 80))    

    if name == "book":
        image = "book.png"
        obj = InventoryItem("book", None, None,
                            inventory, room_state, unique_id=unique_id,
                            object_owner=object_owner, resize_room=(100, 150),
                            resize_inventory=(50, 75))
    
    inventory.addObject(name,unique_id, object_owner,obj)
    obj.draw(canvas)
    action_mgr.execute_next_action()

def remove_selected_item_from_inventory(action_mgr):
    inventory = ContextManager().get_inventory()
    canvas = ContextManager().get_canvas()
    (name,unique_id,object_owner) = inventory.getSelectedObject()
    (_,object_ref,_) = inventory.getObject(name,unique_id,object_owner)
    canvas.delete(object_ref.obj_id)
    canvas.delete(object_ref.selection_id)
    inventory.delObject(name,unique_id,object_owner)
    inventory.redraw_inventory()
    action_mgr.execute_next_action()

def play_sound(action_mgr,sound):
    _play_sound(sound)
    action_mgr.execute_next_action()

def show_speechbubble(action_mgr,text):
    speech_bubble = SpeechBubble([text])
    canvas = ContextManager().get_canvas()
    speech_bubble.show_bubble(canvas,callback=show_speechbubble_callback,callback_arg=action_mgr)

def set_object_state(action_mgr,object,unique_id,value):
    room_state = ContextManager().get_room_state()
    room_state.set_state_object(object,unique_id,value)
    action_mgr.execute_next_action()

def set_object_state_complex(action_mgr,object,unique_id,value,value2,object2,unique_id2,check_sequence,activation_areas):
    room_state = ContextManager().get_room_state()
    room_state.set_state_object(object, unique_id, value2)
    current_state2 = room_state.get_state_object(object2,unique_id2)
    if current_state2 == None:
        current_state2 = {}
    event_data = parameter_container.get("event_data")
    img_coords = parameter_container.get("img_coords")
    if event_data != None and img_coords != None:
        click_x = img_coords[0]
        click_y = img_coords[1]
        for index, area in enumerate(activation_areas):
            if current_state2.get(index) == value:
                continue
            x1, y1, x2, y2 = area
            if x1 <= click_x <= x2 and y1 <= click_y <= y2:
                room_state.set_state_object(object, unique_id, value)
                current_state2[index] = value
                room_state.set_state_object(object2, unique_id2, current_state2)
                break
            else:
                if check_sequence:
                    break # if the click is not in any activation area, we do not change the state
    action_mgr.execute_next_action()

def stop_sequence_conditionally(action_mgr,*condition): # this stops the whole action sequence if the condition doesn't hold
    result = condition[0](action_mgr,*condition[1:])
    if result:
        action_mgr.execute_next_action()

def skip_actions_if_false(action_mgr,number=1,*condition):
    result = condition[0](action_mgr,*condition[1:])
    if not result:
        action_mgr.skip_actions(number)
    action_mgr.execute_next_action()

def skip_actions_if_true(action_mgr,number=1,*condition):
    result = condition[0](action_mgr,*condition[1:])
    if result:
        action_mgr.skip_actions(number)
    action_mgr.execute_next_action()

def darken_room(action_mgr,brightness="gray50"):
    canvas = ContextManager().get_canvas()
    w = canvas.winfo_width()
    h = canvas.winfo_height()
    canvas.create_rectangle(
        0,
        0,
        w,
        h,
        fill="black",
        stipple=brightness,
        tags="bubble"
    )
    action_mgr.execute_next_action()

def lighten_room(action_mgr):
    canvas = ContextManager().get_canvas()
    canvas.delete("bubble")
    action_mgr.execute_next_action()

def goto_next_room(action_mgr,next_room=None):
    if next_room == None:
        print("[DEBUG] No next room specified. Go back to previous room.")
        next_room = parameter_container.get("current_room")
    next_room_callback = ContextManager().get_next_room_callback()
    if next_room_callback != None:
        next_room_callback(next_room,True) # execute room switch            
    action_mgr.execute_next_action()

# helper functions
action_data_dictionary = None

def set_action_data_dict(action_data_dict):
    global action_data_dictionary
    action_data_dictionary = action_data_dict

def process_entry(action_mgr,event, bubble_entry, speech_bubble, figure, player_role, speech, speech_number=None, add_info=False, check_string=None, action_data=None):
    if not hasattr(process_entry, "dialog"):
        process_entry.dialog = ContextManager().get_current_dialog()
    dialog = process_entry.dialog
    player_message = event.widget.get()
    event.widget.delete(0, len(event.widget.get()))
    npc_response = dialog.talk_with_npc(player_role, figure, player_message, speech, speech_bubble, speech_number, add_info)
    ContextManager().set_check_string(check_string)
    figure_talks(action_mgr,figure, speech, player_role, action_data=action_data, speech_text=npc_response, speech_number=speech_number, add_info=add_info, check_string=check_string)
    
def _play_sound(sound):
    if sound==None:
        return
    sound_path=ContextManager.get_sound_path().joinpath(sound)
    try:
        winsound.PlaySound(
            sound_path,
            winsound.SND_FILENAME | winsound.SND_ASYNC,
        )
    except Exception as e:
        print(f"[DEBUG] Sound could not be played: {e}")

def time_elapse_callback(action_mgr,counter,clock,canvas,sound):
    # push clock forward
    for clck in clock:
        clck.draw_delete()
        current_time = clck.get_time()
        clck.set_time(current_time+1)
        clck.draw()
        _play_sound(sound)
    if counter>0:
        canvas.after(ELAPSE_TIME,time_elapse_callback,action_mgr,counter-1,clock,canvas,sound)
    else:
        action_mgr.execute_next_action()

def show_speechbubble_callback(action_mgr):
    action_mgr.execute_next_action()

def lift_floor_change_callback(action_mgr, counter, lift_door, canvas, sound):   
    lift_door.draw_delete()
    current_floor = lift_door.get_floor()
    if counter<0:
        lift_door.set_floor(current_floor-1)
    elif counter>0:
        lift_door.set_floor(current_floor+1)
    lift_door.draw(canvas)    
    if counter!=0:
        _play_sound(sound)
        if counter<0:
            canvas.after(ELAPSE_TIME,lift_floor_change_callback,action_mgr,counter+1,lift_door,canvas,sound)
        else:
            canvas.after(ELAPSE_TIME,lift_floor_change_callback,action_mgr,counter-1,lift_door,canvas,sound)
    else:
        action_mgr.execute_next_action()

def choice_callback(choices,choice,action_mgr):
    print(f"[DEBUG] Choice made: {choice}")
    parameter_container["choice"] = choice
    action_sequence = parameter_container.get("speech_choices_action_sequence")
    if action_sequence != None:
        action_mgr.execute_action_sequence(action_sequence)

def lift_room_floor_change_callback(action_mgr, lift, canvas, sound):   
    lift.draw_hand_delete(canvas)
    floor = parameter_container.get("choice")
    current_floor = lift.get_floor()
    if floor<current_floor:
        lift.set_floor(current_floor-1)
    elif floor>current_floor:
        lift.set_floor(current_floor+1)
    lift.draw_hand(canvas)    
    if floor!=current_floor:
        _play_sound(sound)
        canvas.after(ELAPSE_TIME,lift_room_floor_change_callback,action_mgr,lift,canvas,sound)
    else:
        action_mgr.execute_next_action()

# check actions (return a boolean value which can be evaluated by caller)
def check_figure_in_room(action_mgr,figure_name):
    figure = ContextManager().get_room().get_figure(figure_name)
    if figure==None:
        return False
    else:
        return True

def check_figure_not_yet_in_room(action_mgr,figure_name):
    state = ContextManager().get_room_state().get_object_state("figure",figure_name)
    if state=="not_in_room":
        return True
    else:
        return False
    
def check_object_state(action_mgr,object,unique_id,value):
    room_state = ContextManager().get_room_state()
    state = room_state.get_state_object(object,unique_id)
    return state == value

def check_role(action_mgr,role):
    player_role = ContextManager().get_role()
    return player_role == role

def check_is_selected_inventory(action_mgr,name,unique_id):
    inv = ContextManager().get_inventory()
    player = ContextManager().get_player_name()
    return inv.objectIsSelected(name,unique_id,player)

def check_inventory_contains(action_mgr,name,unique_id):
    inv = ContextManager().get_inventory()
    player = ContextManager().get_player_name()
    if inv.objectInInventory(name,unique_id,player):
        return False
    return True

def check_hotel_room(action_mgr,unique_id):
    correct_room_number = str(ContextManager().get_correct_room_number())    
    door_unique_id = ContextManager().get_door_unique_id()
    room_number = door_unique_id.split("_")[-1]  # Extract the room number from the unique ID
    if correct_room_number == room_number:
        inventory = ContextManager().get_inventory()
        (_, selected_unique_id, _) = inventory.getSelectedObject()
        if selected_unique_id == unique_id:
            current_room = ContextManager().get_room()
            parameter_container["current_room"] = current_room.room_data["room_name"]
            return True
    return False

# factory to create manager instances
def action_mgr_create():
    return ActionManager()

# action evaluation
class ActionManager():

    def __init__(self):
        self.action_sequence = []

    def evaluate_choices(self,choices,choice):
        print(f"[DEBUG] Evaluate choice {choice}")
        self.action_sequence = action_data_dictionary[choices[choice][1]] 
        self.execute_next_action()

    def execute_action_sequence(self,action_sequence):
        print(f"[DEBUG] Execute action sequence {action_sequence}")
        act_sequence = action_data_dictionary[action_sequence] 
        self.action_sequence = act_sequence.copy()
        return self.execute_next_action()

    def execute_next_action(self):
        if self.action_sequence == []:
            print("[DEBUG] action sequence processing completed.")
            return
        action = self.action_sequence.pop(0) # get first element from list
        return action[0](self,*action[1:]) # call action with unknown number of parameters

    def skip_actions(self,number):
        for counter in range(number):
            self.action_sequence.pop(0)

    def set_param_container(self,key,value):
        parameter_container[key] = value