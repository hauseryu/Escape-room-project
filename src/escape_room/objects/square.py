from src.escape_room.gui_utilities import graphics

class Square():
    def __init__(self, room_data, index):
        coord = room_data["square"][index][0] # get square coordinates (first element in list)
        shift_coord = (coord[0]-1,coord[1]-3,coord[2]-1)        
        self.shift_coordinates = shift_coord
        self.unique_id = room_data["square"][index][1] # unique identifier
        self.coordinates_square = [room_data["square"][index][2]]

    def draw(self,canvas):
        graphics.draw(canvas,self.coordinates_square,shift_coordinates=self.shift_coordinates,tag="square",object=self)

    def clicked(self, event, tag, object, canvas, world_coordinates):
        if tag=="square":
            print("[DEBUG] square clicked!")
