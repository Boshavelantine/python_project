import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

root2 = tk.Tk()
root2.title("Multiple Custom Placed Images")
root2.geometry("1600x900")
root2.config(bg="black")
root2.title("LAPTOP")
l1= Label(root2,text="LAPTOP ",font=("Palatino Linotype",40),bg="black",fg="orange")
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

a1=Label (root2,text="LENOVA",font=("Times New Roman",30),bg="black",fg="white")
a1.place(x=200,y=250)

def open_camera_details():
    cam = Toplevel(root2)
    cam.title("Laptop")
    cam.geometry("800x600")
    cam.config(bg="black")

    # Title
    Label(
        cam,text="Lenovo IdeaPad Slim 3 Intel Core i5 13thGen",font=("Palatino Linotype", 26, "bold"),bg="black",fg="orange").pack(pady=20)

    # Camera Image
    img = Image.open(r"C:\Users\Mohan\Downloads\lenova.avif")
    img = img.resize((300, 250), Image.Resampling.LANCZOS)
    cam_img = ImageTk.PhotoImage(img)

    img_label = Label(cam, image=cam_img, bg="black")
    img_label.image = cam_img   # VERY IMPORTANT
    img_label.pack(pady=10)

    # Price
    Label(
        cam,
        text="Price: ₹55,499",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=5)

    # Description
    desc_text = (
        "Lenovo IdeaPad Slim 3 15IRH10 83K100CFIN Standard Laptop (Intel Core i5-13420H/8 GB/512 GB SSD.\n"
        "Integrated Intel UHD Graphics\n"
        "✔ Windows 11 Home\n"
        "✔ Office Home 2024/WUXGA)\n"
        "✔ 38.86 cm - 15.3 inch\n"
        "✔ Luna Grey"
    )

    Label(
        cam,
        text=desc_text,font=("Times New Roman", 14),fg="white",bg="black",justify="center").pack(pady=15)

    # Back Button
    Button(cam,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=cam.destroy).pack(pady=20)
    #payment Button
   

    def pay_details():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Lenovo Ideapad",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹55,499",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(cam,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details).pack(pady=20)





    



    



b1=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_camera_details)
b1.place(x=500,y=250)

# Image 2 (Top Left)

