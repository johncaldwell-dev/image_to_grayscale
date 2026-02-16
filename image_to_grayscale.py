import cv2
import customtkinter
from customtkinter import filedialog
from PIL import Image

import os
import re

def select_file():

    global path
    path = filedialog.askopenfilenames()    
    path = path[0]
    load_image(path)

window = customtkinter.CTk()
window.title("Image To Grayscale")
window.geometry("900x600")
window.minsize(900,600)
window.maxsize(900,600)

title_lbl = customtkinter.CTkLabel(window, text="Image To Grayscale", font=("Times", 30), width=900, height=50, text_color="blue")
title_lbl.place(x=0, y=50)

picture = customtkinter.CTkLabel(window, text="", )
picture.place(x=290, y=200)

def change_path(path):
    
    path = path.split('/')[-1]
    file_name = path.split('.')
    return f'{file_name[0]}-gray.{file_name[-1]}'
    

def load_image(path):
    color = cv2.imread(path, 0)
    new_path = change_path(path)
    cv2.imwrite(new_path, color)
    
    img = customtkinter.CTkImage(
        light_image=Image.open(new_path),  # your image file
        dark_image=Image.open(new_path),
        size=(330, 330)
    )
    picture.configure(image=img)
    picture.image = img
    
select_file_btn = customtkinter.CTkButton(window, text="Select Image File", corner_radius=10, command=select_file)
select_file_btn.place(x=385, y=120)


window.mainloop()