import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

root2 = tk.Tk()
root2.title("Multiple Custom Placed Images")
root2.geometry("1600x900")
root2.config(bg="black")
root2.title("TELEVISION")
l1= Label(root2,text="TELEVISION ",font=("Palatino Linotype",40),bg="black",fg="orange")
l1.pack()

tk_images = []

def add_image(path, x_pos, y_pos, size=(200, 200)):
    """Function to open, resize, and place an image at custom coordinates"""
    img = Image.open(path)
    img = img.resize(size, Image.Resampling.LANCZOS)
    
    # Convert and store reference
    tk_img = ImageTk.PhotoImage(img)
    tk_images.append(tk_img) 
    
    # Create and place label
    lbl = tk.Label(root2, image=tk_img, bg="black")
    lbl.place(x=x_pos, y=y_pos)

# --- INSERT YOUR IMAGES HERE ---
# Format: add_image("path", x_coordinate, y_coordinate)

# Image 1 (Top Left)
add_image(r"C:\Users\Mohan\OneDrive\Desktop\spotify\image\lggg.jpg", 350, 180)
a1=Label (root2,font=("Times New Roman",30),bg="black",fg="white")
a1.place(x=130,y=300)

def open_camera_details():
    cam = Toplevel(root2)
    cam.title("Lg tv")
    cam.geometry("800x600")
    cam.config(bg="black")

    # Title
    Label(
        cam,text="LG 4K Ultra HD Smart LED ",font=("Palatino Linotype", 26, "bold"),bg="black",fg="orange").pack(pady=20)

    # Camera Image
    img = Image.open(r"C:\Users\Mohan\Downloads\015a0031-1727828652665.jpg")
    img = img.resize((300, 250), Image.Resampling.LANCZOS)
    cam_img = ImageTk.PhotoImage(img)

    img_label = Label(cam, image=cam_img, bg="black")
    img_label.image = cam_img   # VERY IMPORTANT
    img_label.pack(pady=10)

    # Price
    Label(
        cam,
        text="Price: ₹57,999",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=5)

    # Description
    desc_text = (
        "LG 4K Ultra HD Smart LED TV UT8040 ( 55 inch ).\n"
        "α5 AI Processor 4K Gen7, with AI Brightness & 4K Upscaling\n"
        "✔ AI Sound Pro (Virtual Surround 9.1.2)for an Immersive Experience\n"
        "✔ ALLM, HGIG Mode for a Better HDR Gaming Experience.\n"
        
    )

    Label(
        cam,
        text=desc_text,font=("Times New Roman", 14),fg="white",bg="black",justify="center").pack(pady=15)

    # Back Button
    Button(
        cam,
        text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=cam.destroy).pack(pady=20)



b1=Button(root2,height=1,width=4,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_camera_details)
b1.place(x=600,y=300)

# Image 2 (Top Left)
add_image(r"C:\Users\Mohan\OneDrive\Desktop\spotify\image\samsungwhits.jpg",850, 180)
a2=Label (root2,font=("Times New Roman",30),bg="black",fg="white")
a2.place(x=710,y=300)
def open_tab_details():
    tab= Toplevel(root2)
    tab.title("Tv Details")
    tab.geometry("800x600")
    tab.config(bg="black")
    #title(Samsung Galaxy Tab S9 FE+ 8 GB RAM 128 GB ROM 12.4 Inch with Wi-Fi Only Tablet (Gray)#JustHere)
    Label(tab,text="Samsung OLED 4K Ultra HD Smart TV",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #tab image
    img=Image.open(r"C:\Users\Mohan\Downloads\download.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    tab_img=ImageTk.PhotoImage(img)
    img_label=Label(tab,image=tab_img,bg="black")
    img_label.image=tab_img
    img_label.pack(pady=10)
    #price
    Label(tab,text="Price:₹75,998",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description
    desc_text1=("Samsung OLED 4K Ultra HD Smart TV S85F ( 55 inch )n""✔138 cm ( 55 inch ) OLED 4K Ultra HD (3840 x 2160) Display\n""✔NQ4 AI Gen2 Processor | Auto Game Mode (ALLM) | Game Motion Plus\n" "✔ 20W Speaker | Dolby Atmos | Alexa Built-in Voice Assistant"        )
    Label(tab,text=desc_text1,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(tab,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=tab.destroy).pack(pady=20)

b2=Button(root2,height=1,width=4,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_tab_details)
b2.place(x=1130,y=300)

# Image 3 (Top Left)
add_image(r"C:\Users\Mohan\OneDrive\Desktop\spotify\image\sony-logo-vector-white-background-editorial-illustrative-social-media-206665969.jpg", 700, 500)
a3=Label (root2,font=("Times New Roman",30),bg="black",fg="white")
a3.place(x=780,y=680)
def open_earbuds_details():
    earbuds= Toplevel(root2)
    earbuds.title("SONY")
    earbuds.geometry("800x600")
    earbuds.config(bg="black")
    Label(earbuds,text="Sony Bravia 5",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\TVFY24_TVCategory2pt-fallback-m-1.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    earbuds_img=ImageTk.PhotoImage(img)
    img_label=Label(earbuds,image=earbuds_img,bg="black")
    img_label.image=earbuds_img
    img_label.pack(pady=10)
    #price
    Label(earbuds,text="Price:₹81,899",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description(boAt Airdopes Prime 511 Wireless Earbuds with 50 Hours Playback, AI-ENx™ Calling, Multipoint Connectivity & boAt Signature Sound
    desc_text2=("Sony Bravia 5 4K Ultra HD Smart Mini LED Google TV\n""✔ XR55A ( 65 inch )\n""✔ 163.9 cm ( 65 inch ) Mini LED Display 4K Ultra HD (3840 x 2160)\n" "✔ XR Processor | ANDROID TV\n" "✔(4 x 10W) Dolby Audio, Dolby Atmos, DTS Digital Surround\n"
        )
    Label(earbuds,text=desc_text2,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(earbuds,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=earbuds.destroy).pack(pady=20)


b3=Button(root2,height=1,width=4,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_earbuds_details)
b3.place(x=995,y=590)



def home():
    root2.destroy()
    import selection_page
# Back Button
Button(root2,
        text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=home).pack(pady=20)





root2.mainloop()
