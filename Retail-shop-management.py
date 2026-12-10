from tkinter import*
from tkinter import messagebox
r=Tk()
r.geometry("1500x1500")                       
def login():
    if(e3.get()=="admin" and e4.get()=="123"):
        messagebox.showinfo("hi customer","login completed")
        r.destroy()
        store()
    else:
        messagebox.showerror("login failed","please enter valid information")
l1=Label(r,text="WELCOME TO SM RETAIL STORE",font=("Lucida Handwriting","15")).place(x=495,y=190)
l2=Label(r,text="Customer login page",font=("Monotype Corsiva",15)).place(x=583,y=240)
l3=Label(r,text="Name",font=("Monotype Corsiva",13)).place(x=506,y=290)
e3=Entry(r,width=40)
e3.place(x=580,y=293)
l4=Label(r,text="Mobile",font=("Monotype Corsiva",13)).place(x=506,y=330)
e4=Entry(r,width=40,show="*")
e4.place(x=580,y=333)
b1=Button(r,text="login",font="30",bg="#009688",fg="white",activebackground="#009688",activeforeground="black",command=login).place(x=630,y=400)

def store():
    global checkbox1, checkbox2, checkbox3, checkbox4, checkbox5, checkbox6, checkbox7, checkbox8, checkbox9, checkbox10
    global sb1, sb2, sb3, sb4, sb5, sb6, sb7, sb8, sb9, sb10
    global img2
    r=Tk()
    r.geometry("1500x1500")
    l1=Label(r,text="Tex Retail Store",font=("Lucida Handwriting","15")).place(x=585,y=70)
    l2=Label(r,text="Products",font=("Lucida Handwriting","12")).place(x=555,y=120)
    l3=Label(r,text="Qty",font=("Lucida Handwriting","12")).place(x=762,y=120)    
    def confirm():
        if checkbox1.get() == 1:
            sb1.config(state="normal")
        else:
            sb1.config(state="disabled")
        if checkbox2.get() == 1:
            sb2.config(state="normal")
        else:
            sb2.config(state="disabled")
        if checkbox3.get() == 1:
            sb3.config(state="normal")
        else:
            sb3.config(state="disabled")
        if checkbox4.get() == 1:
            sb4.config(state="normal")
        else:
            sb4.config(state="disabled")
        if checkbox5.get() == 1:
            sb5.config(state="normal")
        else:
            sb5.config(state="disabled")
        if checkbox6.get() == 1:
            sb6.config(state="normal")
        else:
            sb6.config(state="disabled")
        if checkbox7.get() == 1:
            sb7.config(state="normal")
        else:
            sb7.config(state="disabled")
        if checkbox8.get() == 1:
            sb8.config(state="normal")
        else:
            sb8.config(state="disabled")

        if checkbox9.get() == 1:
            sb9.config(state="normal")
        else:
            sb9.config(state="disabled")

        if checkbox10.get() == 1:
            sb10.config(state="normal")
        else:
            sb10.config(state="disabled")
    checkbox1=IntVar()
    checkbox2=IntVar()
    checkbox3=IntVar()
    checkbox4=IntVar()
    checkbox5=IntVar()
    checkbox6=IntVar()
    checkbox7=IntVar()
    checkbox8=IntVar()
    checkbox9=IntVar()
    checkbox10=IntVar()
    cb1=Checkbutton(r,text="Maida(40/kg)",variable=checkbox1,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb1.place(x=510,y=160)
    cb2=Checkbutton(r,text="Atta(45/kg)",variable=checkbox2,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb2.place(x=510,y=200)
    cb3=Checkbutton(r,text="Gram flour(30/kg)",variable=checkbox3,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb3.place(x=510,y=240)
    cb4=Checkbutton(r,text="Tooth paste(60/qty)",variable=checkbox4,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb4.place(x=510,y=280)
    cb5=Checkbutton(r,text="Face wash(80/qty)",variable=checkbox5,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb5.place(x=510,y=320)
    cb6=Checkbutton(r,text="Lipbalm(25/qty)",variable=checkbox6,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb6.place(x=510,y=360)
    cb7=Checkbutton(r,text="Shampoo(100/qty)",variable=checkbox7,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb7.place(x=510,y=400)
    cb8=Checkbutton(r,text="Conditioner(150/qty)",variable=checkbox8,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb8.place(x=510,y=440)
    cb9=Checkbutton(r,text="Hair oil(60/qty)",variable=checkbox9,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb9.place(x=510,y=480)
    cb10=Checkbutton(r,text="Tissues(60/qty)",variable=checkbox10,onvalue=1,offvalue=0,width=15,font=("Monotype Corsiva",14),command=confirm)
    cb10.place(x=510,y=520)
    sb1=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb1.place(x=763,y=164)
    sb2=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb2.place(x=763,y=204)
    sb3=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb3.place(x=763,y=244)
    sb4=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb4.place(x=763,y=284)
    sb5=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb5.place(x=763,y=324)
    sb6=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb6.place(x=763,y=364)
    sb7=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb7.place(x=763,y=404)
    sb8=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb8.place(x=763,y=444)
    sb9=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb9.place(x=763,y=484)
    sb10=Spinbox(r,width=3,font=("Monotype Corsiva","13"),from_=0,to=10,state="disabled")
    sb10.place(x=763,y=524)
    Button(r, text="Confirm Products", command=show_summary,bg="#009688",fg="white",activebackground="#009688",activeforeground="white").place(x=660, y=600)
    Button(r, text="Back", command=lambda: r.destroy(),bg="#009688",fg="white",activebackground="#009688",activeforeground="white").place(x=570, y=600)

def show_summary():
    prices = {
        "Maida": 40,
        "Atta": 45,
        "Gram flour": 30,
        "Tooth paste": 60,
        "Face wash": 80,
        "Lipbalm": 25,
        "Shampoo": 100,
        "Conditioner": 150,
        "Hair oil": 60,
        "Tissues": 60
    }

    items = []
    total = 0

    if checkbox1.get() == 1:
        qty = int(sb1.get())
        amt = qty * prices["Maida"]
        items.append(("Maida", qty, 40, amt))
        total += amt
    if checkbox2.get() == 1:
        qty = int(sb2.get())
        amt = qty * prices["Atta"]
        items.append(("Atta", qty, 45, amt))
        total += amt
    if checkbox3.get() == 1:
        qty = int(sb3.get())
        amt = qty * prices["Gram flour"]
        items.append(("Gram flour", qty, 30, amt))
        total += amt
    if checkbox4.get() == 1:
        qty = int(sb4.get())
        amt = qty * prices["Tooth paste"]
        items.append(("Tooth paste", qty, 60, amt))
        total += amt
    if checkbox5.get() == 1:
        qty = int(sb5.get())
        amt = qty * prices["Face wash"]
        items.append(("Face wash", qty, 80, amt))
        total += amt
    if checkbox6.get() == 1:
        qty = int(sb6.get())
        amt = qty * prices["Lipbalm"]
        items.append(("Lipbalm", qty, 25, amt))
        total += amt
    if checkbox7.get() == 1:
        qty = int(sb7.get())
        amt = qty * prices["Shampoo"]
        items.append(("Shampoo", qty, 100, amt))
        total += amt
    if checkbox8.get() == 1:
        qty = int(sb8.get())
        amt = qty * prices["Conditioner"]
        items.append(("Conditioner", qty, 150, amt))
        total += amt
    if checkbox9.get() == 1:
        qty = int(sb9.get())
        amt = qty * prices["Hair oil"]
        items.append(("Hair oil", qty, 60, amt))
        total += amt
    if checkbox10.get() == 1:
        qty = int(sb10.get())
        amt = qty * prices["Tissues"]
        items.append(("Tissues", qty, 60, amt))
        total += amt

    if not items:
        messagebox.showerror("Hi Customer", "Please select at least one product.")
    else:
        r=Tk()
        r.geometry("1500x1500")
        r.config(bg="lavender blush")
        r.title("Order Summary")
        Label(r, text="Order Summary", font=("Lucida Handwriting","15"),bg="lavender blush").place(x=600, y=100)
        Label(r, text="Product", font=("Monotype Corsiva",13),bg="lavender blush").place(x=500, y=150)
        Label(r, text="Price", font=("Monotype Corsiva",13),bg="lavender blush").place(x=680, y=150)
        Label(r, text="Qty", font=("Monotype Corsiva",13),bg="lavender blush").place(x=770, y=150)
        Label(r, text="Total", font=("Monotype Corsiva",13),bg="lavender blush").place(x=820, y=150)

        y = 190
        for name, qty, price, amt in items:
            Label(r, text=name,bg="lavender blush",font=("Monotype Corsiva",13)).place(x=500, y=y)
            Label(r, text=f"Rs.{price}",bg="lavender blush",font=("Monotype Corsiva",13)).place(x=680, y=y)
            Label(r, text=qty,bg="lavender blush",font=("Monotype Corsiva",13)).place(x=770, y=y)
            Label(r, text=f"Rs.{amt}",bg="lavender blush",font=("Monotype Corsiva",13)).place(x=820, y=y)
            y += 30  

        Label(r, text=f"Total Amount = Rs.{total}", font=("Lucida Handwriting","15"),bg="lavender blush").place(x=600, y=y + 20)
        Button(r, text="Confirm Order", bg="#009688", fg="white", activebackground="#009688", activeforeground="white", command=lambda: messagebox.showinfo("Order", "Your order is confirmed!")).place(x=720, y=y + 70)
        Button(r, text="Back", command=lambda: r.destroy(),bg="#009688",fg="white",activebackground="#009688",activeforeground="white").place(x=590, y=y+70)

r.mainloop()          
           

