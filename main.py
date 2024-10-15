import tkinter
from PIL import Image, ImageTk
from tkinter import Label, PhotoImage

root = tkinter.Tk()
root.title("Guilty Bytes")
root.geometry("500x600") 

# Load the background image
ipath = PhotoImage(file="E:\OneDrive\Documents\GitHub\Python-Mini-Project\Screenshot 2024-10-12 182534.png")
bg_im = tkinter.Label(root, image=ipath)
bg_im.place(relheight=1, relwidth=1)  


l1 = tkinter.Label(root, text="Username", font=("Arial", 14, "bold"), fg="#914F1E")  
l1.place(relx=0.5, rely=0.4, anchor='center')  

l2 = tkinter.Label(root, text="Password", font=("Arial", 14, "bold"), fg="#914F1E")  
l2.place(relx=0.5, rely=0.5, anchor='center')  

e1 = tkinter.Text(root, width=14, height=2)
e1.place(relx=0.5, rely=0.45, anchor='center')  

e2 = tkinter.Text(root,width=14,height=2)  
e2.place(relx=0.5, rely=0.55, anchor='center')  


def dashboard():
    # New frame for home page
    f = tkinter.Frame(root)
    f.place(relwidth=1, relheight=1)

    # Apply background to the home frame
    l6 = Label(f, text="", bg="#FEEFAD")  # bright yellow
    l6.place(relheight=1, relwidth=1)

    # Home Page 
    def hp():
        pu = tkinter.Toplevel(root)
        pu.title("Alert")
        pu.geometry("300x200")

        pu_l1 = Label(pu, text="You are already at Home Page", font=("Arial", 14))
        pu_l1.pack(pady=20)

        cb = tkinter.Button(pu, text="Close", command=pu.destroy)
        cb.pack(pady=10)

    l3 = Label(f, text="", bg="#FFBF78")
    l3.place(width=1291, height=95, relx=0.08, rely=0.1)

    # Button to show home page alert
    b2 = tkinter.Button(l3, text="Home Page", font=("Arial", 12), bg="#9B4444", fg="#EEEEEE", command=hp)
    b2.place(relx=0.3, rely=0.5, anchor='center')

    # The Builders 
    def we(): 
        fa = tkinter.Frame(root)
        fa.place(relwidth=1, relheight=1)

        # Apply background to the "Contact Developers" frame
        l6 = Label(fa, text="", bg="#FFE0B5")  # light brown
        l6.place(relheight=1, relwidth=1) 

        # Label for "Contact Developers"
        l7 = Label(fa, text="Contact Developers", font=("Poppins", 24, "bold"), fg="#000000", bg="#FFE0B5")
        l7.place(relx=0.5, rely=0.1, anchor='center')

        # Developer details
        l8 = Label(fa, text="1. Parul Mangesh Bhople", font=("Poppins", 16, "bold"), fg="#001F3F", bg="#FFE0B5")
        l8.place(relx=0.5, rely=0.3, anchor='center')
        l9 = Label(fa, text="parul24comp@student.mes.ac.in", font=("Poppins", 16, "bold"), fg="#001F3F", bg="#FFE0B5")
        l9.place(relx=0.5, rely=0.35, anchor='center')

        l10 = Label(fa, text="2. Manal Hifzan Ulde", font=("Poppins", 16, "bold"), fg="#001F3F", bg="#FFE0B5")
        l10.place(relx=0.5, rely=0.5, anchor='center')
        l11 = Label(fa, text="manal24comp@student.mes.ac.in", font=("Poppins", 16, "bold"), fg="#001F3F", bg="#FFE0B5")
        l11.place(relx=0.5, rely=0.55, anchor='center')

        l12 = Label(fa, text="3. Priya Narayan Amrolkar", font=("Poppins", 16, "bold"), fg="#001F3F", bg="#FFE0B5")
        l12.place(relx=0.5, rely=0.7, anchor='center')
        l13 = Label(fa, text="apriya24comp@student.mes.ac.in", font=("Poppins", 16, "bold"), fg="#001F3F", bg="#FFE0B5")
        l13.place(relx=0.5, rely=0.75, anchor='center')  

        # Back button to return to the home frame
        back_button = tkinter.Button(fa, text="BACK", font=("Poppins", 14, "bold"), bg="#BEDC74", fg="#000000", command=lambda: back_op(fa))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")

        fa.pack(fill="both", expand=True)  # Show the "Contact Developers" frame

    # Function to show home frame
    def back_op(current_frame):
        current_frame.pack_forget()  # Hide the current frame (Contact Developers)
        f.pack(fill="both", expand=True)  # Show the home frame

    # Button to navigate to the "Contact Developers" frame
    b3 = tkinter.Button(l3, text="The Builders", font=("Arial", 12), bg="#9B4444", fg="#EEEEEE", command=lambda: [f.pack_forget(), we()])
    b3.place(relx=0.6, rely=0.5, anchor='center')


    b3 = tkinter.Button(l3, text="The Builders", font=("Arial", 12), bg="#9B4444", fg="#EEEEEE",command=we)
    b3.place(relx=0.4, rely=0.5, anchor='center') 

    b4 = tkinter.Button(l3, text="Quick Tips", font=("Arial", 12), bg="#9B4444", fg="#EEEEEE")
    b4.place(relx=0.5, rely=0.5, anchor='center') 

    b5 = tkinter.Button(l3, text="Add a note", font=("Arial", 12), bg="#9B4444", fg="#EEEEEE")
    b5.place(relx=0.6, rely=0.5, anchor='center') 

    b6 = tkinter.Button(l3, text="Show weekly stats", font=("Arial", 12), bg="#9B4444", fg="#EEEEEE")
    b6.place(relx=0.7, rely=0.5, anchor='center')

    # Heading "WHAT ARE YOU GUILTY FOR?"
    l4=Label(f,text="WHAT ARE YOU GUILTY FOR ?",font=("Times New Roman", 18, "bold"), fg="#914F1E",bg="#FEEFAD")
    l4.place(relx=0.5,rely=0.4,anchor='center')

    #Heading "Guilty bytes ask you..."
    l5 = Label(f, text="Guilty Bytes ask you...", font=("Poppins", 16, "bold"), fg="#914F1E",bg="#FEEFAD")
    l5.place(relx=0.5, rely=0.3, anchor='center')  

    #starts the functionality of each food button and sub button below:
    
    def fun_snacks():
    # New window
        fb = tkinter.Frame(root)
        fb.place(relwidth=1, relheight=1)
    
    # Apply background
        l6 = Label(fb, text="", bg="#FEEFAD")  # bright yellow
        l6.place(relheight=1, relwidth=1)

    # Snacks label
        snacks_q = Label(fb, text="SNACKS--- tastes divine, but my health is crying!",bg="#A02334", fg="#F1DEC6", font=("Poppins", 14, "bold"))
        snacks_q.place(relx=0.5, rely=0.2, anchor='center')

    # Snacks options
        samosa = tkinter.Checkbutton(fb, text="Samosa", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3)
        samosa.place(relx=0.5, rely=0.4, anchor='center')
        vadapao = tkinter.Checkbutton(fb, text="Vada Pao", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3)
        vadapao.place(relx=0.5, rely=0.5, anchor='center')
        chips = tkinter.Checkbutton(fb, text="Chips", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3)
        chips.place(relx=0.5, rely=0.6, anchor='center')
        maida_items = tkinter.Checkbutton(fb, text="Maida Items", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3)
        maida_items.place(relx=0.5, rely=0.7, anchor='center')

    # Submit button
        snack_button = tkinter.Button(fb, text="Submit", font=("Poppins", 14, "bold"),bg="#347928", fg="#FCCD2A", padx=30, pady=10)
        snack_button.place(relx=0.5, rely=0.9, anchor='center')

        back_button=tkinter.Button(fb,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fb))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fb.pack(fill='both',expand=True)
    def back_op2(cf2):
        cf2.pack_forget()
        f.pack(fill='both',expand=True)

    snack_b = tkinter.Button(f, text="Snacks", font=("Poppins", 14, "bold"),fg="#FFDC7F", bg="#000000", width=16, height=2, anchor='center', command=lambda:[f.pack_forget(),fun_snacks()])
    snack_b.place(relx=0.25, rely=0.5, anchor='center')
