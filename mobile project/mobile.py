import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

root2 = tk.Tk()
root2.title("Multiple Custom Placed Images")
root2.geometry("1600x900")
root2.config(bg="black")
root2.title("MOBILES")
l1= Label(root2,text="MOBILES 📱 ",font=("Palatino Linotype",40),bg="black",fg="orange")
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

a1=Label (root2,text="IPHONE",font=("Times New Roman",30),bg="black",fg="white")
a1.place(x=130,y=250)

def open_camera_details():
    cam = Toplevel(root2)
    cam.title("Camera Details")
    cam.geometry("800x600")
    cam.config(bg="black")

    # Title
    Label(
        cam,text="iPhone_13_Blue",font=("Palatino Linotype", 26, "bold"),bg="black",fg="orange").pack(pady=20)

    # Camera Image
    img = Image.open(r"C:\Users\Mohan\Downloads\iPhone_13_Blue.webp")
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
        "Apple iPhone 13.\n"
        "15.40cm or 6.1” Super Retina XDR Display.\n\n"
        "✔ Dual camera system of 12MP – Ultra Wide\n"
        "✔ A 15 Bionic chip with 4 core GPU for lightening-fast performance.\n"
        
    )

    Label(
        cam,
        text=desc_text,font=("Times New Roman", 14),fg="white",bg="black",justify="center").pack(pady=15)

    # Back Button
    Button(
        cam,
        text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=cam.destroy).pack(pady=20)
    #payment Button
   

    def pay_details():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :IPhone13 Pro",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹57,999",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(cam,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details).pack(pady=20)




b1=Button(root2,text="▶",font=("Arial", 15, "bold"),fg="orange",bg="black",command=open_camera_details)
b1.place(x=450,y=250)

# Image 2 (Top Left)

