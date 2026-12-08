import tkinter
from src.escape_room.application.context_manager import ContextManager

class SpeechBubble:

    def __init__(self,bubbles,choices=None,evaluate_choices_callback=None,evaluate_choices_param=None):
        self.current_bubble = None
        self.bubbles = bubbles
        self.choices = choices
        self.evaluate_choices_callback = evaluate_choices_callback
        self.evaluate_choices_param = evaluate_choices_param
        self.callback = None
        self.text_area = None

    def show_bubble(self, canvas, position=None, skip_overlay=False, entry_field=False, button_text=None, action_data=None, 
                    callback=None, callback_arg=None, action_sequence=None):

            self.current_bubble = 0
            self.callback = callback
            self.callback_arg = callback_arg
            self.action_sequence = action_sequence
            if entry_field:
                code_entry = self.draw_bubble(canvas, position, skip_overlay, entry_field, button_text,action_data)
            else:
                self.draw_bubble(canvas, position, skip_overlay, entry_field, button_text,action_data)

            # keyboard navigation
            canvas.focus_set()
            if len(self.bubbles) > 1:
                canvas.bind("<Left>", self.previous_bubble)
                canvas.bind("<Right>", self.next_bubble)
            canvas.bind("<Escape>", lambda e: self.close_bubble(canvas))
            if entry_field:
                return code_entry

    def draw_bubble(self, canvas, position=None, skip_overlay=False, entry_field=False, button_text=None, action_data=None):

        w = canvas.winfo_width()
        h = canvas.winfo_height()

        # dark overlay
        if not skip_overlay:
            canvas.create_rectangle(
                0,
                0,
                w,
                h,
                fill="black",
                stipple="gray50",
                tags="bubble"
            )

        # pergament
        margin_x = w * 0.2

        if position == "bottom":
            top = h * 0.15 + 700
        elif position == "top":
            top = h * 0.1 + 90
        else:
            top = h * 0.15 + 100
        if position == "top":
            bottom = h - 250
        else:
            bottom = h - 50

        canvas.create_rectangle(
            margin_x,
            top,
            w - margin_x,
            bottom,
            fill="#d8c3a5",
            outline="#7a5230",
            width=4,
            tags="bubble bubble_content"
        )
        
        arrow_space = 130

        text_x = margin_x + arrow_space
        text_y = top + 30

        text_width = w - 2 * margin_x - 2 * arrow_space

        # current bubble text
        self.text_area = canvas.create_text(
            text_x,
            text_y,
            text=self.bubbles[self.current_bubble],
            width=text_width,
            font=("Times New Roman", 27),
            justify="left",
            anchor="nw",
            fill="#3b281b",
            tags="bubble bubble_content"
        )

        # entry field?
        if entry_field:
            code_entry = tkinter.Entry(
                canvas, 
                font=("Arial", 20), 
                justify="center", 
                width=30,
                bg="#f3ebd9",
                fg="#3b281b"
            )        
            center_x = (margin_x + w-margin_x) / 2
            center_y = (top + bottom) / 2               
            # embed input field into canvas
            canvas.create_window(
                center_x, 
                center_y, 
                window=code_entry,  
                anchor="center",    # center input field into middle
                tags="bubble bubble_content"
            )

        if button_text!=None:
            button = tkinter.Button(
                canvas, 
                text=button_text, 
                font=("Arial", 20), 
                justify="right", 
                width=10,
                bg="#f3ebd9",
                fg="#3b281b",
                command=lambda: self.on_button_click(canvas, action_data))
            right_x = w - margin_x - 30
            center_y = (top + bottom) / 2           
            # embed input field into canvas
            canvas.create_window(
                right_x, 
                center_y, 
                window=button,  
                anchor="e",    # button on right side
                tags="bubble"
            )

        arrow_offset = 70

        # left arrow
        if self.current_bubble > 0 and len(self.bubbles)>1:
            canvas.create_text(
                margin_x + arrow_offset,
                h / 2,
                text="←",
                font=("Arial", 35, "bold"),
                fill="#5c3b20",
                tags="bubble previous"
            )

        # right arrow
        if (self.current_bubble < len(self.bubbles) - 1) and len(self.bubbles)>1:
            canvas.create_text(
                w - margin_x - arrow_offset,
                h / 2,
                text="→",
                font=("Arial", 35, "bold"),
                fill="#5c3b20",
                tags="bubble next"
            )

        # Display "1 / 3"
        if len(self.bubbles)>1:
            canvas.create_text(
                w / 2,
                bottom - 35,
                text=f"{self.current_bubble + 1} / {len(self.bubbles)}",
                font=("Times New Roman", 18),
                fill="#3b281b",
                tags="bubble bubble_content"
            )

        # Close
        canvas.create_text(
            w - margin_x - 30,
            top + 30,
            text="✕",
            font=("Arial", 20, "bold"),
            fill="#5c3b20",
            tags="bubble bubble_close"
        )

        # Choices
        if self.choices != None:
            offset_choices = len(self.choices) * 50
            for index, choice in enumerate(self.choices):
                tag = "choice" + str(index)
                canvas.create_text(
                    text_x + 20,
                    bottom - 60 - offset_choices + index * 50,
                    text=choice[0], # get choice text
                    anchor="nw",  # draw arranged to left based on x point
                    justify="left",
                    width=text_width,
                    font=("Times New Roman", 30),
                    fill="#6825b6",
                    tags=(tag,"bubble")
                )   
                canvas.tag_bind(
                    tag,
                    "<Button-1>",
                    lambda e, t=tag: self.bubble_choice(e, canvas, t)
                )
                #  mouse enters text => change to hand symbol
                canvas.tag_bind(
                    tag,
                    "<Enter>",
                    lambda e: canvas.config(cursor="hand2")
                )
                # mouse leaves text => change pointer back to normal
                canvas.tag_bind(
                    tag,
                    "<Leave>",
                    lambda e: canvas.config(cursor="")
                )            

        # Click on X
        canvas.tag_bind(
            "bubble_close",
            "<Button-1>",
            lambda e: self.close_bubble(canvas)
        )

        if len(self.bubbles)>1:
            # Click on left arrow
            canvas.tag_bind(
                "previous",
                "<Button-1>",
                lambda e: self.previous_bubble(e, canvas)
            )

            # Click on right arrow
            canvas.tag_bind(
                "next",
                "<Button-1>",
                lambda e: self.next_bubble(e, canvas)
            )

            # Click on left/right side of the parchment
            canvas.tag_bind(
                "bubble_content",
                "<Button-1>",
                lambda e: self.click_bubble(e, canvas)
            )
        if entry_field:
            return code_entry

    def next_bubble(self, event, canvas=None):
        if canvas is None:
            canvas = event.widget

        if self.current_bubble < len(self.bubbles) - 1:
            self.current_bubble += 1
            self.draw_bubble(canvas)

    def previous_bubble(self, event, canvas=None):
        if canvas is None:
            canvas = event.widget

        if self.current_bubble > 0:
            self.current_bubble -= 1
            self.draw_bubble(canvas)

    def click_bubble(self, event, canvas):
        """Click on the left/right side of the bubble."""
        w = canvas.winfo_width()

        if event.x < w / 2:
            self.previous_bubble(event, canvas)
        else:
            self.next_bubble(event, canvas)

    def bubble_choice(self, event, canvas, tag):
        print("[DEBUG] choice selected:",tag)
        choice=int(tag[6:]) # get choice number
        self.close_bubble(canvas) # after selection close the bubble
        if self.evaluate_choices_callback != None:
            if self.evaluate_choices_param != None:
                self.evaluate_choices_callback(self.choices,choice,self.evaluate_choices_param) # call callback to further evaluate choice
            else:
                self.evaluate_choices_callback(self.choices,choice) # call callback to further evaluate the choice

    def on_button_click(self, canvas, action_data=None):
        print("[DEBUG] button clicked!")
        self.close_bubble(canvas)
        if action_data!=None:
            ContextManager().get_action_manager().execute_action_sequence(action_data)
        pass

    def close_bubble(self, canvas):
        canvas.delete("bubble")

        canvas.unbind("<Left>")
        canvas.unbind("<Right>")
        canvas.unbind("<Escape>")
        if self.callback != None:
            self.callback(self.callback_arg) # call single action as callback
        elif self.action_sequence!=None:
            ContextManager().get_action_manager().execute_action_sequence(self.action_sequence) # call registered action sequence

    def replace_bubble_text(self, canvas, new_text):
        self.bubbles[self.current_bubble] = new_text
        self.close_bubble(canvas)
        self.draw_bubble(canvas)

    def add_word_to_text_area(self,word):        
        if ContextManager().get_check_string() != None:
            if not hasattr(SpeechBubble.add_word_to_text_area, 'previous_word'):
                SpeechBubble.add_word_to_text_area.previous_word = ""
            if any(c.isdigit() for c in word): # check if the word contains any digits
                digit = ''.join(filter(str.isdigit, word)) # extract digit from word              
                if len(SpeechBubble.add_word_to_text_area.previous_word) > 0:
                    number_string = SpeechBubble.add_word_to_text_area.previous_word + digit
                    SpeechBubble.add_word_to_text_area.previous_word = ""
                    if str(ContextManager().get_check_string()) == number_string:
                        ContextManager().get_room_state().set_state_object("key_shelf", "key_shelf1", "active")
                else:
                    SpeechBubble.add_word_to_text_area.previous_word = digit                
        canvas = ContextManager().get_canvas()
        canvas.insert(self.text_area, "end", word)
        canvas.yview_moveto(1.0)
        canvas.tag_raise(self.text_area)       

    def delete_text_area(self):      
        canvas = ContextManager().get_canvas()
        canvas.itemconfig(self.text_area, text="")      
        canvas.tag_raise(self.text_area)        
        canvas.update_idletasks()     