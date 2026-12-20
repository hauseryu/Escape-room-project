
from ast import In
import tkinter
from pathlib import Path
import queue
import os
import random

from src.escape_room.gui_utilities import graphics
from src.escape_room.toolbar import inventory
from src.escape_room.toolbar import player_panel
from src.escape_room.toolbar import chat_panel
from src.escape_room.application import globals
from src.escape_room.room import room_data
from src.escape_room.room.room_state import RoomState
from src.escape_room.room.room_coordinates import room_coord

from escape_room.objects.chair import Chair
from escape_room.objects.door import Door
from escape_room.objects.hotel_door import HotelDoor
from escape_room.objects.light import Light
from escape_room.objects.table import Table
from escape_room.objects.wardrobe import Wardrobe
from escape_room.objects.picture import Picture
from escape_room.objects.bookshelf import Bookshelf
from escape_room.objects.safe import Safe
from escape_room.objects.letter import Letter
from escape_room.objects.clock import Clock
from src.escape_room.objects.fireplace import Fireplace
from src.escape_room.objects.bench import Bench
from src.escape_room.objects.window import Window
from src.escape_room.objects.metal_cassette import MetalCassette
from src.escape_room.objects.pillar import Pillar
from src.escape_room.objects.carpet import Carpet
from src.escape_room.objects.chandelier import Chandelier
from src.escape_room.objects.reception_desk import ReceptionDesk
from src.escape_room.objects.key_shelf import KeyShelf
from src.escape_room.objects.lift_door import LiftDoor
from src.escape_room.objects.lift import Lift
from src.escape_room.objects.square import Square
from src.escape_room.objects.inventory_item import InventoryItem
from src.escape_room.toolbar.menu import Menu
from src.escape_room.application.context_manager import ContextManager

IMAGE_DIR = ContextManager().get_image_path()
FLOOR_TEXTURE = IMAGE_DIR / "weathered_brown_planks1.jpg"
WALL_TEXTURE = IMAGE_DIR / "woodchip_texture.jpg"