# Snacks button
    snack_b = tkinter.Button(f, text="Snacks", font=("Poppins", 14, "bold"),fg="#FFDC7F", bg="#000000", width=16, height=2, anchor='center', command=fun_snacks)
    snack_b.place(relx=0.25, rely=0.5, anchor='center')


    #----------------------------------------------------------------
    def fun_fastfood():
        #new window
        fc = tkinter.Frame(root)
        fc.place(relwidth=1, relheight=1)
        # Apply background
        l6=Label(fc,text="",bg="#FEEFAD") #bright yellow
        l6.place(relheight=1,relwidth=1)

        ff_q=Label(fc,text="FAST FOOD--- Every bite of fast food whispers, 'This isn’t good for you!!",fg="#000000",font=("Poppins", 14, "bold"))
        ff_q.place(relx=0.5,rely=0.2,anchor='center')

        chosen=tkinter.IntVar()
        burger = tkinter.Checkbutton(fc, text="Burger",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        burger.place(relx=0.5,rely=0.4,anchor='center')
        pizza = tkinter.Checkbutton(fc, text="Pizza",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        pizza.place(relx=0.5,rely=0.5,anchor='center')
        fries = tkinter.Checkbutton(fc, text="Fries",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        fries.place(relx=0.5,rely=0.6,anchor='center')
        chinese = tkinter.Checkbutton(fc, text="Chinese",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        chinese.place(relx=0.5,rely=0.7,anchor='center') 

        ff_button=tkinter.Button(fc,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10) 
        ff_button.place(relx=0.5,rely=0.9,anchor='center')

        back_button=tkinter.Button(fc,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fc))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fc.pack(fill='both',expand=True)
    def back_op2(cf3):
        cf3.pack_forget()
        f.pack(fill='both',expand=True)

    #FastFood
    FastFood_b=tkinter.Button(f,text="Fast Food",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=lambda:[f.pack_forget(),fun_snacks()])
    FastFood_b.place(relx=0.45, rely=0.5, anchor='center')
    FastFood_b=tkinter.Button(f,text="Fast Food",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=fun_fastfood)
    FastFood_b.place(relx=0.45, rely=0.5, anchor='center')
    #----------------------------------------------------------------

    def fun_bakedfoods():
        #new window
        fd = tkinter.Frame(root)
        fd.place(relwidth=1, relheight=1)
        # Apply background
        l6=Label(fd,text="",bg="#FEEFAD") #bright yellow
        l6.place(relheight=1,relwidth=1)

        ff_q=Label(fd,text="BAKERY PRODUCTS--- My sweet escape and guilty pleasure!!",bg="#A02334",fg="#F1DEC6",font=("Poppins", 14, "bold"))
        ff_q.place(relx=0.5,rely=0.2,anchor='center')

        chosen=tkinter.IntVar()
        cake = tkinter.Checkbutton(fd, text="Cake",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        cake.place(relx=0.5,rely=0.4,anchor='center')
        pastrie = tkinter.Checkbutton(fd, text="Pastrie",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        pastrie.place(relx=0.5,rely=0.5,anchor='center')
        muffins = tkinter.Checkbutton(fd, text="Muffins",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        muffins.place(relx=0.5,rely=0.6,anchor='center')
        ppuffs = tkinter.Checkbutton(fd, text="Paneer Puffs",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        ppuffs.place(relx=0.5,rely=0.7,anchor='center') 

        ff_button=tkinter.Button(fd,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10) 
        ff_button.place(relx=0.5,rely=0.9,anchor='center') 

        back_button=tkinter.Button(fd,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fd))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fd.pack(fill='both',expand=True)
    def back_op2(cf4):
        cf4.pack_forget()
        f.pack(fill='both',expand=True)

    #Baked foods
    bake_b=tkinter.Button(f,text="Baked Food",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=lambda:[f.pack_forget(),fun_bakedfoods()])
    bake_b.place(relx=0.65, rely=0.5, anchor='center')

    bake_b=tkinter.Button(f,text="Baked Food",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=fun_bakedfoods)
    bake_b.place(relx=0.65, rely=0.5, anchor='center')
    #----------------------------------------------------------------
    def friedf():
        #new window
        fe = tkinter.Frame(root)
        fe.place(relwidth=1, relheight=1)
        # Apply background
        l6=Label(fe,text="",bg="#FEEFAD") #bright yellow
        l6.place(relheight=1,relwidth=1)

        ff_q=Label(fe,text="FRIED FOOD--- Making my heart happy and my waistline sad!",bg="#A02334",fg="#F1DEC6",font=("Poppins", 14, "bold"))
        ff_q.place(relx=0.5,rely=0.2,anchor='center')

        chosen=tkinter.IntVar()
        pakodas = tkinter.Checkbutton(fe, text="Pakodas",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        pakodas.place(relx=0.5,rely=0.4,anchor='center')
        puri = tkinter.Checkbutton(fe, text="Puri",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        puri.place(relx=0.5,rely=0.5,anchor='center')
        onion_rings = tkinter.Checkbutton(fe, text="Onion Rings",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        onion_rings.place(relx=0.5,rely=0.6,anchor='center')
        fryums = tkinter.Checkbutton(fe, text="Fryums",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        fryums.place(relx=0.5,rely=0.7,anchor='center') 

        ff_button=tkinter.Button(fe,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10) 
        ff_button.place(relx=0.5,rely=0.9,anchor='center')

        back_button=tkinter.Button(fe,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fe))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fe.pack(fill='both',expand=True)
    def back_op2(cf5):
        cf5.pack_forget()
        f.pack(fill='both',expand=True)

    #Fried foods
    fried_b=tkinter.Button(f,text="Fried Food",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=lambda:[f.pack_forget(),friedf()])
    fried_b.place(relx=0.85, rely=0.5, anchor='center') 

    fried_b=tkinter.Button(f,text="Fried Food",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=friedf)
    fried_b.place(relx=0.85, rely=0.5, anchor='center')

    #---------------------------------------------------------------------------------------

    #row 2
    def fun_sweets():
        #new window
        ff = tkinter.Frame(root)
        ff.place(relwidth=1, relheight=1)
        # Apply background
        l6=Label(ff,text="",bg="#FEEFAD") #bright yellow
        l6.place(relheight=1,relwidth=1)

        ff_q=Label(ff,text="SWEETS--- opps, but bitter for my health !!!",bg="#A02334",fg="#F1DEC6",font=("Poppins", 14, "bold"))
        ff_q.place(relx=0.5,rely=0.2,anchor='center')

        chosen=tkinter.IntVar()
        donuts = tkinter.Checkbutton(ff, text="Donuts",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        donuts.place(relx=0.5,rely=0.4,anchor='center')
        cupcake = tkinter.Checkbutton(ff, text="Cupcake",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        cupcake.place(relx=0.5,rely=0.5,anchor='center')
        cookie = tkinter.Checkbutton(ff, text="Cookies",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        cookie.place(relx=0.5,rely=0.6,anchor='center')
        brownie = tkinter.Checkbutton(ff, text="Brownie",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        brownie.place(relx=0.5,rely=0.7,anchor='center') 

        ff_button=tkinter.Button(ff,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10) 
        ff_button.place(relx=0.5,rely=0.9,anchor='center') 

        back_button=tkinter.Button(ff,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(ff))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        ff.pack(fill='both',expand=True)
    def back_op2(cf6):
        cf6.pack_forget()
        f.pack(fill='both',expand=True)        
        
    #Sweets
    sweets_b=tkinter.Button(f,text="Sweets",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=lambda:[f.pack_forget(),fun_sweets()])
    sweets_b.place(relx=0.25, rely=0.65, anchor='center')
    sweets_b=tkinter.Button(f,text="Sweets",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=fun_sweets)
    sweets_b.place(relx=0.25, rely=0.65, anchor='center')
    #---------------------------------------------------------------------------------------------------
    def fun_sugdrink():
        #new window
        fg = tkinter.Frame(root)
        fg.place(relwidth=1, relheight=1)
        # Apply background
        l6=Label(fg,text="",bg="#FEEFAD") #bright yellow
        l6.place(relheight=1,relwidth=1)

        ff_q=Label(fg,text="SUGARY DRINKS------ not so cool!!!",bg="#A02334",fg="#F1DEC6",font=("Poppins", 14, "bold"))
        ff_q.place(relx=0.5,rely=0.2,anchor='center')

        chosen=tkinter.IntVar()
        soda = tkinter.Checkbutton(fg, text="Soda",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        soda.place(relx=0.5,rely=0.4,anchor='center')
        energy_drink = tkinter.Checkbutton(fg, text="Energy Drink",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        energy_drink.place(relx=0.5,rely=0.5,anchor='center')
        coke = tkinter.Checkbutton(fg, text="Coke",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        coke.place(relx=0.5,rely=0.6,anchor='center')
        iced_tea = tkinter.Checkbutton(fg, text="Iced Tea",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        iced_tea.place(relx=0.5,rely=0.7,anchor='center') 

        ff_button=tkinter.Button(fg,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10) 
        ff_button.place(relx=0.5,rely=0.9,anchor='center')

        back_button=tkinter.Button(fg,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fg))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fg.pack(fill='both',expand=True)
    def back_op2(cf7):
        cf7.pack_forget()
        f.pack(fill='both',expand=True)        
      
    #Sugary Drinks
    sdrinks_b=tkinter.Button(f,text="Sugary Drinks",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=lambda:[f.pack_forget(),fun_sugdrink()])
    sdrinks_b.place(relx=0.45, rely=0.65, anchor='center')
    sdrinks_b=tkinter.Button(f,text="Sugary Drinks",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=fun_sugdrink)
    sdrinks_b.place(relx=0.45, rely=0.65, anchor='center')
    #------------------------------------------------------------------------------------------------

    def fun_frozen():
        #new window
        fh = tkinter.Frame(root)
        fh.place(relwidth=1, relheight=1)
        # Apply background
        l6=Label(fh,text="",bg="#FEEFAD") #bright yellow
        l6.place(relheight=1,relwidth=1)

        ff_q=Label(fh,text="FROZEN FOODS--- my guilty pleasure of ice ",bg="#A02334",fg="#F1DEC6",font=("Poppins", 14, "bold"))
        ff_q.place(relx=0.5,rely=0.2,anchor='center')

        chosen=tkinter.IntVar()
        ice_creme = tkinter.Checkbutton(fh, text="Ice Creme",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        ice_creme.place(relx=0.5,rely=0.4,anchor='center')
        sugary_youghart = tkinter.Checkbutton(fh, text="Sugary Youghart",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=14,height=3)
        sugary_youghart.place(relx=0.5,rely=0.5,anchor='center')
        ice_lollies = tkinter.Checkbutton(fh, text="Ice Lollies",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        ice_lollies.place(relx=0.5,rely=0.6,anchor='center')
        falooda = tkinter.Checkbutton(fh, text="Falooda",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        falooda.place(relx=0.5,rely=0.7,anchor='center') 

        ff_button=tkinter.Button(fh,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10) 
        ff_button.place(relx=0.5,rely=0.9,anchor='center') 

        back_button=tkinter.Button(fh,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fh))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fh.pack(fill='both',expand=True)
    def back_op2(cf8):
        cf8.pack_forget()
        f.pack(fill='both',expand=True)        
       
    #Frozen Treats
    frozen_b=tkinter.Button(f,text="Frozen Treats",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=lambda:[f.pack_forget(),fun_frozen()])
    frozen_b.place(relx=0.65, rely=0.65, anchor='center') 
    frozen_b=tkinter.Button(f,text="Frozen Treats",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=fun_frozen)
    frozen_b.place(relx=0.65, rely=0.65, anchor='center') 
    #-------------------------------------------------------------------------------------------

    def fun_proFood():
        #new window
        fi = tkinter.Frame(root)
        fi.place(relwidth=1, relheight=1)
        # Apply background
        l6=Label(fi,text="",bg="#FEEFAD") #bright yellow
        l6.place(relheight=1,relwidth=1)

        ff_q=Label(fi,text="FPROCESSED FOODS--- I see only chemicals & preservatives !!!",bg="#A02334",fg="#F1DEC6",font=("Poppins", 14, "bold"))
        ff_q.place(relx=0.5,rely=0.2,anchor='center')

        chosen=tkinter.IntVar()
        noodles = tkinter.Checkbutton(fi, text="Noodles",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        noodles.place(relx=0.5,rely=0.4,anchor='center')
        pasta = tkinter.Checkbutton(fi, text="Pasta",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        pasta.place(relx=0.5,rely=0.5,anchor='center')
        cereals = tkinter.Checkbutton(fi, text="Cereals",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3)
        cereals.place(relx=0.5,rely=0.6,anchor='center')
        freezedVeggies = tkinter.Checkbutton(fi, text="Freezed Veggies",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=15,height=3)
        freezedVeggies.place(relx=0.5,rely=0.7,anchor='center') 

        ff_button=tkinter.Button(fi,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10) 
        ff_button.place(relx=0.5,rely=0.9,anchor='center')

        back_button=tkinter.Button(fi,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fi))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fi.pack(fill='both',expand=True)
    def back_op2(cf9):
        cf9.pack_forget()
        f.pack(fill='both',expand=True)  
    #Processed foods
    pfood_b=tkinter.Button(f,text="Processed Foods",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=lambda:[f.pack_forget(),fun_frozen()])
    pfood_b.place(relx=0.85, rely=0.65, anchor='center') 
    pfood_b=tkinter.Button(f,text="Processed Foods",font=("Poppins", 14, "bold"),fg="#FFDC7F",bg="#000000",width=16,height=2,anchor='center',command=fun_proFood)
    pfood_b.place(relx=0.85, rely=0.65, anchor='center')
    
# Button to call the dashboard function
b1 = tkinter.Button(root, text="Get Started", font=("Arial", 12, "bold"), width=16, height=2, bg="#FCDE70", fg="#CD5C08", command=dashboard)
b1.place(relx=0.5, rely=0.65, anchor='center')

root.mainloop()



# weekely report of calories in slidebar
#use if else ladder to show calorie amount