a2=Label (root2,text="VIVO",font=("Times New Roman",30),bg="black",fg="white")
a2.place(x=130,y=450)
def open_tab_details():
    tab= Toplevel(root2)
    tab.title("Tablet Details")
    tab.geometry("800x600")
    tab.config(bg="black")
    #title(Samsung Galaxy Tab S9 FE+ 8 GB RAM 128 GB ROM 12.4 Inch with Wi-Fi Only Tablet (Gray)#JustHere)
    Label(tab,text="vivo X300 12GB+256GB Summit Red",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #tab image
    img=Image.open(r"C:\Users\Mohan\Downloads\pexels-photo-35621364.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    tab_img=ImageTk.PhotoImage(img)
    img_label=Label(tab,image=tab_img,bg="black")
    img_label.image=tab_img
    img_label.pack(pady=10)
    #price
    Label(tab,text="Price:₹25,998",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description
    desc_text1=("vivo X300 12GB+256GB Summit Red\n""✔200MP ZEISS Main Camera\n""✔200MP Ultra-Clear Portrait\n" "✔ 12 MP FrontAndroid 12\n" "✔ 16.04cm (6.31) Compact Flat Screen\n"
        )
    Label(tab,text=desc_text1,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(tab,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=tab.destroy).pack(pady=20)
     #payment Button
   

    def pay_details1():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Vivo X300",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹25,998",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)


    #payment Button
    Button(tab,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details1).pack(pady=20)


b2=Button(root2,text="▶",font=("Arial", 15, "bold"),fg="orange",bg="black",command=open_tab_details)
b2.place(x=450,y=450)

# Image 3 (Top Left)

a3=Label (root2,text="GOOGLE PIXEL",font=("Times New Roman",30),bg="black",fg="white")
a3.place(x=130,y=650)
def open_earbuds_details():
    earbuds= Toplevel(root2)
    earbuds.title("GOOGLE")
    earbuds.geometry("800x600")
    earbuds.config(bg="black")
    Label(earbuds,text="GOOGLE PIXEL 9",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\Pixel-10-Pro-Moonstone-colour.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    earbuds_img=ImageTk.PhotoImage(img)
    img_label=Label(earbuds,image=earbuds_img,bg="black")
    img_label.image=earbuds_img
    img_label.pack(pady=10)
    #price
    Label(earbuds,text="Price:₹51,899",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description(boAt Airdopes Prime 511 Wireless Earbuds with 50 Hours Playback, AI-ENx™ Calling, Multipoint Connectivity & boAt Signature Sound
    desc_text2=("Google Pixel 9 is an in-stock smartphone that comes with a 6.3-inch OLED display\n""✔ 50MP primary camera, and is powered by the Tensor G4 processor\n""✔ 4700mAh battery and 27W charging\n" "✔ 4700mAh battery and 27W charging\n" "✔Android (Google Android)\n"
        )
    Label(earbuds,text=desc_text2,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(earbuds,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=earbuds.destroy).pack(pady=20)
     #payment Button
   

    def pay_details2():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :GOOGLE PIXEL 9",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹51,899",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)



    #payment Button
    Button(earbuds,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details2).pack(pady=20)



b3=Button(root2,text="▶",font=("Arial", 15, "bold"),fg="orange",bg="black",command=open_earbuds_details)
b3.place(x=450,y=650)

# Image 4 (Top Left)

a4=Label (root2,text="SAMSUNG",font=("Times New Roman",30),bg="black",fg="white")
a4.place(x=930,y=250)
def open_speaker_details():
    speaker= Toplevel(root2)
    speaker.title("Speaker Details")
    speaker.geometry("800x600")
    speaker.config(bg="black")
    Label(speaker,text="Samsung Galaxy S24 FE",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\OneDrive\Desktop\spotify\image\krasnoyarsk-russia-november-18-2022-260nw-2236883099.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    speaker_img=ImageTk.PhotoImage(img)
    img_label=Label(speaker,image=speaker_img,bg="black")
    img_label.image=speaker_img
    img_label.pack(pady=10)
    
    Label(speaker,text="Price:₹40,098",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #TRONICA Twin Tower 80W Bluetooth Party Speaker System with Remote & Wired Microphone, Mini SD Card Support, USB, Auxilary, Digital Display, Volume Control, Bass Control, Treble Control (Black)
    desc_text3=("Samsung Exynos 2400e940\n""✔6.7 (120Hz)\n""✔ 4700mAh (Lithium Polymer)\n" "✔ 8GB (LPDDR5X)\n" "✔Android (One UI)\n" )
    Label(speaker,text=desc_text3,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(speaker,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=speaker.destroy).pack(pady=20)
     #payment Button
   

    def pay_details3():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Samsung Galaxy",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹40,098",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)




    #payment Button
    Button(speaker,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details3).pack(pady=20)



b4=Button(root2,text="▶",font=("Arial", 15, "bold"),fg="orange",bg="black",command=open_speaker_details)
b4.place(x=1200,y=250)
#Image5

a5=Label (root2,text="MOTO",font=("Times New Roman",30),bg="black",fg="white")
a5.place(x=930,y=450)


def open_watch_details():
    watch= Toplevel(root2)
    watch.title("Watch Details")
    watch.geometry("800x600")
    watch.config(bg="black")
    Label(watch,text="Motorola Edge 60 Pro",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\Motorola-teases-its-first-flagship-slab-smartphone-in-almost-two-years.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    watch_img=ImageTk.PhotoImage(img)
    img_label=Label(watch,image=watch_img,bg="black")
    img_label.image=watch_img
    img_label.pack(pady=10)
    
    Label(watch,text="Price:₹28,499",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #TRONICA Twin Tower 80W Bluetooth Party Speaker System with Remote & Wired Microphone, Mini SD Card Support, USB, Auxilary, Digital Display, Volume Control, Bass Control, Treble Control (Black)
    desc_text4=("MediaTek Dimensity 8350 Extreme\n""✔6.7 | 1.5K p-OLED | 120Hz\n""✔  50MP (Wide-angle) | 50MP (Ultra-wide) | 10MP (Telephoto) | 50MP (Front)\n"  )
    
    Label(watch,text=desc_text4,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(watch,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=watch.destroy).pack(pady=20)
     #payment Button
   

    def pay_details4():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Motorola60 Pro",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹28,499",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)





    #payment Button
    Button(watch,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details4).pack(pady=20)

    



b5=Button(root2,text="▶",font=("Arial", 15, "bold"),fg="orange",bg="black",command=open_watch_details)
b5.place(x=1200,y=450)
#image6

a6=Label (root2,text="OPPO",font=("Times New Roman",30),bg="black",fg="white")
a6.place(x=930,y=650)


def open_headphones_details():
    headphones= Toplevel(root2)
    headphones.title("OPPO")
    headphones.geometry("800x600")
    headphones.config(bg="black")
    Label(headphones,text="OPPO Reno15 Pro",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\pngtree-sleek-black-oppo-smartphone-displayed-on-a-reflective-dark-surface-with-image_20494154.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    headphones_img=ImageTk.PhotoImage(img)
    img_label=Label(headphones,image=headphones_img,bg="black")
    img_label.image=headphones_img
    img_label.pack(pady=10)
    
    Label(headphones,text="Price:₹69,098",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #Bluetooth Headphones, Premium Active Noise Cancelling Wireless Headphones Over Ear, 50H Playtime, Hi-Res Audio, Deep Bass, Memory Foam Ear Cups for Travel, Home Office
    desc_text5=("6.1 Hours Video Streaming21\n""✔12.06 Hours²²\n""✔ 50W AIRVOOCTM Flash Charge20\n" "✔  a stylish, durable smartphone featuring a 6.59-inch 120Hz OLED display\n")
    Label(headphones,text=desc_text5,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(headphones,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=headphones.destroy).pack(pady=20)
     #payment Button
   

    def pay_details5():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :OPPO RENO15",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹69,098",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=5)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)





    #payment Button
    Button(headphones,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details5).pack(pady=20)






b6=Button(root2,text="▶",font=("Arial", 15, "bold"),fg="orange",bg="black",command=open_headphones_details)
b6.place(x=1200,y=650)
def home():
    root2.destroy()
    import selection_page
# Back Button
Button(root2,
        text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=home).pack(pady=20)




root2.mainloop()
