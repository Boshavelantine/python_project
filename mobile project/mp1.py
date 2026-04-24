import tkinter as tk
from tkinter import *
from PIL import Image, ImageTk

root2 = tk.Tk()
root2.title("ELECTRONIC GADGETS")
root2.geometry("1600x900")
root2.config(bg="black")


# ---------- TITLE ----------

Label(
    root2,
    text="ELECTRONIC GADGETS 📱",
    font=("Palatino Linotype", 40, "bold"),
    bg="black",
    fg="orange"
).pack(pady=20)



# ================= CAMERA FUNCTION =================

def open_camera_details():

    cam = Toplevel(root2)
    cam.title("Camera Details")
    cam.geometry("900x650")
    cam.config(bg="black")

    Button(
        cam,
        text="⬅",
        font=("Arial", 20, "bold"),
        bg="orange",
        command=cam.destroy
    ).place(x=10, y=10)

    Label(
        cam,
        text="CANON CAMERAS",
        font=("Palatino Linotype", 30, "bold"),
        bg="black",
        fg="orange"
    ).pack(pady=10)

    image_list = [
        r"C:\Users\Mohan\Downloads\canon.webp",
        r"C:\Users\Mohan\Downloads\camera2.webp",
        r"C:\Users\Mohan\Downloads\camera3.webp"
    ]

    title_list = [
        "Canon EOS 1500D",
        "Canon EOS 5D",
        "Instax Mini"
    ]

    price_list = [
        "₹38,999",
        "₹45,000",
        "₹5,999"
    ]

    desc_list = [
        "24MP | WiFi",
        "4K Video",
        "Mini Camera"
    ]

    index = 0

    img_label = Label(cam, bg="black")
    img_label.pack(pady=10)

    title_lbl = Label(cam,font=("Arial",18,"bold"),fg="white",bg="black")
    title_lbl.pack()

    price_lbl = Label(cam,font=("Arial",16,"bold"),fg="lightgreen",bg="black")
    price_lbl.pack()

    desc_lbl = Label(cam,font=("Arial",14),fg="white",bg="black")
    desc_lbl.pack()


    def show_image(i):

        img = Image.open(image_list[i])
        img = img.resize((350,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        img_label.config(image=tk_img)
        img_label.image = tk_img

        title_lbl.config(text=title_list[i])
        price_lbl.config(text=price_list[i])
        desc_lbl.config(text=desc_list[i])


    show_image(index)


    def next_img():
        nonlocal index

        index += 1
        if index >= len(image_list):
            index = 0

        show_image(index)


    Button(
        cam,
        text=">",
        font=("Arial",25,"bold"),
        fg="white",
        bg="black",
        command=next_img
    ).place(x=1100,y=300)
        # ---------- BUY ----------

    def pay_details():

        pay = Toplevel(cam)
        pay.geometry("500x450")
        pay.config(bg="black")

        Label(
            pay,
            text=title_list[index],
            font=("Arial",18,"bold"),
            bg="black",
            fg="white"
        ).pack(pady=10)

        Label(
            pay,
            text=price_list[index],
            font=("Arial",16),
            bg="black",
            fg="lightgreen"
        ).pack(pady=5)

        img = Image.open(
            r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg"
        )

        img = img.resize((250,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        lbl = Label(pay, image=tk_img, bg="black")
        lbl.image = tk_img
        lbl.pack(pady=10)


    Button(
        cam,
        text="BUY NOW",
        font=("Arial",16,"bold"),
        bg="orange",
        command=pay_details
    ).pack(pady=10)
       

    

# ================= tablet FUNCTION =================

def open_tablet_details():

    tab= Toplevel(root2)
    tab.title("tablet details")
    tab.geometry("900x650")
    tab.config(bg="black")

    Button(
        tab,
        text="⬅",
        font=("Arial", 20, "bold"),
        bg="orange",
        command=tab.destroy
    ).place(x=10, y=10)

    Label(
        tab,
        text="TABLETS",
        font=("Palatino Linotype", 30, "bold"),
        bg="black",
        fg="orange"
    ).pack(pady=10)

    image_list = [
        r"C:\Users\Mohan\Downloads\tab22.avif",
        r"C:\Users\Mohan\Downloads\tab2.webp",
        r"C:\Users\Mohan\Downloads\tab3.jpg"
    ]

    title_list = [
        "ITablet",
        "Samsung Tablet",
        "Lenova Tablet"
    ]

    price_list = [
        "₹89,999",
        "₹22,000",
        "₹19,999"
    ]

    desc_list = ["Apple iPad Pro\n"
    "✔ 12.9 inch Display\n"
    "✔ M2 Chip Processor\n"
    "✔ 128GB Storage\n"
    "✔ WiFi + 5G\n"
    "✔ Best for Students & Editing",

    "Samsung Galaxy Tab\n"
    "✔ 11 inch Display\n"
    "✔ Snapdragon Processor\n"
    "✔ 8GB RAM\n"
    "✔ Android OS\n"
    "✔ Good Battery Backup",

    "Lenovo Tab M10\n"
    "✔ 10.1 inch Display\n"
    "✔ 4GB RAM\n"
    "✔ 64GB Storage\n"
    "✔ Dolby Sound\n"
    "✔ Budget Friendly Tablet"
]
    

    index = 0

    img_label = Label(tab, bg="black")
    img_label.pack(pady=10)

    title_lbl = Label(tab,font=("Arial",18,"bold"),fg="white",bg="black")
    title_lbl.pack()

    price_lbl = Label(tab,font=("Arial",16,"bold"),fg="lightgreen",bg="black")
    price_lbl.pack()

    desc_lbl = Label(tab,font=("Arial",14),fg="white",bg="black")
    desc_lbl.pack()


    def show_image(i):

        img = Image.open(image_list[i])
        img = img.resize((350,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        img_label.config(image=tk_img)
        img_label.image = tk_img

        title_lbl.config(text=title_list[i])
        price_lbl.config(text=price_list[i])
        desc_lbl.config(text=desc_list[i])


    show_image(index)


    def next_img():
        nonlocal index

        index += 1
        if index >= len(image_list):
            index = 0

        show_image(index)


    Button(
        tab,
        text=">",
        font=("Arial",25,"bold"),
        fg="white",
        bg="black",
        command=next_img
    ).place(x=1100,y=300)
        # ---------- BUY ----------
   # ---------- BUY ----------

    def pay_details():

        pay = Toplevel(cam)
        pay.geometry("500x450")
        pay.config(bg="black")

        Label(
            pay,
            text=title_list[index],
            font=("Arial",18,"bold"),
            bg="black",
            fg="white"
        ).pack(pady=10)

        Label(
            pay,
            text=price_list[index],
            font=("Arial",16),
            bg="black",
            fg="lightgreen"
        ).pack(pady=5)

        img = Image.open(
            r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg"
        )

        img = img.resize((250,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        lbl = Label(pay, image=tk_img, bg="black")
        lbl.image = tk_img
        lbl.pack(pady=10)


    Button(
        tab,
        text="BUY NOW",
        font=("Arial",16,"bold"),
        bg="orange",
        command=pay_details
    ).pack(pady=10)


# ================= headphone FUNCTION =================

def open_headphone_details():

    hp = Toplevel(root2)
    hp.title("Headphone details")
    hp.geometry("900x650")
    hp.config(bg="black")

    Button(
        hp,
        text="⬅",
        font=("Arial", 20, "bold"),
        bg="orange",
        command=hp.destroy
    ).place(x=10, y=10)

    Label(
        hp,
        text="HEADPHONES",
        font=("Palatino Linotype", 30, "bold"),
        bg="black",
        fg="orange"
    ).pack(pady=10)


    image_list = [
        r"C:\Users\Mohan\Downloads\hp1.avif",
        r"C:\Users\Mohan\Downloads\hp2.jpg",
        r"C:\Users\Mohan\Downloads\hp3.jpg"
    ]


    title_list = [
        "Sony WH-1000XM5",
        "Samsung Level U",
        "Wentronic Y02 ANC"
    ]


    price_list = [
        "₹29,999",
        "₹5,000",
        "₹7,999"
    ]


    desc_list = [

        "Sony WH-1000XM5\n"
        "✔ Active Noise Cancelling\n"
        "✔ 30 Hours Battery\n"
        "✔ Bluetooth 5.2\n"
        "✔ Premium Sound Quality",


        "Samsung Level U\n"
        "✔ Wireless Headphone\n"
        "✔ Good Bass\n"
        "✔ Light Weight\n"
        "✔ Long Battery Life",


        "Wentronic Y02 ANC\n"
        "✔ Noise Cancelling\n"
        "✔ Deep Bass\n"
        "✔ Comfortable Fit\n"
        "✔ Budget Friendly"
    ]


    index = 0


    img_label = Label(hp, bg="black")
    img_label.pack(pady=10)


    title_lbl = Label(
        hp,
        font=("Arial",18,"bold"),
        fg="white",
        bg="black"
    )
    title_lbl.pack()


    price_lbl = Label(
        hp,
        font=("Arial",16,"bold"),
        fg="lightgreen",
        bg="black"
    )
    price_lbl.pack()


    desc_lbl = Label(
        hp,
        font=("Arial",14),
        fg="white",
        bg="black",
        wraplength=500,
        justify="center"
    )
    desc_lbl.pack()



    def show_image(i):

        img = Image.open(image_list[i])
        img = img.resize((350,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        img_label.config(image=tk_img)
        img_label.image = tk_img

        title_lbl.config(text=title_list[i])
        price_lbl.config(text=price_list[i])
        desc_lbl.config(text=desc_list[i])


    show_image(index)



    def next_img():
        nonlocal index

        index += 1
        if index >= len(image_list):
            index = 0

        show_image(index)



    Button(
        hp,
        text=">",
        font=("Arial",25,"bold"),
        fg="white",
        bg="black",
        command=next_img
    ).place(x=1100, y=300)



    # ---------- BUY ----------

    def pay_details():

        current_title = title_list[index]
        current_price = price_list[index]

        pay = Toplevel(hp)
        pay.geometry("500x450")
        pay.config(bg="black")

        Label(
            pay,
            text=current_title,
            font=("Arial",18,"bold"),
            bg="black",
            fg="white"
        ).pack(pady=10)

        Label(
            pay,
            text=current_price,
            font=("Arial",16),
            bg="black",
            fg="lightgreen"
        ).pack(pady=5)


        img = Image.open(
            r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg"
        )

        img = img.resize((250,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        lbl = Label(pay, image=tk_img, bg="black")
        lbl.image = tk_img
        lbl.pack(pady=10)



    Button(
        hp,
        text="BUY NOW",
        font=("Arial",16,"bold"),
        bg="orange",
        command=pay_details
    ).pack(pady=10)

# ================= Watch FUNCTION =================

def open_watch_details():

    watch= Toplevel(root2)
    watch.title("Headphone details")
    watch.geometry("900x650")
    watch.config(bg="black")

    Button(
        watch,
        text="⬅",
        font=("Arial", 20, "bold"),
        bg="orange",
        command=watch.destroy
    ).place(x=10, y=10)

    Label(
        watch,
        text="WATCHES",
        font=("Palatino Linotype", 30, "bold"),
        bg="black",
        fg="orange"
    ).pack(pady=10)


    image_list = [
        r"C:\Users\Mohan\Downloads\w1.webp",
        r"C:\Users\Mohan\Downloads\w2.webp",
        r"C:\Users\Mohan\Downloads\w3.webp"
    ]


    title_list = [
        "Sonata",
        "Titan",
        "Fast Track"
    ]


    price_list = [
        "₹10,999",
        "₹7,000",
        "₹9,999"
    ]


    desc_list = ["Sonata Watch\n"
    "✔ Analog Watch\n"
    "✔ Water Resistant\n"
    "✔ Leather Strap\n"
    "✔ Long Life Battery\n"
    "✔ Stylish Design",


    "Titan Watch\n"
    "✔ Premium Metal Body\n"
    "✔ Quartz Movement\n"
    "✔ Scratch Resistant\n"
    "✔ Formal Wear\n"
    "✔ High Quality Build",


    "Fastrack Watch\n"
    "✔ Youth Style\n"
    "✔ Digital + Analog\n"
    "✔ Strong Strap\n"
    "✔ Trendy Look\n"
    "✔ Budget Friendly"
]


    index = 0


    img_label = Label(watch, bg="black")
    img_label.pack(pady=10)


    title_lbl = Label(
        watch,
        font=("Arial",18,"bold"),
        fg="white",
        bg="black"
    )
    title_lbl.pack()


    price_lbl = Label(
        watch,
        font=("Arial",16,"bold"),
        fg="lightgreen",
        bg="black"
    )
    price_lbl.pack()


    desc_lbl = Label(
        watch,
        font=("Arial",14),
        fg="white",
        bg="black",
        wraplength=500,
        justify="center"
    )
    desc_lbl.pack()



    def show_image(i):

        img = Image.open(image_list[i])
        img = img.resize((350,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        img_label.config(image=tk_img)
        img_label.image = tk_img

        title_lbl.config(text=title_list[i])
        price_lbl.config(text=price_list[i])
        desc_lbl.config(text=desc_list[i])


    show_image(index)



    def next_img():
        nonlocal index

        index += 1
        if index >= len(image_list):
            index = 0

        show_image(index)



    Button(
        watch,
        text=">",
        font=("Arial",25,"bold"),
        fg="white",
        bg="black",
        command=next_img
    ).place(x=1100, y=300)



    # ---------- BUY ----------

    def pay_details():

        current_title = title_list[index]
        current_price = price_list[index]

        pay = Toplevel(hp)
        pay.geometry("500x450")
        pay.config(bg="black")

        Label(
            pay,
            text=current_title,
            font=("Arial",18,"bold"),
            bg="black",
            fg="white"
        ).pack(pady=10)

        Label(
            pay,
            text=current_price,
            font=("Arial",16),
            bg="black",
            fg="lightgreen"
        ).pack(pady=5)


        img = Image.open(
            r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg"
        )

        img = img.resize((250,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        lbl = Label(pay, image=tk_img, bg="black")
        lbl.image = tk_img
        lbl.pack(pady=10)



    Button(
        watch,
        text="BUY NOW",
        font=("Arial",16,"bold"),
        bg="orange",
        command=pay_details
    ).pack(pady=10)


# ================= SPEAKER FUNCTION =================

def open_sp_details():

    sp= Toplevel(root2)
    sp.title("Headphone details")
    sp.geometry("900x650")
    sp.config(bg="black")

    Button(
        sp,
        text="⬅",
        font=("Arial", 20, "bold"),
        bg="orange",
        command=sp.destroy
    ).place(x=10, y=10)

    Label(
        sp,
        text="SPEAKER",
        font=("Palatino Linotype", 30, "bold"),
        bg="black",
        fg="orange"
    ).pack(pady=10)


    image_list = [
        r"C:\Users\Mohan\Downloads\s3.webp",
        r"C:\Users\Mohan\Downloads\s2.webp",
        r"C:\Users\Mohan\Downloads\s1.webp"
    ]


    title_list = [
        "Marshall Acton III - Wireless Speaker",
        "Zerbonics",
        "JBL PartyBox Encore Essential - Portable Bluetooth Speaker"
    ]


    price_list = [
        "₹39,999",
        "₹17,000",
        "₹9,999"
    ]


    desc_list = [

    "Marshall Acton III\n"
    "✔ Wireless Bluetooth Speaker\n"
    "✔ Deep Bass Sound\n"
    "✔ Premium Build\n"
    "✔ Home Theater Use\n"
    "✔ High Volume Output",


    "Zebronics Speaker\n"
    "✔ Bluetooth Speaker\n"
    "✔ RGB Lights\n"
    "✔ USB / AUX Support\n"
    "✔ Good Battery Backup\n"
    "✔ Budget Friendly",


    "JBL PartyBox Encore\n"
    "✔ Portable Speaker\n"
    "✔ Powerful Bass\n"
    "✔ Party Lights\n"
    "✔ Mic Support\n"
    "✔ Long Battery Life"
]

    index = 0


    img_label = Label(sp, bg="black")
    img_label.pack(pady=10)


    title_lbl = Label(
        sp,
        font=("Arial",18,"bold"),
        fg="white",
        bg="black"
    )
    title_lbl.pack()


    price_lbl = Label(
        sp,
        font=("Arial",16,"bold"),
        fg="lightgreen",
        bg="black"
    )
    price_lbl.pack()


    desc_lbl = Label(
        sp,
        font=("Arial",14),
        fg="white",
        bg="black",
        wraplength=500,
        justify="center"
    )
    desc_lbl.pack()



    def show_image(i):

        img = Image.open(image_list[i])
        img = img.resize((350,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        img_label.config(image=tk_img)
        img_label.image = tk_img

        title_lbl.config(text=title_list[i])
        price_lbl.config(text=price_list[i])
        desc_lbl.config(text=desc_list[i])


    show_image(index)



    def next_img():
        nonlocal index

        index += 1
        if index >= len(image_list):
            index = 0

        show_image(index)



    Button(
        sp,
        text=">",
        font=("Arial",25,"bold"),
        fg="white",
        bg="black",
        command=next_img
    ).place(x=1100, y=300)



    # ---------- BUY ----------

    def pay_details():

        current_title = title_list[index]
        current_price = price_list[index]

        pay = Toplevel(hp)
        pay.geometry("500x450")
        pay.config(bg="black")

        Label(
            pay,
            text=current_title,
            font=("Arial",18,"bold"),
            bg="black",
            fg="white"
        ).pack(pady=10)

        Label(
            pay,
            text=current_price,
            font=("Arial",16),
            bg="black",
            fg="lightgreen"
        ).pack(pady=5)


        img = Image.open(
            r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg"
        )

        img = img.resize((250,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        lbl = Label(pay, image=tk_img, bg="black")
        lbl.image = tk_img
        lbl.pack(pady=10)



    Button(
        sp,
        text="BUY NOW",
        font=("Arial",16,"bold"),
        bg="orange",
        command=pay_details
    ).pack(pady=10)




# ================= EARBUDS FUNCTION =================

def open_earbuds_details():

    eb = Toplevel(root2)
    eb.title("Earbuds details")
    eb.geometry("900x650")
    eb.config(bg="black")


    Button(
        eb,
        text="⬅",
        font=("Arial", 20, "bold"),
        bg="orange",
        command=eb.destroy
    ).place(x=10, y=10)


    Label(
        eb,
        text="EARBUDS",
        font=("Palatino Linotype", 30, "bold"),
        bg="black",
        fg="orange"
    ).pack(pady=10)



    image_list = [
        r"C:\Users\Mohan\Downloads\er1.webp",
        r"C:\Users\Mohan\Downloads\er2.jpg",
        r"C:\Users\Mohan\Downloads\er3.webp"
    ]


    title_list = [
        "Samsung Airpods",
        "Galaxy Airdopes",
        "Mivi Buds  Air"
    ]


    price_list = [
        "₹4,999",
        "₹2,999",
        "₹899"
    ]


    desc_list = [

        "Samsung AirPods Pro\n"
        "✔ Active Noise Cancellation\n"
        "✔ Spatial Audio\n"
        "✔ Wireless Charging\n"
        "✔ Premium Sound\n"
        "✔ Long Battery",


        "Galaxy Airdopes\n"
        "✔ Bluetooth 5.0\n"
        "✔ Deep Bass\n"
        "✔ Touch Control\n"
        "✔ Fast Charging\n"
        "✔ Budget Friendly",


        "Mivi Buds Air\n"
        "✔ Low Latency Mode\n"
        "✔ Good Battery\n"
        "✔ Clear Sound\n"
        "✔ Comfortable Fit\n"
        "✔ Stylish Design"
    ]


    index = 0


    img_label = Label(eb, bg="black")
    img_label.pack(pady=10)


    title_lbl = Label(
        eb,
        font=("Arial",18,"bold"),
        fg="white",
        bg="black"
    )
    title_lbl.pack()


    price_lbl = Label(
        eb,
        font=("Arial",16,"bold"),
        fg="lightgreen",
        bg="black"
    )
    price_lbl.pack()


    desc_lbl = Label(
        eb,
        font=("Arial",14),
        fg="white",
        bg="black",
        wraplength=500,
        justify="center"
    )
    desc_lbl.pack()



    def show_image(i):

        img = Image.open(image_list[i])
        img = img.resize((350,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        img_label.config(image=tk_img)
        img_label.image = tk_img

        title_lbl.config(text=title_list[i])
        price_lbl.config(text=price_list[i])
        desc_lbl.config(text=desc_list[i])


    show_image(index)



    def next_img():
        nonlocal index

        index += 1
        if index >= len(image_list):
            index = 0

        show_image(index)



    Button(
        eb,
        text=">",
        font=("Arial",25,"bold"),
        fg="white",
        bg="black",
        command=next_img
    ).place(x=1100, y=300)



    # ---------- BUY ----------

    def pay_details():

        current_title = title_list[index]
        current_price = price_list[index]

        pay = Toplevel(eb)
        pay.geometry("500x450")
        pay.config(bg="black")

        Label(
            pay,
            text=current_title,
            font=("Arial",18,"bold"),
            bg="black",
            fg="white"
        ).pack(pady=10)

        Label(
            pay,
            text=current_price,
            font=("Arial",16),
            bg="black",
            fg="lightgreen"
        ).pack(pady=5)


        img = Image.open(
            r"C:\Users\Mohan\Downloads\WhatsApp Image 2026-02-22 at 7.07.57 PM.jpeg"
        )

        img = img.resize((250,250), Image.Resampling.LANCZOS)

        tk_img = ImageTk.PhotoImage(img)

        lbl = Label(pay, image=tk_img, bg="black")
        lbl.image = tk_img
        lbl.pack(pady=10)



    Button(
        eb,
        text="BUY NOW",
        font=("Arial",16,"bold"),
        bg="orange",
        command=pay_details
    ).pack(pady=10)    

# ================= GADGETS PAGE BUTTONS =================

frame = Frame(root2, bg="black")
frame.pack(pady=50)


Button(
    frame,
    text="📷 CAMERA",
    font=("Arial",20,"bold"),
    width=15,
    bg="orange",
    command=open_camera_details
).grid(row=0, column=0, padx=30, pady=30)


Button(
    frame,
    text="📱 TABLET",
    font=("Arial",20,"bold"),
    width=15,
    bg="orange",command=open_tablet_details
).grid(row=0, column=1, padx=30, pady=30)


Button(
    frame,
    text="🎧 HEADPHONE",
    font=("Arial",20,"bold"),
    width=15,
    bg="orange",command=open_headphone_details
).grid(row=0, column=2, padx=30, pady=30)


Button(
    frame,
    text="⌚ WATCH",
    font=("Arial",20,"bold"),
    width=15,
    bg="orange",command=open_watch_details
).grid(row=1, column=0, padx=30, pady=30)


Button(
    frame,
    text="🔊 SPEAKER",
    font=("Arial",20,"bold"),
    width=15,
    bg="orange",command=open_sp_details
).grid(row=1, column=1, padx=30, pady=30)


Button(
    frame,
    text="🎵 EARBUDS",
    font=("Arial",20,"bold"),
    width=15,
    bg="orange",command=open_earbuds_details
).grid(row=1, column=2, padx=30, pady=30)

#back to main
def home():
    root2.destroy()
    import main_page
    
Button(
    frame,
    text="Back to Home",
    font=("Arial",20,"bold"),
    width=15,
    bg="white",command=home).grid(row=25, column=1, padx=30, pady=30)





root2.mainloop()
