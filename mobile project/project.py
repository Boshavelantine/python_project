import tkinter as tk
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import re

# ---------- DATABASE ----------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1310",
    database="showroom"
)

cursor = conn.cursor()

create_table = """
CREATE TABLE IF NOT EXISTS mobile(
    name VARCHAR(20),
    phone VARCHAR(15),
    Age VARCHAR(5),
    location VARCHAR(100))
"""

cursor.execute(create_table)
conn.commit()

cursor.close()
conn.close()

# ---------- GUI ----------

a = tk.Tk()
a.geometry("1600x800")
a.config(bg="black")
a.title("Mobile ShowRoom")
a.state("zoomed")

main_frame = tk.Frame(a, bg="black")
main_frame.place(relwidth=1, relheight=1)

# background image
bg_img = Image.open(r"C:\Users\Mohan\Downloads\bggg2.jpg")
bg_img = bg_img.resize((1540, 900))
bg_photo = ImageTk.PhotoImage(bg_img)

bg_label = tk.Label(main_frame, image=bg_photo)
bg_label.image = bg_photo
bg_label.place(x=0, y=0)

# ---------- TITLE ----------

l1 = Label(a,text="DIGITAL MART 📱",
font=("Palatino Linotype",40),bg="black",fg="white")
l1.pack()

l2 = Label(a,text="REGISTER",
font=("Palatino Linotype",30),bg="black",fg="white")
l2.place(x=610,y=135)

# ---------- NAME ----------

l3 = Label(a,text="Enter your Name",
font=("Palatino Linotype",25),bg="black",fg="white")
l3.place(x=500,y=250)

e3 = Entry(a,width=20,font=("Palatino Linotype",25),
bg="black",fg="white",insertbackground="white")
e3.place(x=800,y=250)

# ---------- PHONE ----------

l4 = Label(a,text="Enter Ph Number",
font=("Palatino Linotype",25),bg="black",fg="white")
l4.place(x=500,y=350)

e4 = Entry(a,width=20,font=("Palatino Linotype",25),
bg="black",fg="white",insertbackground="white")
e4.place(x=800,y=350)


# ---------- LOCATION (COMBOBOX) ----------
from tkinter import ttk
l6 = Label(a,text="Select Location",
font=("Palatino Linotype",25),bg="black",fg="white")
l6.place(x=500,y=450)

districts = [
"Chennai","Coimbatore","Madurai","Salem","Tiruchirappalli",
"Tirunelveli","Erode","Vellore","Thoothukudi","Dindigul",
"Thanjavur","Kanchipuram","Karur","Krishnagiri","Nagapattinam",
"Namakkal","Perambalur","Pudukkottai","Ramanathapuram",
"Sivagangai","Tenkasi","Theni","Tirupathur","Tiruppur",
"Tiruvallur","Tiruvannamalai","Tiruvarur","Viluppuram",
"Virudhunagar","Ariyalur","Cuddalore","Dharmapuri",
"Kallakurichi","Kanyakumari","Mayiladuthurai","Nilgiris"
]

e6 = ttk.Combobox(
    a,
    values=districts,
    font=("Palatino Linotype",22),
    width=18,
    state="readonly"
)

e6.place(x=800,y=450)
e6.set("Only District In TN")
# ---------- REGISTER FUNCTION ----------

def register():

    name = e3.get()
    phone_num = e4.get()
   
    location = e6.get()

    errors = []

    # empty validation
    if name == "":
        errors.append("Name is required")

    if phone_num == "":
        errors.append("Phone number is required")

    if location == "":
        errors.append("logation is required")

    # name validation
    if name and not name.isalpha():
        errors.append("Name must contain only alphabets")

    # phone validation
    if phone_num and not re.match("^[6-9][0-9]{9}$", phone_num):
        errors.append("Phone must be 10 digits and start with 6,7,8,9")

    # show all errors in one messagebox
    if errors:
        messagebox.showerror("Validation Error","\n".join(errors))
        return

    try:

        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1310",
            database="showroom"
        )

        cursor = conn.cursor()

        sql = "INSERT INTO mobile (name,phone,location) VALUES (%s,%s,%s)"
        val = (name,phone_num,location)

        cursor.execute(sql,val)
        conn.commit()

        messagebox.showinfo("Success","Registered Successfully ✅")

        cursor.close()
        conn.close()

        a.destroy()
        import selection_page

    except Exception as e:
        messagebox.showerror("Database Error",str(e))

# ---------- BUTTON ----------

b1 = Button(a,text="Enter",
font=("Palatino Linotype",25),
bg="black",fg="white",
width=5,
command=register)

b1.place(x=650,y=650)

a.mainloop()
