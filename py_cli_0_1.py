import tkinter as tk
from tkinter import Frame, Entry, Text, END
import shlex

class Gui():
    def __init__(self):


        # Usable commands
        # command:description
        self.command_map = {
            "help":"Display page one of usable commands",
            "print":self.print_this,
            "clear":self.clear
        }

        # Commands are used in the following format:
        # <command> "argumenmts"
        # Example: clear
        # No arguments needed, just command

        # Example 2 with arguments:
        # print "dsiplay this text"
        # command followed by arguments identified in double quotes

        # Example 3 with arguments and flags:
        # help "1" "-v"
        # command: help (show known commands), argument "1" (show only page 1), flag "-d" (include description)




        self.master = tk.Tk()
        self.master.geometry("600x400") # Set a reasonable size
        self.frame = Frame(self.master)
        
        # 1. THE HISTORY SCREEN (Text Widget)
        # We make this the big screen where "new lines" go
        self.history = Text(self.frame, 
                            height=20, 
                            width=70, 
                            bg="black", 
                            fg="#00FF00") # Hacker green text
        
        # 2. THE INPUT LINE (Entry Widget)
        self.cli = Entry(self.frame, 
                         bg="black", 
                         fg="white", 
                         insertbackground="white") # White cursor

    def __call__(self):
        self.frame.pack(fill="both", expand=True)
        
        # Pack history on top, cli on bottom
        self.history.pack(side="top", fill="both", expand=True)
        self.cli.pack(side="bottom", fill="x")

        # Focus the cursor on the input line automatically
        self.cli.focus_set()

        # Bind the Enter key
        self.cli.bind('<Return>', self.handle_enter)

        self.master.mainloop()

    def handle_enter(self, event):

        ###
        ### Handle formatting gui/user inputs
        ###
        # 1. Get the text from the Input line
        user_input = self.cli.get()
        
        # 2. Insert it into the History screen with a newline (\n)
        # "END" tells tkinter to put it at the very bottom
        self.history.insert(END, f"> {user_input}\n")
        
        # Optional: Auto-scroll to the bottom so you always see new commands
        self.history.see(END)

        self.parser(self.cli.get())

        # 3. Clear the Input line for the next command
        # Delete from index 0 to the END
        self.cli.delete(0, END)

    # Function to handle command request - match user input to known command
    # Ensure arguments and flags associated with a command are processed correctly
    # This acts as the parser
    def parser(self, command):
        # break up command into an iterable
        tokens = shlex.split(command)
        print(command)

        # command will always be the first section of the entry
        cmd = tokens[0]

        # remove command from tokens
        tokens = tokens[1:]

        # iterat through command list and package nicely into cmdlet
        if cmd in self.command_map:
            try:
                # We use the * asterisk to "unpack" the list
                # This sends 'hello world' as arg1, and '-v' as arg2
                self.command_map[cmd](*tokens)

            except TypeError as e:

                self.history.insert(END, f"Argument Error: {e}\n")

        else:
            self.history.insert(END, f"Unknown command: {cmd}\n")


    
    # Functions that are callable by user

    # Clear command - clear gui history
    def clear(self, *args):
        self.history.delete("1.0", tk.END)
        return
    
    # Display contents/print text to user

    ####### FLAG could be the deciding factor for reading it as a file or a string
    def print_this(self, file, flag):
        # Check if string to display is contained in a file
        # If so, read file and display text
        try:
            with open(file, 'r') as contents:
                self.history.insert(END, f"> {contents.read()}\n")

        # If not a file, simply display text
        except FileNotFoundError:
            self.history.insert(END, f"> {file}\n")
        
        print(flag)

# Run it
ositbaby = Gui()
ositbaby()