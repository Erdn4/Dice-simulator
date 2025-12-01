import tkinter as tk
import random
import pygame 
from pygame import mixer

# initialization of pygame modules
pygame.init()

# the function `random_number` selects a number 
# and returns it to `dice_value`
def random_number():
    number= random.randint(1,6)
    dice_value.set(str(number))

    # cube sound
    mixer.music.load("Sound\dice-142528.mp3")
    mixer.music.play()
    
# GUI `Dice simulator` 
root = tk.Tk()
root.title("Dice simulator")
root.geometry("250x100")
dice_value = tk.StringVar()
label = tk.Label(root, textvariable=dice_value, font=('times', 30,'bold'))
label.pack()
button = tk.Button(root,text="roll the dice", command=random_number)
button.pack()

root.mainloop()
    
    
    
    


    








