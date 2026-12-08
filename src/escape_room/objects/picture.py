from PIL import Image, ImageTk, ImageEnhance
from chatbot.riddle_generator import generate_riddle
from src.escape_room.gui_utilities.speech_bubble import SpeechBubble
from src.escape_room.gui_utilities import graphics
from src.escape_room.application.context_manager import ContextManager

class Picture:
    """A picture frame on the back wall (``z = 4``).
    """

    def __init__(self, room_data,index,image_path,room_state,next_room_callback = None):

        # evaluate room data
        try:
            (x,y,z) = room_data["picture"][index]["coord"] # get picture coordinates (first element in list)
        except:
            (x,y,z) = (0,0,0)
        file_name = room_data["picture"][index]["image"] 
        image_location = image_path / file_name
        is_riddle = room_data["picture"][index]["is_riddle"]
        try:
            direction = room_data["picture"][index]["direction"]
        except:
            direction = "front"
        unique_id = room_data["picture"][index]["unique_id"] # unique identifier
        try:
            pic_move_coord = room_data["picture"][index]["pic_move_coord"] # move picture to 2-d pixels 
        except:
            pic_move_coord = (0,0)
        try:
            pic_resize = room_data["picture"][index]["pic_resize"] # resize picture in 2-d pixels 
        except:
            pic_resize = None
        try:
            draw_frame = room_data["picture"][index]["draw_frame"] # shall a frame be drawn?
        except:
            draw_frame = True
        try:
            needed_inventory =  room_data["picture"][index]["needed_inventory"] # this inventory item needs to be used to activate picture
        except:
            needed_inventory = None
        try:
            check_activation =  room_data["picture"][index]["check_activation"] # check the object state to enable using (clicking) the object
        except:
            check_activation = None
        try:
            is_clickable = room_data["picture"][index]["is_clickable"]
        except:
            is_clickable = False
        try:
            action_sequence = room_data["picture"][index]["action_sequence"]
        except:
            action_sequence = None
        try:
            movement_vector = room_data["picture"][index]["movement_vector"]
        except:
            movement_vector = None            
        try:
            movement_vector2 = room_data["picture"][index]["movement_vector2"]
        except:
            movement_vector2 = None            
        try:
            trigger_object_draw = room_data["picture"][index]["trigger_object_draw"]
        except:
            trigger_object_draw = None            
        try:
            action_sequence_after_movement = room_data["picture"][index]["action_sequence_after_movement"]
        except:
            action_sequence_after_movement = None
        try:
            action_sequence_after_movement2 = room_data["picture"][index]["action_sequence_after_movement2"]
        except:
            action_sequence_after_movement2 = None
        try:
            show = room_data["picture"][index]["show"]
        except:
            show = True            
        try:
            clickable_in_dark = room_data["picture"][index]["clickable_in_dark"]
        except:
            clickable_in_dark = False
        if next_room_callback != None:
            ContextManager().set_next_room_callback(next_room_callback)
        shift_coordinates = (x-5.05,y-2.35,z-4.0)            

        # set attributes
        self.image_location = image_location
        self.is_riddle = is_riddle
        self.direction = direction
        self.shift_coordinates = shift_coordinates
        self.unique_id = unique_id
        self.room_state = room_state
        self.pic_move_coord = pic_move_coord
        self.pic_resize = pic_resize
        self.draw_frame = draw_frame
        self.needed_inventory = needed_inventory
        self.check_activation = check_activation
        self.is_clickable = is_clickable
        self.movement_vector = movement_vector
        self.movement_vector2 = movement_vector2
        self.trigger_object_draw = trigger_object_draw
        self.action_sequence_after_movement = action_sequence_after_movement
        self.action_sequence_after_movement2 = action_sequence_after_movement2
        self.action_sequence = action_sequence
        self.show = show
        self.clickable_in_dark = clickable_in_dark
        if self.draw_frame:
            if self.direction == "front":
                self.coordinates_frame = [
                    ["#4A2B18", (5.05, 2.35, 4), (5.75, 2.35, 4),
                    (5.75, 1.45, 4), (5.05, 1.45, 4)],
                    ["#C79045", (5.10, 2.30, 4), (5.70, 2.30, 4),
                    (5.70, 1.50, 4), (5.10, 1.50, 4)],
                ]
                self.coordinates_image = [
                    ["#24364B", (5.15, 2.25, 4), (5.65, 2.25, 4),
                    (5.65, 1.55, 4), (5.15, 1.55, 4)],
                ]
            elif self.direction == "left":
                self.coordinates_frame = [
                    ["#4A2B18", (5.05, 2.35, 4.0), (5.05, 2.35, 4.7),
                    (5.05, 1.45, 4.7), (5.05, 1.45, 4.0)],
                    ["#C79045", (5.05, 2.30, 4.05), (5.05, 2.30, 4.65),
                    (5.05, 1.50, 4.65), (5.05, 1.50, 4.05)],
                ]
                self.coordinates_image = [
                    ["#24364B", (5.05, 2.25, 4.1), (5.05, 2.25, 4.6),
                    (5.05, 1.55, 4.6), (5.05, 1.55, 4.1)],
                ]
            elif self.direction == "right":
                self.coordinates_frame = [
                    ["#4A2B18", (5.05, 2.35, 4.0), (5.05, 2.35, 3.3),
                    (5.05, 1.45, 3.3), (5.05, 1.45, 4.0)],
                    ["#C79045", (5.05, 2.30, 3.95), (5.05, 2.30, 3.35),
                    (5.05, 1.50, 3.35), (5.05, 1.50, 3.95)],
                ]
                self.coordinates_image = [
                    ["#24364B", (5.05, 2.25, 3.9), (5.05, 2.25, 3.4),
                    (5.05, 1.55, 3.4), (5.05, 1.55, 3.9)],
                ]
            
        self.foto_image = None
        self.image_id = None
        
        self.riddles = []
        self.correct_answers = []
        self.current_riddle = 0
        self.speech_bubble = SpeechBubble(self.riddles)

        # check if riddle was created for the picture object already before
        if self.is_riddle:
            riddle_in_room_state = self.room_state.get_state_object("picture",self.unique_id)
            if riddle_in_room_state != None:
                self.riddles = riddle_in_room_state[0:3]
                self.correct_answers = riddle_in_room_state[3:6]
                print("[GAME] Riddle answers: ", end="")
                print(self.correct_answers)
                return

            for _ in range(3):
                try:
                    (riddle, correct_answer) = generate_riddle(self.chatbot_callback)
                except ValueError:
                    riddle="riddle not available"
                    correct_answer=""

                if riddle!=None and correct_answer!=None:
                    self.riddles.append(riddle)
                    self.correct_answers.append(correct_answer)
            print("[GAME] Riddle answers: ", end="")
            print(self.correct_answers)        
            self.room_state.set_state_object("picture",self.unique_id,
                                            self.riddles + self.correct_answers)

    def chatbot_callback(self,text):
        print(f"[DEBUG] chatbot: -> {text}")
        if "Correct answer (only the number):" not in text:
            raise ValueError("Chatbot response does not contain 'Correct answer:'")

        visible_part, answer_part = text.split(
            "Correct answer (only the number):",
            1
        )
        visible_part = visible_part.replace("Riddle:", "", 1).strip()
        answer_part = answer_part.strip()        
        self.riddles.append(visible_part)
        self.correct_answers.append(answer_part)
        print(f"[DEBUG] riddle answer:{answer_part}")
        if len(self.correct_answers)==3: # we have collected all 3 answers, update associated safe
            safes = ContextManager().get_room().getObjectList("safe")
            for safe in safes:
                if safe.associated_picture == self.unique_id:
                    safe.set_password(self.correct_answers)
                    print("[DEBUG] safe password set!")
                    break

    def draw(self, canvas, tag):
        # check if picture is to be drawn
        if not self.show:
            return
        # determine pic movement coordinates, either 2d or 3d coordinates
        # get move coordinates, either 2d or 3d coordinates
        if len(self.pic_move_coord) == 2:
            pic_move_x, pic_move_y = self.pic_move_coord
        else:
            x, y, z = self.pic_move_coord
            # convert 3d coordinates to 2d coordinates
            pic_move_x, pic_move_y = graphics.compute_2d_coordinates(x, y, z)
        # draw outline (frame)
        if self.draw_frame:
            graphics.draw(canvas,self.coordinates_frame,shift_coordinates=self.shift_coordinates)
            graphics.draw(canvas,self.coordinates_image,tag="picture",
                        shift_coordinates=self.shift_coordinates)
            # draw image
            x1, y1, x2, y2 = canvas.bbox(tag)
            image_width = x2 - x1
            image_height = y2 - y1
        else:
            # get move coordinates, either 2d or 3d coordinates
           x1,y1 = pic_move_x, pic_move_y
        
        image = Image.open(self.image_location)        

        if self.pic_resize is not None:
            image_width, image_height = self.pic_resize
            image = image.resize((image_width, image_height), Image.Resampling.LANCZOS)

        # create normal picture (light is on)
        self.foto_image = ImageTk.PhotoImage(image, master=canvas)

        # create dark picture (light is off, corresponds to stipple="gray50" in tkinter)
        if self.clickable_in_dark:
            r, g, b, alpha = image.convert("RGBA").split()
            rgb_dark = ImageEnhance.Brightness(Image.merge("RGB", (r, g, b))).enhance(0.25)
            r_d, g_d, b_d = rgb_dark.split()
            dark_image = Image.merge("RGBA", (r_d, g_d, b_d, alpha))
            self.foto_image_dark = ImageTk.PhotoImage(dark_image, master=canvas)

        # position image on canvas 
        if self.is_riddle:
            self.image_id = canvas.create_image(x1, y1, anchor="nw", tags=self.unique_id, image=self.foto_image)
        else:
            self.image_id = canvas.create_image(pic_move_x, pic_move_y, 
                                                tags=self.unique_id, anchor="nw", image=self.foto_image)

        if self.is_clickable:
            canvas.tag_bind(
                self.image_id,
                "<Button-1>", 
                lambda event: self.on_key_click(event)
            )            

    def set_dark_mode(self, is_dark):
        canvas = ContextManager().get_canvas()
        if is_dark:
            canvas.itemconfigure(self.image_id, image=self.foto_image_dark)
            canvas.tag_raise(self.image_id)  # put in front of the "bubble" rectangle
        else:
            canvas.itemconfigure(self.image_id, image=self.foto_image)

    def on_key_click(self, event):
        print("[DEBUG] Picture clicked!")
        canvas = ContextManager().get_canvas()
        inventory = ContextManager().get_inventory()
        if self.needed_inventory != None:
            obj = inventory.getSelectedObject()
            if obj[0] != self.needed_inventory:
                return
        if self.check_activation != None:
            usage_allowed = ContextManager().get_action_manager().execute_action_sequence(self.check_activation)
            if not usage_allowed:
                print("[DEBUG] Object not yet activated!")
                return
        if self.riddles!=[]:
            self.speech_bubble.show_bubble(canvas)        
        elif self.action_sequence!=None:
            print("[DEBUG] execute action sequence of picture!")
            ContextManager().get_action_manager().set_param_container("event_data",event)
            img_x, img_y = canvas.coords(self.image_id)
            rel_x = event.x - img_x
            rel_y = event.y - img_y            
            ContextManager().get_action_manager().set_param_container("img_coords", (rel_x, rel_y))
            ContextManager().get_action_manager().execute_action_sequence(self.action_sequence)
        elif self.movement_vector!=None:
            movement_twice = False
            if self.room_state.object_is_moved("picture",self.unique_id): # check if object is already moved
                if self.movement_vector2!=None:
                    if self.room_state.object_is_moved_twice("picture",self.unique_id):
                        return
                    movement_twice = True
                else: # no movement twice defined!
                    return
            canvas.delete(self.unique_id)
            self.move_picture()
            self.room_state.move("picture",self.unique_id)
            self.draw(canvas,self.unique_id)
        if self.trigger_object_draw != None:
            (name,unique_id) = self.trigger_object_draw
            ContextManager().get_room().triggerObjectDraw(name,unique_id)
        if self.action_sequence_after_movement != None:
            if movement_twice:
                ContextManager().get_action_manager().execute_action_sequence(self.action_sequence_after_movement2)
            else:
                ContextManager().get_action_manager().execute_action_sequence(self.action_sequence_after_movement)

    def move_picture(self):
        if self.movement_vector==None:
            return
        self.state = "moved"
        if self.draw_frame:
            (a,b,c) = self.shift_coordinates
            if self.movement_vector[0]=="x":
                a+=self.movement_vector[1]
            elif self.movement_vector[0]=="y":
                b+=self.movement_vector[1]
            elif self.movement_vector[0]=="z":
                c+=self.movement_vector[1]
            self.shift_coordinates = (a,b,c)                    
        else:
            (a,b)=self.pic_move_coord
            if self.room_state.object_is_moved("picture",self.unique_id): # if moved already, move twice
                if self.movement_vector2[0]=="x":
                    a+=self.movement_vector2[1]
                elif self.movement_vector2[0]=="y":
                    b+=self.movement_vector2[1]
            else:
                if self.movement_vector[0]=="x":
                    a+=self.movement_vector[1]
                elif self.movement_vector[0]=="y":
                    b+=self.movement_vector[1]
            self.pic_move_coord = (a,b)
