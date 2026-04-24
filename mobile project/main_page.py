import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

root = tk.Tk()
root.title("Multiple Custom Placed Images")
root.geometry("1600x900")
root.config(bg="black")

# ----------- SLIDER BANNER ----------- #

images = [
r"C:\Users\Mohan\Downloads\bgf.avif",
r"C:\Users\Mohan\Downloads\bg4.jpg",
r"C:\Users\Mohan\Downloads\bgf.webp",
r"C:\Users\Mohan\Downloads\bgf.jpg",
r"C:\Users\Mohan\Downloads\bgff.jpg"
]

canvas = tk.Canvas(root, width=1540, height=320, highlightthickness=0)
canvas.place(x=30, y=0)

index = 0

def slide_images():
    global index

    img1 = Image.open(images[index]).resize((1540,320))
    img2 = Image.open(images[(index+1) % len(images)]).resize((1540,320))

    photo1 = ImageTk.PhotoImage(img1)
    photo2 = ImageTk.PhotoImage(img2)

    canvas.photo1 = photo1
    canvas.photo2 = photo2

    img_obj1 = canvas.create_image(0,0,anchor="nw",image=photo1)
    img_obj2 = canvas.create_image(1540,0,anchor="nw",image=photo2)

    animate(img_obj1,img_obj2)

    index = (index + 1) % len(images)

    root.after(4000, slide_images)

def animate(img1,img2):
    x1,y1 = canvas.coords(img1)

    if x1 > -1540:
        canvas.move(img1,-20,0)
        canvas.move(img2,-20,0)
        root.after(20,lambda: animate(img1,img2))
    else:
        canvas.delete(img1)

slide_images()

# ----------- BUTTONS ----------- #

def eg():
    root.destroy()
    import gadgets

b1 = Button(root,height=1,width=18,text="Electronic Gadgets",
font=("Times New Roman",25),fg="white",bg="black",command=eg)
b1.place(x=600,y=420)

def lap():
    root.destroy()
    import laptops

b2 = Button(root,height=1,width=18,text="Laptops",
font=("Times New Roman",25),fg="white",bg="black",command=lap)
b2.place(x=600,y=520)

def mob():
    root.destroy()
    import mobile

b3 = Button(root,height=1,width=18,text="Mobiles",
font=("Times New Roman",25),fg="white",bg="black",command=mob)
b3.place(x=600,y=620)

def tel():
    root.destroy()
    import television

b4 = Button(root,height=1,width=18,text="Television",
font=("Times New Roman",25),fg="white",bg="black",command=tel)
b4.place(x=600,y=720)

root.mainloop()