a2=Label (root2,text="HP ",font=("Times New Roman",30),bg="black",fg="white")
a2.place(x=200,y=450)
def open_hp_details():
    hp= Toplevel(root2)
    hp.title("HP")
    hp.geometry("800x600")
    hp.config(bg="black")
    #title(Samsung Galaxy Tab S9 FE+ 8 GB RAM 128 GB ROM 12.4 Inch with Wi-Fi Only Tablet (Gray)#JustHere)
    Label(hp,text="HP Omen Gaming Laptop",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #tab image
    img=Image.open(r"C:\Users\Mohan\Downloads\hp.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    hp_img=ImageTk.PhotoImage(img)
    img_label=Label(hp,image=hp_img,bg="black")
    img_label.image=hp_img
    img_label.pack(pady=10)
    #price
    Label(hp,text="Price:₹79,998",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description
    desc_text1=("HP OMEN Gaming Laptop 16, Black\n""✔Core 7 - 240H (10C)\n""✔ RTX 5060 8GB, 16 GB\n" "✔ 40.6 cm (16) diagonal, 2K, IPS, anti-glare, Low Blue Light, 165 Hz, 400 nits display\n" "✔NVIDIA® GeForce RTX™ 5060 8GB\n"   )
    Label(hp,text=desc_text1,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(hp,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=hp.destroy).pack(pady=20)
     #payment Button
   

    def pay_details2():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Hp Omen Gaming",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹79,998",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(hp,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details2).pack(pady=20)








    

b2=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_hp_details)
b2.place(x=500,y=450)

# Image 3 (Top Left)

a3=Label (root2,text="DELL",font=("Times New Roman",30),bg="black",fg="white")
a3.place(x=200,y=650)
def open_dell_details():
    dell= Toplevel(root2)
    dell.title("DELL")
    dell.geometry("800x600")
    dell.config(bg="black")
    Label(dell,text="Dell Inspiron 5530 G15 Gaming Laptop",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\dell.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    dell_img=ImageTk.PhotoImage(img)
    img_label=Label(dell,image=dell_img,bg="black")
    img_label.image=dell_img
    img_label.pack(pady=10)
    #price
    Label(dell,text="Price:₹79,899",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description(boAt Airdopes Prime 511 Wireless Earbuds with 50 Hours Playback, AI-ENx™ Calling, Multipoint Connectivity & boAt Signature Sound
    desc_text2=("13th Gen Intel Core i5-13450HX/16GB\n""✔Processor: 13th Gen Intel Core i5-1335U\n""✔ RAM: 16 GB\n" "✔ Internal Storage: 512 GB\n" "✔(13th Gen Intel Core i5-13450HX/16GB RAM/512GB SSD/6GB Nvidia GeForce 3050/Windows 11/MSO/FHD/)\n"
        )
    Label(dell,text=desc_text2,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(dell,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=dell.destroy).pack(pady=20)
     #payment Button
   

    def pay_details3():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Dell Inspiron ",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹79,899",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(dell,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details3).pack(pady=20)









   


b3=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_dell_details)
b3.place(x=500,y=650)

# Image 4 (Top Left)

a4=Label (root2,text="MACBOOK",font=("Times New Roman",30),bg="black",fg="white")
a4.place(x=930,y=250)
def open_mac_details():
    mac= Toplevel(root2)
    mac.title("Speaker Details")
    mac.geometry("800x600")
    mac.config(bg="black")
    Label(mac,text="Apple MW123HN/A MacBook Air",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\mac.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    mac_img=ImageTk.PhotoImage(img)
    img_label=Label(mac,image=mac_img,bg="black")
    img_label.image=mac_img
    img_label.pack(pady=10)
    
    Label(mac,text="Price:₹1,04,098",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #TRONICA Twin Tower 80W Bluetooth Party Speaker System with Remote & Wired Microphone, Mini SD Card Support, USB, Auxilary, Digital Display, Volume Control, Bass Control, Treble Control (Black)
    desc_text3=("(Apple M4 Chip/16 GB/256 GB SSD/MacOS Sequoia/Liquid Retina\n""✔ 34.46 cm (13.6 inch), Midnight\n" "✔Processor: Apple M4 Chip/10C CPU/8C GPU\n" "✔Internal Storage: 256 GB\n" )
    Label(mac,text=desc_text3,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(mac,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=mac.destroy).pack(pady=20)
     #payment Button
   

    def pay_details4():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :MacBook",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹1,04,098",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(mac,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details4).pack(pady=20)






   

b4=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_mac_details)
b4.place(x=1200,y=250)
#Image5

a5=Label (root2,text="SONY",font=("Times New Roman",30),bg="black",fg="white")
a5.place(x=930,y=450)


def open_sony_details():
    sony= Toplevel(root2)
    sony.title("Sony")
    sony.geometry("800x600")
    sony.config(bg="black")
    Label(sony,text="VAIO S15.6 Inch Laptop VAIO S15 Black 8th Generation Core i5",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\sony.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    sony_img=ImageTk.PhotoImage(img)
    img_label=Label(sony,image=sony_img,bg="black")
    img_label.image=sony_img
    img_label.pack(pady=10)
    
    Label(sony,text="Price:₹82,499",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #TRONICA Twin Tower 80W Bluetooth Party Speaker System with Remote & Wired Microphone, Mini SD Card Support, USB, Auxilary, Digital Display, Volume Control, Bass Control, Treble Control (Black)
    desc_text4=("VAIO S15.6 Inch Laptop VAIO S15 Black 8th Generation Core i5\n""✔Memory 8GB\n""✔  HDD 1TB/Office H&B 2019 VJS15390411B\n" "✔ 8th Generation Intel Core i5 8300H (Coffee Lake)/2.3GHz/4-Core CPU Score (PassMark)\n" "✔ Intel UHD Graphics 630 OS: Windows 10 Home 64bit\n" )
    
    Label(sony,text=desc_text4,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(sony,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=sony.destroy).pack(pady=20)
     #payment Button
   

    def pay_details5():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Sony",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹82,499",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(sony,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details5).pack(pady=20)

b5=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_sony_details)
b5.place(x=1200,y=450)
#image6

a6=Label (root2,text="SAMSUNG",font=("Times New Roman",30),bg="black",fg="white")
a6.place(x=930,y=650)


def open_samsung_details():
    samsung= Toplevel(root2)
    samsung.title("Samsung Details")
    samsung.geometry("800x600")
    samsung.config(bg="black")
    Label(samsung,text="Samsung Galaxy Book4 ",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\samsungg.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    samsung_img=ImageTk.PhotoImage(img)
    img_label=Label(samsung,image=samsung_img,bg="black")
    img_label.image=samsung_img
    img_label.pack(pady=10)
    
    Label(samsung,text="Price:₹59,098",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #Bluetooth Headphones, Premium Active Noise Cancelling Wireless Headphones Over Ear, 50H Playtime, Hi-Res Audio, Deep Bass, Memory Foam Ear Cups for Travel, Home Office
    desc_text5=("Samsung Galaxy Book3 Core i5 13th Gen 1335U \n""✔Galaxy Book3 Thin and Light Laptop (15.6 Inch, Silver, 1.58 Kg, with MS Office)\n""✔  Memory: 8 GB LPDDR4x Memory\n" "✔ Storage: 512 GB NVMe SSD\n" )
    Label(samsung,text=desc_text5,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(samsung,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=samsung.destroy).pack(pady=20)
     #payment Button
   

    def pay_details6():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Samsung Galaxy Book3",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹59,098",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(samsung,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details6).pack(pady=20)





b6=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="orange",bg="black",command=open_samsung_details)
b6.place(x=1200,y=650)
def home():
    root2.destroy()
    import selection_page
# Back Button
Button(root2,
        text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=home).pack(pady=20)





root2.mainloop()
