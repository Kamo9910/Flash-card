from tkinter import *
from PIL import Image, ImageTk
import pandas as pd
import random
BACKGROUND_COLOR = "#B1DDC6"
to_learn = {}
current_card = {}



# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Flash card")
window.config(padx=50,pady=50 , bg= BACKGROUND_COLOR)
def flip_card():
    global current_card
    canvas.itemconfig(Title_text_id, text= "Definition", fill="white")
    current_card = random.choice(to_learn)
    canvas.itemconfig(word_text_id, text=current_card['Definition'],fill="white")
    canvas.itemconfig(card_background,image=card_back)

flip_timer = window.after (3000, func=flip_card)

canvas = Canvas(width=800, height=526)
c_f =  PhotoImage(file="images/card_front.png")
card_back = PhotoImage(file="images/card_back.png")
card_background=canvas.create_image(400,263, image = c_f)
canvas.config(bg = BACKGROUND_COLOR, highlightthickness=0)
Title_text_id= canvas.create_text(400, 150,text = "", font=("Ariel", 40, "italic"))
word_text_id = canvas.create_text(400,263, text='', font=("Ariel", 14, "bold"),width=350)
canvas.grid(row=0,column=1, columnspan=2)

# ---------------------------- Random words ------------------------------- #
try:
    df = pd.read_csv("data/Services_to_learn.csv")
except FileNotFoundError:
    original_data = pd.read_csv('data/AWS_Services.csv')
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = df.to_dict(orient="records")

def next_word():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    canvas.itemconfig(Title_text_id, text='Cloud_Service',fill="black")
    current_card = random.choice(to_learn)
    canvas.itemconfig(word_text_id,text=current_card['Cloud_Service'],fill="black")
    canvas.itemconfig(card_background, image=c_f)
    flip_timer = window.after(3000, func=flip_card)

def is_known():
    to_learn.remove(current_card)
    data = pd.DataFrame(to_learn)
    data.to_csv("data/Services_to_learn.csv", index=False)
    next_word()



# ---------------------------- Buttons ------------------------------- #
img = Image.open("images/right.png")
img_resized = img.resize((50, 50), Image.Resampling.LANCZOS)

right_img = ImageTk.PhotoImage(img_resized)
right_button = Button(  image= right_img,bd=0,highlightthickness=0, command= is_known )
right_button.grid(row=2, column=1)

img = Image.open("images/wrong.png")
img_resized = img.resize((50, 50), Image.Resampling.LANCZOS)

wrong_img = ImageTk.PhotoImage(img_resized)
right_button = Button(  image= wrong_img,bd=0,highlightthickness=0, command= next_word)
right_button.grid(row=2, column=2, )

next_word()



window.mainloop()


