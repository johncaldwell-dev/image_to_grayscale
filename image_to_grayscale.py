import cv2
import customtkinter
import os

window = customtkinter.CTk()
window.title("Image To Grayscale")
window.geometry("900x600")
window.minsize(900,600)
window.maxsize(900,600)

title_lbl = customtkinter.CTkLabel(window, text="Image To Grayscale", font=("Times", 30), width=900, height=50, text_color="blue")
title_lbl.place(x=0, y=50)




window.mainloop()