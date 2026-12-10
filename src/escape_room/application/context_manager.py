from pathlib import Path

# note: ContextManager has static methods. If used as object, it implements a singleton
class ContextManager():

    _instance = None # singleton instance

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls) # superclass object handles object creation
        return cls._instance

    def __init__(self):
        # make sure that only once objects are initialized
        if not hasattr(self, "initialized"):
            self.clock = None
            self.canvas = None
            self.initialized = True
            self.action_manager_factory = None
            self.room = None
            self.chatbot_client = None
            self.escape_app = None
            self.room_state = None
            self.inventory = None
            self.player_name  = None
            self.current_speech_bubble = None
            self.current_dialog = None
            self.chatbot_callback = None
            self.correct_room_number = None
            self.door_unique_id = None
            
    @staticmethod
    def get_image_path() -> Path:
        image_path = Path(__file__).resolve().parent.parent / "assets" / "images"
        return image_path

    @staticmethod
    def get_sound_path() -> Path:
        sound_path = Path(__file__).resolve().parent.parent / "assets" / "sounds"
        return sound_path

    @staticmethod
    def get_model_path() -> Path:
        sound_path = Path(__file__).resolve().parent.parent.parent / "chatbot"
        return sound_path

    # action manager access
    def get_action_manager(self):        
        return self.action_manager_factory()

    def set_action_manager_factory(self,action_manager_factory):
        self.action_manager_factory = action_manager_factory

    # chatbot client access
    def get_chatbot_client(self):
        return self.chatbot_client
    
    def set_chatbot_client(self,chatbot_client):
        self.chatbot_client = chatbot_client

    # clock object set/get
    def set_clock(self,clock):
        self.clock = clock

    def get_clock(self):
        return self.clock

    # lift door object set/get
    def set_lift_door(self,lift):
        self.lift_door = lift

    def get_lift_door(self):
        return self.lift_door

    # lift object set/get
    def set_lift(self,lift):
        self.lift = lift

    def get_lift(self):
        return self.lift

    # canvas set/get
    def set_canvas(self,canvas):
        self.canvas = canvas

    def get_canvas(self):
        return self.canvas

    # room
    def set_room(self,room):
        self.room = room

    def get_room(self):
        return self.room

    # escape_app
    def set_escape_app(self,escape_app):
        self.escape_app = escape_app
        
    def get_escape_app(self):
        return self.escape_app
    
    # room_state
    def set_room_state(self,room_state):
        self.room_state = room_state
        
    def get_room_state(self):
        return self.room_state

    def set_inventory(self,inventory):
        self.inventory = inventory

    def get_inventory(self):
        return self.inventory

    def set_player_name(self,player_name):
        self.player_name = player_name

    def get_player_name(self):
        return self.player_name

    def set_role(self,role):
        self.role = role

    def get_role(self):
        return self.role

    def set_current_speech_bubble(self,speech_bubble):
        self.current_speech_bubble = speech_bubble

    def get_current_speech_bubble(self):
        return self.current_speech_bubble

    def set_current_dialog(self,dialog):
        self.current_dialog = dialog

    def get_current_dialog(self):
        return self.current_dialog

    def set_chatbot_callback(self,callback):
        self.chatbot_callback = callback

    def get_chatbot_callback(self):
        return self.chatbot_callback

    def set_next_room_callback(self,callback):
        self.next_room_callback = callback

    def get_next_room_callback(self):
        return self.next_room_callback

    def set_check_string(self,check_string):
        self.check_string = check_string

    def get_check_string(self):
        return self.check_string

    def set_correct_room_number(self,room_number):
        self.correct_room_number = room_number  

    def get_correct_room_number(self):
        return self.correct_room_number

    def set_door_unique_id(self,door_unique_id):
        self.door_unique_id = door_unique_id

    def get_door_unique_id(self):
        return self.door_unique_id