class Room(tkinter.Frame):
    
    # create frame Objekt and drawing area (canvas)
    def __init__(self,master, escape_app):
        super().__init__(master)

        # set GUI master
        self.master = master
        self.escape_app = escape_app

        # multiplayer and data transfer related coding
        # using queues, which are thread-safe (no danger of different threads accessing same queue)
        self.network_queue = queue.Queue() # communication for server events
        self.icon_queue = queue.Queue() # communication for icon events     
        self.chat_queue = queue.Queue() # communication of chat messages

        # bind network events to a processing event handler
        master.bind("<<NetworkEvent>>", self.on_network_event)
        master.bind("<<IconEvent>>", self.on_icon_event)
        master.bind("<<ChatEvent>>", self.on_message_event)
        self.goto_next_room = False

        # UI-related coding
        self.canvas_area = tkinter.Canvas(self,
                                          width=globals.canvas_width,
                                          height=globals.canvas_height)
        ContextManager().set_canvas(self.canvas_area)
        self.chat_panel = None
        self.player_panel = None
        self.canvas_area.pack()
        self.pack()
        # object-related coding
        self.room_state = RoomState()
        ContextManager().set_room_state(self.room_state)
        self.reset_objects()
        self.set_lift_floor = None

    # reset objects to initial state
    def reset_objects(self):
        # object-related coding
        self.key = []
        self.bookshelf = []
        self.wardrobe = []
        self.chair = []
        self.table = []
        self.door = []
        self.light = []
        self.picture = []
        self.safe = []
        self.letter = []
        self.clock = []
        self.figure = []
        self.revolver = []
        self.bench = []
        self.fireplace = []
        self.magnifier = []
        self.book = []
        self.water_glass = []
        self.window = []
        self.poker = []
        self.metal_cassette = []
        self.diamond = []
        self.coin = []
        self.magnet = []
        self.hotel_door = []
        self.pillar = []
        self.reception_desk = []
        self.carpet = []
        self.chandelier = []
        self.key_shelf = []
        self.lift_door = []
        self.lift = []
        self.square = []
        ContextManager().set_clock(self.clock)

        for door in self.door:
            door.is_open = False        

    # initialize room with all relevant settings
    def init_room(self,game_client,room_data = room_data.secret_room,next_room=False): # start_room
        if not next_room:
            self.player_name = None
            self.player_icon_number = None
            self.role = ""
        self.game_client = game_client
        # get room data that determines the room layout + objects
        self.room_data = room_data
        # keep room state in own object
        self.room_state.add_room(self.room_data["room_name"])
        self.room_state.set_current_room(self.room_data["room_name"])
        ContextManager().set_room(self)
        if not next_room:
            self.next_room = None

        # UI-related coding
        self.coordinates = []
        
        # room coordinates in 3D space (x, y, z)
        room_coord_name = self.room_data["room_coordinates"]
        self.room_coordinates = room_coord[room_coord_name]["coord"]
        self.vanishing_point = room_coord[room_coord_name]["vanishing_point"]
        graphics.set_vanishing_point(self.vanishing_point)
        self.image_path = ContextManager().get_image_path()
        if not next_room:
            self.inventory = inventory.Inventory()
            ContextManager().set_inventory(self.inventory)
            self.inventory.repo.load_inventory()
        if self.player_panel == None:
            self.player_panel = player_panel.PlayerPanel(self.master, self.image_path,
                                                        icon_queue=self.icon_queue,
                                                        gui_master=self.master)
        if self.chat_panel == None:
            self.chat_panel = chat_panel.ChatPanel(self.master, 
                                                message_queue=self.chat_queue,
                                                gui_master=self.master)
        self.menu = Menu(self, self.escape_app)

        # process roles
        try:
            # determine own role based on random
            roles = self.room_data["role"]
            free_roles = self.player_panel.get_free_roles(roles)
            number_roles = len(free_roles)
            random_role = random.randint(1,number_roles)
            self.role = free_roles[random_role-1]
            self.player_panel.update_current_player(self.player_name,
                                                    globals.icon_mapping.get(self.player_icon_number, "playerpic_running_man.png"),
                                                    self.role)
            self.game_client.role = self.role
            ContextManager().set_role(self.role)
            action_type = "update_player_list"
            self.game_client.send_action(action_type) # all players need to know the role assignment
        except: # in case no roles are defined for the room, just pass on
            pass

        # create doors
        try:
            for index,door in enumerate(self.room_data["door"]):
                obj = Door(room_data,index,
                        next_room_callback=self.next_room_callback,player_name=self.player_name,                       
                        room_state=self.room_state)
                self.door.append(obj)        
        except KeyError: pass
        # create hotel doors
        try: 
            for index,hotel_door in enumerate(self.room_data["hotel_door"]):
                obj = HotelDoor(room_data,index,self.room_state,next_room_callback=self.next_room_callback)
                self.hotel_door.append(obj)   
        except KeyError: pass
        # create lights
        try: 
            for index,light in enumerate(self.room_data["light"]):
                obj = Light(self.room_data,index,room_state=self.room_state)
                self.light.append(obj)            
        except KeyError: pass
        # create windows
        try: 
            for index,window in enumerate(self.room_data["window"]):
                coord = self.room_data["window"][index][0] # get window coordinates (first element in list)
                shift_coord = (coord[0]-0,coord[1]-1,coord[2]-1.8)
                obj = Window(shift_coordinates=shift_coord)
                self.window.append(obj)
        except KeyError: pass
        # create tables 
        try: 
            for index,table in enumerate(self.room_data["table"]):
                obj = Table(room_data,index,self.room_state)
                self.table.append(obj)
        except KeyError: pass
        # create chairs
        try: 
            for index,chair in enumerate(self.room_data["chair"]):
                obj = Chair(room_data,index,self.room_state)
                self.chair.append(obj)        
        except KeyError: pass
        # create keys
        try: 
            for index,key in enumerate(self.room_data["key"]):        
                obj = InventoryItem.create("key",room_data,index,
                                    self.inventory,self.room_state,
                                    sound="grab_key.wav")
                if obj!=None:
                    self.key.append(obj)
        except KeyError: pass
        #create safes
        try: 
            for index,safe in enumerate(self.room_data["safe"]):
                obj = Safe(room_data,index,self.room_state)
                self.safe.append(obj)
        except KeyError: pass
        # create pictures
        try: 
            for index,picture in enumerate(self.room_data["picture"]):
                obj = Picture(room_data,index,IMAGE_DIR,self.room_state,self.next_room_callback)
                self.picture.append(obj)
        except KeyError: pass
        # create bookshelves
        try: 
            for index,bookshelf in enumerate(self.room_data["bookshelf"]):
                obj = Bookshelf(room_data,index)
                self.bookshelf.append(obj)
        except KeyError: pass
        # create wardrobes
        try:
            for index,wardrobe in enumerate(self.room_data["wardrobe"]):
                obj = Wardrobe(room_data,index,self.room_state)
                self.wardrobe.append(obj)
        except KeyError: pass
        # create clocks
        try:
            for index,clock in enumerate(self.room_data["clock"]):
                obj = Clock(room_data,index,self.canvas_area, time=1)
                self.clock.append(obj)
            ContextManager().set_clock(self.clock)        
        except KeyError: pass
        # create fireplaces
        try:
            for index,fireplace in enumerate(self.room_data["fireplace"]):
                obj = Fireplace(room_data,index,self.room_state)
                self.fireplace.append(obj)
        except KeyError: pass
        # create diamond
        try:
            for index,diamond in enumerate(self.room_data["diamond"]):
                obj = InventoryItem.create("diamond",room_data,index,
                                    self.inventory,self.room_state, resize_room=(30, 50), resize_inventory=(50, 70))
                if obj!=None:
                    self.diamond.append(obj)
        except KeyError: pass
        # create metal cassette
        try:
            for index,cassette in enumerate(self.room_data["metal_cassette"]):
                obj = MetalCassette(room_data,index,self.room_state)
                self.metal_cassette.append(obj)        
        except KeyError: pass
        # create revolver
        try:
            for index,revolver in enumerate(self.room_data["revolver"]):    
                obj = InventoryItem.create("revolver",room_data,index,
                                    self.inventory,self.room_state, resize_inventory=(50, 25))
                if obj!=None:
                    self.revolver.append(obj)
        except KeyError: pass
        # create magnifier
        try:
            for index,magnifier in enumerate(self.room_data["magnifier"]):
                obj = InventoryItem.create("magnifier",room_data,index,
                                    self.inventory,self.room_state, resize_inventory=(100, 50))
                if obj!=None:
                    self.magnifier.append(obj)
        except KeyError: pass
        # create books
        try:
            for index,book in enumerate(self.room_data["book"]):
                obj = InventoryItem.create("book",room_data,index,
                                    "book.png",self.inventory,self.room_state, resize_inventory=(50, 50))
                if obj!=None:
                    self.book.append(obj)
        except KeyError: pass
        # create glass of water
        try:
            for index,water_glass in enumerate(self.room_data["water_glass"]):
                obj = InventoryItem.create("water_glass",room_data,index,
                                    self.inventory,self.room_state, resize_room=(50, 100), resize_inventory=(40, 80))
                if obj!=None:
                    self.water_glass.append(obj)
        except KeyError: pass
        # create poker
        try:
            for index,poker in enumerate(self.room_data["poker"]):
                obj = InventoryItem.create("poker",room_data,index,
                                    self.inventory,self.room_state, resize_room=(70, 130), resize_inventory=(40, 80))
                if obj!=None:
                    self.poker.append(obj)
        except KeyError: pass
        # create coin
        try:
            for index,coin in enumerate(self.room_data["coin"]):
                obj = InventoryItem.create("coin",room_data,index,
                                    self.inventory,self.room_state, resize_room=(101, 75), resize_inventory=(40, 80))
                if obj!=None:
                    self.coin.append(obj)
        except KeyError: pass
        # create magnet
        try:
            for index,magnet in enumerate(self.room_data["magnet"]):
                obj = InventoryItem.create("magnet",room_data,index, # orig size: 219, 108
                                    self.inventory,self.room_state, resize_room=(54, 27), resize_inventory=(40, 80))
                if obj!=None:
                    self.magnet.append(obj)
        except KeyError: pass
        # create benchs
        try:
            for index,bench in enumerate(self.room_data["bench"]):
                obj = Bench(room_data,index,self.canvas_area,self.room_state)
                self.bench.append(obj)
        except KeyError: pass
        # create pillars
        try:
            for index,pillar in enumerate(self.room_data["pillar"]):
                obj = Pillar(room_data,index)
                self.pillar.append(obj)
        except KeyError: pass
        # create reception desk
        try:
            for index,reception_desk in enumerate(self.room_data["reception_desk"]):
                obj = ReceptionDesk(room_data,index)
                self.reception_desk.append(obj)
        except KeyError: pass
        # create carpets
        try:
            for index,carpet in enumerate(self.room_data["carpet"]):
                obj = Carpet(room_data,index)
                self.carpet.append(obj)
        except KeyError: pass
        # create chandeliers
        try:
            for index,chandelier in enumerate(self.room_data["chandelier"]):
                obj = Chandelier(room_data,index)
                self.chandelier.append(obj)
        except KeyError: pass        
        # create key shelf
        try:
            for index,key_shelf in enumerate(self.room_data["key_shelf"]):
                obj = KeyShelf(room_data,index,self.room_state)
                self.key_shelf.append(obj)
        except KeyError: pass
        # create lift door
        try:
            for index,lift_door in enumerate(self.room_data["lift_door"]):
                obj = LiftDoor(room_data,index,self.room_state,next_room_callback=self.next_room_callback)
                self.lift_door.append(obj)
        except KeyError: pass
        # create square
        try:
            for index,square in enumerate(self.room_data["square"]):
                obj = Square(room_data,index)
                self.square.append(obj)
        except KeyError: pass
        # create lift 
        try:
            for index,lift in enumerate(self.room_data["lift"]):
                obj = Lift(room_data,index,self.room_state,next_room_callback=self.next_room_callback,
                           set_lift_floor=self.set_lift_floor)
                self.lift.append(obj)
        except KeyError: pass

        # create figures
        # check for state if figure has appeared
        if self.figure == []:
            self.figure = self.room_state.get_objects("figure")
        # create letters
        try:
            for index,letter in enumerate(self.room_data["letter"]):
                obj = Letter.create(room_data,index,self.canvas_area)
                if obj != None:
                    self.letter.append(obj)   
        except KeyError: pass

        # pass over player data to the room object
        self.update_player_data(self.player_name,self.player_icon_number)

        # create the canvas area and draw the start screen
        self.canvas_area.pack()        

    def update_player_data(self,player_name,player_icon_number):
        # player name + icon
        self.player_name = player_name
        ContextManager().set_player_name(player_name)
        self.player_icon_number = player_icon_number
        # inform chat panel
        self.chat_panel.player_name = player_name
        # set ownership of key
        for key in self.key:
            key.object_owner = self.player_name
        for door in self.door:
            door.player_name = self.player_name
        for magnifier in self.magnifier:
            magnifier.object_owner = self.player_name        
        for revolver in self.revolver:
            revolver.object_owner = self.player_name
        for water_glass in self.water_glass:
            water_glass.object_owner = self.player_name
        for book in self.book:
            book.object_owner = self.player_name
        for poker in self.poker:
            poker.object_owner = self.player_name
        for diamond in self.diamond:
            diamond.object_owner = self.player_name
        for coin in self.coin:
            coin.object_owner = self.player_name
        for magnet in self.magnet:
            magnet.object_owner = self.player_name

    # draw the room using world coordinates
    def draw_room(self):
        # draw room layout
        shift_coord = graphics.shift_coordinates(self.room_coordinates[0][1],self.room_data["room"])
        for polygon in self.room_coordinates:
            # in case a tuple defines multiple attributes....
            if type(polygon[0]) == tuple:
                (color,texture) = polygon[0]
            else:
                color = polygon[0]
                texture = WALL_TEXTURE # use wall texture as default
            # draw the floor and walls with textures
            graphics.draw_textured_polygon(self.canvas_area, polygon, texture, color,
                                        shift_coordinates=shift_coord)

        # draw the lift
        for lift in self.lift:
            lift.draw(self.canvas_area)

        # draw the square
        for square in self.square:
            square.draw(self.canvas_area)

        # draw the doors
        for index,door in enumerate(self.door):
            door.draw(self.canvas_area, globals.canvas_width, globals.canvas_height)

        # draw the hotel doors
        for index,hotel_door in enumerate(self.hotel_door):
            hotel_door.draw(self.canvas_area)

        # draw the lights
        for light in self.light:
            light.draw(self.canvas_area)

        # draw the chandeliers
        for chandelier in self.chandelier:
            chandelier.draw(self.canvas_area)
        
        # draw the windows
        for window in self.window:
            window_corners = []
            for sky_coordinate in window.sky_coordinates:
                (window_x, window_y, window_z) = sky_coordinate
                x_corner, y_corner = graphics.compute_2d_coordinates(window_x, window_y, window_z, globals.canvas_width, globals.canvas_height, window.shift_coordinates)
                window_corners.append((x_corner, y_corner))
            window.draw_sky(self.canvas_area, window_corners)
            graphics.draw(self.canvas_area,window.window_coordinates,shift_coordinates=window.shift_coordinates)

        # draw the pillars
        for pillar in self.pillar:
            pillar.draw(self.canvas_area)

        # draw the safes (should be behind the pictures, so that the player can see the picture first)
        for safe in self.safe:
            safe.draw(self.canvas_area)

        # draw the pictures (after the safes, so that the player can see the picture first)
        for picture in self.picture:
            picture.draw(self.canvas_area, tag="picture")

        # draw the carpets
        for carpet in self.carpet:
            carpet.draw(self.canvas_area)

        # draw the table
        for table in self.table:
            table.draw(self.canvas_area)

        # draw the pictures
        for picture in self.picture:
            picture.draw(self.canvas_area, tag="picture")

        # draw the fireplaces
        for fireplace in self.fireplace:
            fireplace.draw(self.canvas_area, self.inventory, self.player_name, self.metal_cassette)

        # draw metal cassettes
        for cassette in self.metal_cassette:
            cassette.draw(self.canvas_area, self.inventory, self.player_name)

        # draw the diamond
        for diamond in self.diamond:
            diamond.draw(self.canvas_area)

        # draw the poker
        for poker in self.poker:
            poker.draw(self.canvas_area)

        # draw the chair
        for chair in self.chair:
            chair.draw(self.canvas_area)

        # draw the bookshelves
        for bookshelf in self.bookshelf:
            bookshelf.draw(self.canvas_area)
        
        # draw the wardrobes
        for wardrobe in self.wardrobe:
            wardrobe.draw(self.canvas_area)

        # draw the clocks
        for clock in self.clock:
            clock.draw()

        # draw the key
        for key in self.key:
            key.draw(self.canvas_area)
            
        # draw the revolver
        for revolver in self.revolver:
            revolver.draw(self.canvas_area)
            
        # draw the magnifier
        for magnifier in self.magnifier:
            magnifier.draw(self.canvas_area)

        # draw the books
        for book in self.book:
            book.draw(self.canvas_area)

        # draw the glass of water
        for water_glass in self.water_glass:
            water_glass.draw(self.canvas_area)

        # draw the coin
        for coin in self.coin:
            coin.draw(self.canvas_area)

        # draw the magnet
        for magnet in self.magnet:
            magnet.draw(self.canvas_area)            

        # draw the benchs
        for bench in self.bench:
            bench.draw()

        # draw the lift door
        for lift_door in self.lift_door:
            lift_door.draw(self.canvas_area)

        # draw the key shelf
        for key_shelf in self.key_shelf:
            key_shelf.draw(self.canvas_area)

        # draw the reception desk
        for reception_desk in self.reception_desk:
            reception_desk.draw(self.canvas_area)        

        # trigger action sequences
        try: 
            for action_sequence in self.room_data["action_sequence"]:
                ContextManager().get_action_manager().execute_action_sequence(action_sequence)
        except: pass

        # draw the figures (persons etc.)
        for figure in self.figure:
            figure.draw_image(self.canvas_area)

        # draw the letter
        for letter in self.letter:
            letter.draw(self.canvas_area)

        # draw top bar (inventory, player panel etc.)
        self.draw_top_bar()

    def draw_top_bar(self):

        # draw the inventory
        self.inventory.draw(self.canvas_area)

        # draw player frame
        self.panel_canvas_id = self.canvas_area.create_window(
            355, 1,                   # X and Y coordinates inside the canvas
            window=self.player_panel,  # The frame object to embed
            anchor="nw",               # Top-left corner alignment
            width=900,                 # Optional: Explicitly force width
            height=202                 # Optional: Explicitly force height
        )        
        self.player_panel.update_current_player(self.player_name, 
                                                globals.icon_mapping.get(self.player_icon_number, "playerpic_running_man.png"),
                                                self.role)
        # draw chat frame
        self.chat_panel_canvas_id = self.canvas_area.create_window(
            355+900, 1,                   # X and Y coordinates inside the canvas
            window=self.chat_panel,  # The frame object to embed
            anchor="nw",               # Top-left corner alignment
            width=600,                 # Optional: Explicitly force width
            height=202                 # Optional: Explicitly force height
        )        
                # draw chat frame
        self.menu_canvas_id = self.canvas_area.create_window(
            355+900+600, 1,                   # X and Y coordinates inside the canvas
            window=self.menu,  # The frame object to embed
            anchor="nw",               # Top-left corner alignment
            width=150,                 # Optional: Explicitly force width
            height=202                 # Optional: Explicitly force height
        )     
        
    def handle_door_click(self, event):
        for door in self.door:
            if door.handle_click(self.canvas_area, event, self.inventory.getSelectedObject()):
                self.draw_room()
                if self.goto_next_room:
                    self.canvas_area.after(1000, self.execute_room_switch) # wait 1 second before entering next room...
                break

    def next_room_callback(self,next_room,exec_room_switch=False,set_lift_floor=None):
        self.goto_next_room = True
        self.next_room = next_room
        self.set_lift_floor = set_lift_floor
        if exec_room_switch:
            self.canvas_area.after(1000, self.execute_room_switch) # wait 1 second before entering next room...

    def execute_room_switch(self):
        print("[GAME]: room switch")
        self.goto_next_room = False # reset the room switch attribute
        self.canvas_area.delete("all")
        self.room_data = room_data.all_rooms[self.next_room]
        self.reset_objects()
        self.init_room(self.game_client,room_data=self.room_data,next_room=True)
        self.draw_room()

    def add_figure(self,figure):
        self.figure.append(figure)
        self.room_state.set_object("figure",figure)

    def remove_figure(self,figure_name):
        for index,figure in enumerate(self.figure):
            if figure.figure_name == figure_name:
                del self.figure[index]
                self.room_state.remove_object("figure",figure)
                break

    def get_figure(self,figure_name):
        for figure in self.figure:
            if figure.figure_name == figure_name:
                return figure
        return None

    def get_letter(self,unique_id):
        for letter in self.letter:
            if letter.unique_id == unique_id:
                return letter
        return None
    
    def removeObject(self,object):
        if object.name == "key": object_list = self.key
        elif object.name == "revolver": object_list = self.revolver
        elif object.name == "water_glass": object_list = self.water_glass
        elif object.name == "magnifier": object_list = self.magnifier
        elif object.name == "book": object_list = self.book
        elif object.name == "letter": object_list = self.letter
        elif object.name == "poker": object_list = self.poker
        elif object.name == "diamond": object_list = self.diamond
        elif object.name == "coin": object_list = self.coin
        elif object.name == "magnet": object_list = self.magnet
        for index,item in enumerate(object_list):
            if item == object:
                del object_list[index]
                break

    def addObject(self,object):
        if object.name == "letter": self.letter.append(object)

    def getObjectList(self,name):
        return vars(self).get(name)

    def triggerObjectDraw(self,name,unique_id):
        obj_list = self.getObjectList(name)
        for obj in obj_list:
            if obj.unique_id == unique_id:
                obj.draw(self.canvas_area)

    # Event processing (based on kind of event: network event, GUI event, chat event)
    def on_network_event(self, event):
        """is called as soon as the network thread fires a signal."""

        # in case of normal GUI events, leave immediately
        if str(event.type) != "VirtualEvent" and str(event.type) != "35":
            return
        
        try:
            # as an event was triggered, there should be something in the queue
            while True:
                event_data = self.network_queue.get_nowait()
                if not isinstance(event_data, dict):
                    print(f"[WARNING] Alien objekt in network queue was ignored: {type(event_data)}")
                    continue  # jump to next element in queue       
                event_type = event_data.get("action")
                
                if event_type == "player_list":
                    players = event_data.get("players", [])
                    print(f"[GUI Event] event-based update of player list: {players}")
                    connected_players = [
                        {
                            "name": player["name"], 
                            "icon": globals.icon_mapping.get(player["icon"], "playerpic_running_man.png"), # 2nd option: fallback
                            "role": player["role"]
                        } 
                        for player in players
                        if player["name"] != self.player_name
                    ]
                    self.player_panel.update_players_list(connected_players)
                    
                elif event_type == "inventory_received": 
                    inventory = event_data.get("inventory")
                    player = event_data.get("from")
                    object_id = event_data.get("object_id")
                    owner = event_data.get("owner")
                    print(f"[GUI Event] event-based passing of inventory {inventory},",
                           f"owner {owner} from player {player}")

                    object = InventoryItem(inventory,None,None,self.inventory,self.room_state,
                                        unique_id=object_id,resize_inventory_flag=True)
                    object.object_owner = owner
                    self.inventory.addObject(inventory,object_id,object.object_owner,object)
                    # draw the key and inventory
                    object.draw(self.canvas_area) # draw key into inventory

                elif event_type == "chatbot_answer":
                    text = event_data.get("message")
                    start_flag = event_data.get("start_flag", False)
                    print(f"[GUI Event] received chatbot answer: {text}, start_flag={start_flag}")
                    curr_speech_bubble = ContextManager().get_current_speech_bubble()
                    if curr_speech_bubble != None:
                        if start_flag:
                            curr_speech_bubble.delete_text_area()  # clear text area if this is the start of a new answer
                        # write word fragment to end of text field and scroll automatically
                        curr_speech_bubble.add_word_to_text_area(text)

                elif event_type == "chatbot_answer_simple":
                    text = event_data.get("message")
                    print(f"[GUI Event] received chatbot answer (simple mode): {text}")
                    callback = ContextManager().get_chatbot_callback()
                    if callback is not None:
                        callback(text)  # call the callback function with the received text

                elif event_type == "chat_message":
                    print("[GUI Event] received chat message")
                    text = event_data.get("text")
                    sent_from = event_data.get("sent_from")
                    self.chat_panel.append_message(sent_from,text)

        except queue.Empty:
            pass

    def on_icon_event(self, event):
        # as an event was triggered, there should be something in the queue
        parameter_container = {}
        event_data = self.icon_queue.get_nowait()
        parameter_container["event_data"]=event_data
        event_type = event_data.get("action")
        parameter_container["event_type"]=event_type
        """is called when a player icon is clicked."""        
        if event_type == "send_inventory":
            (object,object_id,object_owner) = self.inventory.getSelectedObject()
            if object == None: # if nothing is selected, we quit
                return
            parameter_container["object_id"]=object_id
            parameter_container["object_owner"]=object_owner
            inventory = event_data.get("inventory")
            player_name = event_data.get("player_name")
            print(f"[GUI Event] received send_inventory event for inventory {inventory},",
                   f"owner {object_owner} for player {player_name}")
            self.game_client.send_action(event_type,parameter_container=parameter_container)
            # remove key image from canvas
            self.inventory.remove_inventory_pictures()
            # remove from inventory
            self.inventory.delObject(object,object_id,object_owner)
            self.inventory.redraw_inventory()
        """is called when player talks in a dialogue"""  
        if event_type == "send_chatbot_message":
            print(f"[GUI Event] received send_chatbot_message event")
            parameter_container["player_name"]=self.player_name # server is to sent message to own player
            self.game_client.send_action(event_type,parameter_container=parameter_container)
        if event_type == "send_chatbot_message_simple":
            print(f"[GUI Event] received send_chat_message_simple event")
            parameter_container["event_data"]=event_data 
            self.game_client.send_action(event_type,parameter_container=parameter_container)
        
    def on_message_event(self, event):
        """Event handler triggered automatically when a new chat item lands in the queue."""
        print("[ROOM] <<ChatEvent>> received! Processing queue items...")
        
        # Empty the queue safely using block=False
        while True:
            try:
                next_chat_payload = self.chat_queue.get(block=False)
                
                # Forward to your network EscapeClient
                print(f"[ROOM] Forwarding payload to client: {next_chat_payload}")
                self.game_client.send_action(action_type="chat_message", json_payload=next_chat_payload)
                
                self.chat_queue.task_done()
                
            except queue.Empty:
                # Break out when the queue is completely empty
                break

