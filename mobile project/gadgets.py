import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

root2 = tk.Tk()
root2.title("Multiple Custom Placed Images")
root2.geometry("1600x900")
root2.config(bg="black")
root2.title("ELECTRONIC GADGETS")
l1= Label(root2,text="ELECTRONIC GADGETS 📱 ",font=("Palatino Linotype",40),bg="black",fg="orange")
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

a1=Label (root2,text="CAMERA",font=("Times New Roman",25),bg="black",fg="white")
a1.place(x=200,y=250)
def camera():
    root2.destroy()
    import mp1


b1=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="green",bg="black",command=camera)
b1.place(x=500,y=250)

# Image 2 (Top Left)

a2=Label (root2,text="TABLET",font=("Times New Roman",25),bg="black",fg="white")
a2.place(x=200,y=450)
def open_tab_details():
    tab= Toplevel(root2)
    tab.title("Tablet Details")
    tab.geometry("800x600")
    tab.config(bg="black")
    #title(Samsung Galaxy Tab S9 FE+ 8 GB RAM 128 GB ROM 12.4 Inch with Wi-Fi Only Tablet (Gray)#JustHere)
    Label(tab,text="📱 Samsung Galaxy Tab FE+",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #tab image
    img=Image.open(r"C:\Users\Mohan\Downloads\tablet.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    tab_img=ImageTk.PhotoImage(img)
    img_label=Label(tab,image=tab_img,bg="black")
    img_label.image=tab_img
    img_label.pack(pady=10)
    #price
    Label(tab,text="Price:₹35,998",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description
    desc_text1=("Samsung Galaxy Tab S9 FE+ 8 GB RAM 128 GB ROM 12.4 Inch with Wi-Fi Only Tablet (Gray)\n""✔8 GB RAM | 128 GB ROM\n""✔31.5 cm (12.4 Inch) WQXGA Display 8.0 MP Primary Camera\n" "✔ 12 MP FrontAndroid 12\n" "✔Battery: 10090 mAH Lithium Ion\n"
        )
    Label(tab,text=desc_text1,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(tab,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=tab.destroy).pack(pady=20)
    #payment Button
   

    def pay_details2():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Samsung Galaxy",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹35,998",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(tab,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details2).pack(pady=20)





b2=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="green",bg="black",command=open_tab_details)
b2.place(x=500,y=450)

# Image 3 (Top Left)

a3=Label (root2,text="EARBUDS",font=("Times New Roman",25),bg="black",fg="white")
a3.place(x=200,y=650)
def open_earbuds_details():
    earbuds= Toplevel(root2)
    earbuds.title("EarBuds Details")
    earbuds.geometry("800x600")
    earbuds.config(bg="black")
    Label(earbuds,text="🎶 BoAt Airdopes",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\earpods.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    earbuds_img=ImageTk.PhotoImage(img)
    img_label=Label(earbuds,image=earbuds_img,bg="black")
    img_label.image=earbuds_img
    img_label.pack(pady=10)
    #price
    Label(earbuds,text="Price:₹1,899",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #description(boAt Airdopes Prime 511 Wireless Earbuds with 50 Hours Playback, AI-ENx™ Calling, Multipoint Connectivity & boAt Signature Sound
    desc_text2=("BoAt Airdopes Prime 511 Wireless Earbuds with 50 Hours Playback\n""✔AI-ENx™ Calling\n""✔ Multipoint Connectivity & boAt Signature Sound\n" "✔ True Wireless Stereo (TWS)\n" "✔Seamless Connectivity and Smart Controls\n"
        )
    Label(earbuds,text=desc_text2,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(earbuds,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=earbuds.destroy).pack(pady=20)
    #payment Button
   

    def pay_details3():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :BoAt Airdopes",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹51,899",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(earbuds,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details3).pack(pady=20)



b3=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="green",bg="black",command=open_earbuds_details)
b3.place(x=500,y=650)

# Image 4 (Top Left)

a4=Label (root2,text="SPEAKER",font=("Times New Roman",25),bg="black",fg="white")
a4.place(x=930,y=250)
def open_speaker_details():
    speaker= Toplevel(root2)
    speaker.title("Speaker Details")
    speaker.geometry("800x600")
    speaker.config(bg="black")
    Label(speaker,text="🎶 TRONICA Twin Tower 80W Bluetooth Party Speaker",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\sssss.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    speaker_img=ImageTk.PhotoImage(img)
    img_label=Label(speaker,image=speaker_img,bg="black")
    img_label.image=speaker_img
    img_label.pack(pady=10)
    
    Label(speaker,text="Price:₹4,098",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #TRONICA Twin Tower 80W Bluetooth Party Speaker System with Remote & Wired Microphone, Mini SD Card Support, USB, Auxilary, Digital Display, Volume Control, Bass Control, Treble Control (Black)
    desc_text3=("TRONICA Twin Tower 80W Bluetooth Party Speaker System with Remote\n""✔Wired Microphone\n""✔ Mini SD Card Support\n" "✔ USB, Auxilary\n" "✔Digital Display, Volume Control, Bass Control, Treble Control (Black)\n" )
    Label(speaker,text=desc_text3,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(speaker,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=speaker.destroy).pack(pady=20)
    #payment Button
   

    def pay_details4():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Speaker",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹4,098",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(speaker,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details4).pack(pady=20)




b4=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="green",bg="black",command=open_speaker_details)
b4.place(x=1200,y=250)
#Image5

a5=Label (root2,text="WATCH",font=("Times New Roman",25),bg="black",fg="white")
a5.place(x=930,y=450)


def open_watch_details():
    watch= Toplevel(root2)
    watch.title("Watch Details")
    watch.geometry("800x600")
    watch.config(bg="black")
    Label(watch,text="⌚ Fastrack Marvellous FX1 Unisex Smart Watch",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\watch.webp")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    watch_img=ImageTk.PhotoImage(img)
    img_label=Label(watch,image=watch_img,bg="black")
    img_label.image=watch_img
    img_label.pack(pady=10)
    
    Label(watch,text="Price:₹6,499",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #TRONICA Twin Tower 80W Bluetooth Party Speaker System with Remote & Wired Microphone, Mini SD Card Support, USB, Auxilary, Digital Display, Volume Control, Bass Control, Treble Control (Black)
    desc_text4=("Fastrack Marvellous FX1 Unisex Smart Watch With Rose Gold Metal Strap\n""✔3. 63 CM Super AMOLED Display with 466x466 resolution and Always-On Display (AOD) for clear\n""✔  3D dynamic watch faces for a smooth and personalized user experience\n" "✔ 24/7 heart rate monitoring, SpO2\n" "✔ Durable IP68 water resistance and upto 5-day battery life\n" )
    
    Label(watch,text=desc_text4,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(watch,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=watch.destroy).pack(pady=20)
    #payment Button
   

    def pay_details5():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Watch",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹6,499",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(watch,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details5).pack(pady=20)






b5=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="green",bg="black",command=open_watch_details)
b5.place(x=1200,y=450)
#image6

a6=Label (root2,text="HEADPHONES",font=("Times New Roman",25),bg="black",fg="white")
a6.place(x=930,y=650)


def open_headphones_details():
    headphones= Toplevel(root2)
    headphones.title("HeadPhones Details")
    headphones.geometry("800x600")
    headphones.config(bg="black")
    Label(headphones,text=" Bluetooth Headphones",font=("palatino Linotype",26,"bold"),bg="black",fg="orange").pack(pady=20)
    #earbuds image
    img=Image.open(r"C:\Users\Mohan\Downloads\head.jpg")
    img=img.resize((300,250),Image.Resampling.LANCZOS)
    headphones_img=ImageTk.PhotoImage(img)
    img_label=Label(headphones,image=headphones_img,bg="black")
    img_label.image=headphones_img
    img_label.pack(pady=10)
    
    Label(headphones,text="Price:₹2,500",font=("Times New Roman",18,"bold"),fg="lightgreen",bg="black").pack(pady=5)
    #Bluetooth Headphones, Premium Active Noise Cancelling Wireless Headphones Over Ear, 50H Playtime, Hi-Res Audio, Deep Bass, Memory Foam Ear Cups for Travel, Home Office
    desc_text5=("Bluetooth Headphones\n""✔Premium Active Noise Cancelling Wireless Headphones Over Ear\n""✔ 50H Playtime, Hi-Res Audio\n" "✔ Deep Bass\n" "✔ Memory Foam Ear Cups for Travel, Home Office\n" )
    Label(headphones,text=desc_text5,font=("Times New Roman",14),fg="white",bg="black",justify="center").pack(pady=15)
    #backbutton
    Button(headphones,text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=headphones.destroy).pack(pady=20)
    #payment Button
   

    def pay_details6():
        pay = Toplevel(root2)
        pay.title("Camera Details")
        pay.geometry("800x600")
        pay.config(bg="black")
        Label(pay,text="Name :Bluetooth",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)

        Label(pay,text="Price:₹2,500",font=("Times New Roman", 18, "bold"),fg="white",bg="black").pack(pady=5)
        Label(pay,text="PAYMENT METHOD:",font=("Times New Roman", 18, "bold"),fg="lightgreen",bg="black").pack(pady=2)
        #QR CODE IMAGE
        img=Image.open(r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg")
        img=img.resize((300,250),Image.Resampling.LANCZOS)
        tab_img=ImageTk.PhotoImage(img)
        img_label=Label(pay,image=tab_img,bg="black")
        img_label.image=tab_img
        img_label.pack(pady=10)
        
    Button(headphones,text="BUYNOW",font=("Times New Roman",14),bg="orange",fg="black",width=12,command=pay_details6).pack(pady=20)







b6=Button(root2,text="▶",font=("Arial", 20, "bold"),fg="green",bg="black",command=open_headphones_details)
b6.place(x=1200,y=650)

def home():
    root2.destroy()
    import selection_page
# Back Button
Button(root2,
        text="⬅ Back",font=("Times New Roman", 14),bg="orange",fg="black",width=12,command=home).pack(pady=20)


root2.mainloop()
