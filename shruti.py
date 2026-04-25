from tkinter import *
from PIL import Image, ImageTk
root = Tk()
root.title("Image Example")
root.geometry("400x400")
img = Image.open("img.jpg")
photo = ImageTk.photoImage(img)
label = Label(root, image=photo)
label.pack()
root.mainloop()