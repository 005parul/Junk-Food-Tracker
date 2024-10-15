import tkinter
from PIL import Image, ImageTk
from tkinter import Label, PhotoImage,messagebox
import sqlite3
from datetime import datetime, timedelta 
import matplotlib.pyplot as plt
import pandas as pd

root = tkinter.Tk()
root.title("Guilty Bytes")
root.geometry("500x600") 

# Load the background image
ipath = PhotoImage(file="E:/OneDrive/Documents/GitHub/Python-Mini-Project/Screenshot 2024-10-12 182534.png")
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


    # Function to fetch data from SQLite database
    def fetch_weekly_data():
        conn = sqlite3.connect('C:/Users/USER/‪junk_food.db')
        cursor = conn.cursor()

        # Get the current date and calculate the date a week ago
        today = datetime.now()
        week_ago = today - timedelta(days=7)

        # Query to select all food items within the past week
        cursor.execute('''
            SELECT date, food_item, category 
            FROM user_food_intake 
            WHERE date >= ? 
            ORDER BY date
        ''', (week_ago.strftime('%Y-%m-%d'),))

        data = cursor.fetchall()
        conn.close()

        return data
    
    # Function to plot the weekly intake chart
    def plot_weekly_chart():

        #new frame 
        fk = tkinter.Frame(root)
        fk.place(relwidth=1, relheight=1)
        # Fetch data from the database
        data = fetch_weekly_data()

        if not data:
            print("No data available for the past week.")
            messagebox.showinfo("OOPS!","No Guilty bites found for the past week.")
            return

        # Convert data into a pandas DataFrame for easy plotting
        df = pd.DataFrame(data, columns=['Date', 'Food Item', 'Category'])

        # Count the frequency of each food item per day
        df['Count'] = 1
        df['Date'] = pd.to_datetime(df['Date'])
        daily_intake = df.groupby(['Date', 'Category']).size().unstack(fill_value=0)

        # Plotting the bar chart
        daily_intake.plot(kind='bar', stacked=True, figsize=(10, 6))
        plt.title('Weekly Junk Food Intake')
        plt.xlabel('Date')
        plt.ylabel('Number of Items')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        back_button=tkinter.Button(fk,text="BACK",font=("Poppins",14,"bold"),bg="#BEDC74",fg="#000000",command=lambda:back_op2(fk))
        back_button.place(relx=0.1, rely=0.1, anchor="nw")
        fk.pack(fill='both',expand=True)
    def back_op2(cf10):
        cf10.pack_forget()
        f.pack(fill='both',expand=True)

    b6 = tkinter.Button(l3, text="Show weekly stats", font=("Arial", 12), bg="#9B4444", fg="#EEEEEE",command=plot_weekly_chart)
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
        samosa_var=tkinter.IntVar()
        vadapao_var=tkinter.IntVar()
        chips_var=tkinter.IntVar()
        maida_var=tkinter.IntVar()

        samosa = tkinter.Checkbutton(fb, text="Samosa", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3, variable= samosa_var)
        samosa.place(relx=0.5, rely=0.4, anchor='center')
        vadapao = tkinter.Checkbutton(fb, text="Vada Pao", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3, variable= vadapao_var)
        vadapao.place(relx=0.5, rely=0.5, anchor='center')
        chips = tkinter.Checkbutton(fb, text="Chips", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3, variable= chips_var)
        chips.place(relx=0.5, rely=0.6, anchor='center')
        maida_items = tkinter.Checkbutton(fb, text="Maida Items", font=("Poppins", 14, "bold"),fg="#FFF0D1", bg="#3B3030", selectcolor="#3B3030", width=10, height=3, variable= maida_var)
        maida_items.place(relx=0.5, rely=0.7, anchor='center')

        def insert_snack_food():
            selected_items = []
            if samosa_var.get() == 1:
                selected_items.append("Samosa")
            if vadapao_var.get() == 1:
                selected_items.append("Vadapao")
            if chips_var.get() == 1:
                selected_items.append("Chips")
            if maida_var.get() == 1:
                selected_items.append("Maida Items")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "Snacks"  # Category is specific 

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for Snacks: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")

    # Submit button
        snack_button = tkinter.Button(fb, text="Submit", font=("Poppins", 14, "bold"),bg="#347928", fg="#FCCD2A", padx=30, pady=10, command= insert_snack_food)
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
        burger_var= tkinter.IntVar()
        pizza_var=tkinter.IntVar()
        fries_var=tkinter.IntVar()
        chinese_var=tkinter.IntVar()

        burger = tkinter.Checkbutton(fc, text="Burger",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable=burger_var)
        burger.place(relx=0.5,rely=0.4,anchor='center')
        pizza = tkinter.Checkbutton(fc, text="Pizza",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= pizza_var)
        pizza.place(relx=0.5,rely=0.5,anchor='center')
        fries = tkinter.Checkbutton(fc, text="Fries",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= fries_var)
        fries.place(relx=0.5,rely=0.6,anchor='center')
        chinese = tkinter.Checkbutton(fc, text="Chinese",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= chinese_var)
        chinese.place(relx=0.5,rely=0.7,anchor='center') 

        def insert_fast_food():
            selected_items = []
            if burger_var.get() == 1:
                selected_items.append("Burger")
            if pizza_var.get() == 1:
                selected_items.append("Pizza")
            if fries_var.get() == 1:
                selected_items.append("Fries")
            if chinese_var.get() == 1:
                selected_items.append("Chinese")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "FastFood"  # Category is specific 

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for FastFood: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")

        ff_button=tkinter.Button(fc,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10, command= insert_fast_food) 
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
        cake_var = tkinter.IntVar()
        pastrie_var = tkinter.IntVar()
        muffins_var = tkinter.IntVar()
        ppuffs_var = tkinter.IntVar()
          
      
        cake = tkinter.Checkbutton(fd, text="Cake",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3,variable=cake_var)
        cake.place(relx=0.5,rely=0.4,anchor='center')
        pastrie = tkinter.Checkbutton(fd, text="Pastrie",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3,variable= pastrie_var)
        pastrie.place(relx=0.5,rely=0.5,anchor='center')
        muffins = tkinter.Checkbutton(fd, text="Muffins",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= muffins_var)
        muffins.place(relx=0.5,rely=0.6,anchor='center')
        ppuffs = tkinter.Checkbutton(fd, text="Paneer Puffs",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= ppuffs_var)
        ppuffs.place(relx=0.5,rely=0.7,anchor='center') 
        
         # Define the insert function inside fun_bakedfoods for baked foods
        def insert_baked_food():
            selected_items = []
            if cake_var.get() == 1:
                selected_items.append("Cake")
            if pastrie_var.get() == 1:
                selected_items.append("Pastrie")
            if muffins_var.get() == 1:
                selected_items.append("Muffins")
            if ppuffs_var.get() == 1:
                selected_items.append("Paneer Puffs")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "Baked Food"  # Category is specific to Baked Foods

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for Baked Food: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")

        ff_button=tkinter.Button(fd,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10, command=insert_baked_food) 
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
        pakoda_var=tkinter.IntVar()
        puri_var=tkinter.IntVar()
        onionring_var=tkinter.IntVar()
        fryums_var=tkinter.IntVar()

        pakodas = tkinter.Checkbutton(fe, text="Pakodas",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3,variable= pakoda_var)
        pakodas.place(relx=0.5,rely=0.4,anchor='center')
        puri = tkinter.Checkbutton(fe, text="Puri",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= puri_var)
        puri.place(relx=0.5,rely=0.5,anchor='center')
        onion_rings = tkinter.Checkbutton(fe, text="Onion Rings",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= onionring_var)
        onion_rings.place(relx=0.5,rely=0.6,anchor='center')
        fryums = tkinter.Checkbutton(fe, text="Fryums",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= fryums_var)
        fryums.place(relx=0.5,rely=0.7,anchor='center') 
        def insert_fried_food():
            selected_items = []
            if pakoda_var.get() == 1:
                selected_items.append("Pakodas")
            if puri_var.get() == 1:
                selected_items.append("Puri")
            if onionring_var.get() == 1:
                selected_items.append("Onion Rings")
            if fryums_var.get() == 1:
                selected_items.append("Fryums")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "Fried Food"  # Category is specific to Baked Foods

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for Fried Food: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")


        ff_button=tkinter.Button(fe,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10,command=insert_fried_food) 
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
        donuts_var=tkinter.IntVar()
        cupcake_var=tkinter.IntVar()
        cookie_var=tkinter.IntVar()
        brownie_var=tkinter.IntVar()

        donuts = tkinter.Checkbutton(ff, text="Donuts",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= donuts_var)
        donuts.place(relx=0.5,rely=0.4,anchor='center')
        cupcake = tkinter.Checkbutton(ff, text="Cupcake",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= cupcake_var)
        cupcake.place(relx=0.5,rely=0.5,anchor='center')
        cookie = tkinter.Checkbutton(ff, text="Cookies",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= cookie_var)
        cookie.place(relx=0.5,rely=0.6,anchor='center')
        brownie = tkinter.Checkbutton(ff, text="Brownie",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= brownie_var)
        brownie.place(relx=0.5,rely=0.7,anchor='center') 

        def insert_sweet_food():
            selected_items = []
            if donuts_var.get() == 1:
                selected_items.append("Donuts")
            if cupcake_var.get() == 1:
                selected_items.append("Cupcake")
            if cookie_var.get() == 1:
                selected_items.append("Cookie")
            if brownie_var.get() == 1:
                selected_items.append("Brownie")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "Sweets"  # Category is specific to Baked Foods

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for Sweets: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")


        ff_button=tkinter.Button(ff,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10, command= insert_sweet_food) 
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
        soda_var=tkinter.IntVar()
        energydrink_var=tkinter.IntVar()
        coke_var=tkinter.IntVar()
        icedtea_var=tkinter.IntVar()

        soda = tkinter.Checkbutton(fg, text="Soda",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable=soda_var)
        soda.place(relx=0.5,rely=0.4,anchor='center')
        energy_drink = tkinter.Checkbutton(fg, text="Energy Drink",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= energydrink_var)
        energy_drink.place(relx=0.5,rely=0.5,anchor='center')
        coke = tkinter.Checkbutton(fg, text="Coke",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= coke_var )
        coke.place(relx=0.5,rely=0.6,anchor='center')
        iced_tea = tkinter.Checkbutton(fg, text="Iced Tea",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= icedtea_var )
        iced_tea.place(relx=0.5,rely=0.7,anchor='center') 

        def insert_sugdrink_food():
            selected_items = []
            if soda_var.get() == 1:
                selected_items.append("Soda")
            if energydrink_var.get() == 1:
                selected_items.append("Energy drink")
            if coke_var.get() == 1:
                selected_items.append("Coke")
            if icedtea_var.get() == 1:
                selected_items.append("Iced Tea")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "Sugar Drinks"  # Category is specific to Baked Foods

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for Sugar Drinks: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")


        ff_button=tkinter.Button(fg,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10, command=insert_sugdrink_food) 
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
        icecreme_var=tkinter.IntVar()
        youghart_var=tkinter.IntVar()
        icelollies_var=tkinter.IntVar()
        falooda_var=tkinter.IntVar()

        ice_creme = tkinter.Checkbutton(fh, text="Ice Creme",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= icecreme_var)
        ice_creme.place(relx=0.5,rely=0.4,anchor='center')
        sugary_youghart = tkinter.Checkbutton(fh, text="Sugary Youghart",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=14,height=3, variable= youghart_var)
        sugary_youghart.place(relx=0.5,rely=0.5,anchor='center')
        ice_lollies = tkinter.Checkbutton(fh, text="Ice Lollies",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= icelollies_var)
        ice_lollies.place(relx=0.5,rely=0.6,anchor='center')
        falooda = tkinter.Checkbutton(fh, text="Falooda",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= falooda_var)
        falooda.place(relx=0.5,rely=0.7,anchor='center') 

        def insert_frozen_food():
            selected_items = []
            if icecreme_var.get() == 1:
                selected_items.append("Ice Creme")
            if youghart_var.get() == 1:
                selected_items.append("Sugary Youghart")
            if icelollies_var.get() == 1:
                selected_items.append("Ice Lollies")
            if falooda_var.get() == 1:
                selected_items.append("Falooda")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "Frozen"  # Category is specific to Baked Foods

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for Frozen: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")


        ff_button=tkinter.Button(fh,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10, command= insert_frozen_food) 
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
        noodles_var=tkinter.IntVar()
        pasta_var=tkinter.IntVar()
        cereals_var=tkinter.IntVar()
        freezedveggies_var=tkinter.IntVar()

        noodles = tkinter.Checkbutton(fi, text="Noodles",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= noodles_var)
        noodles.place(relx=0.5,rely=0.4,anchor='center')
        pasta = tkinter.Checkbutton(fi, text="Pasta",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= pasta_var)
        pasta.place(relx=0.5,rely=0.5,anchor='center')
        cereals = tkinter.Checkbutton(fi, text="Cereals",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=10,height=3, variable= cereals_var)
        cereals.place(relx=0.5,rely=0.6,anchor='center')
        freezedVeggies = tkinter.Checkbutton(fi, text="Freezed Veggies",font=("Poppins", 14, "bold"),fg="#FFF0D1",bg="#3B3030",selectcolor="#3B3030",width=15,height=3, variable= freezedveggies_var)
        freezedVeggies.place(relx=0.5,rely=0.7,anchor='center') 

        def insert_pro_food():
            selected_items = []
            if noodles_var.get() == 1:
                selected_items.append("Noodles")
            if pasta_var.get() == 1:
                selected_items.append("Pasta")
            if cereals_var.get() == 1:
                selected_items.append("Cereals")
            if freezedveggies_var.get() == 1:
                selected_items.append("Freezed Veggies")

            if selected_items:
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect('‪junk_food.db')
                    cursor = conn.cursor()

                    # Create table if it doesn't exist
                    cursor.execute('''
                        CREATE TABLE IF NOT EXISTS user_food_intake (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            date TEXT,
                            food_item TEXT,
                            category TEXT
                        )
                    ''')

                    # Get current date
                    date = datetime.now().strftime('%Y-%m-%d')
                    category = "Processed Food"  # Category is specific to Baked Foods

                    # Insert selected items into the table
                    for item in selected_items:
                        cursor.execute("INSERT INTO user_food_intake(date, food_item, category) VALUES (?, ?, ?)", (date, item, category))
                        print("data inserted successfully")

                    # Commit and close the connection
                    conn.commit()
                    conn.commit()
                    conn.close()
                    print(f"Data inserted for Processed Food: {selected_items}")
                    messagebox.showinfo("Status","Guilty bite noted!")

                except sqlite3.Error as error:
                    print(f"Error while inserting data: {error}")
                    messagebox.showwarning("Status","Unsuccessful Data Reading, Try Again!")
            else:
                print("No items selected to insert.")
                messagebox.showinfo("Status","No Food Item selected!")


        ff_button=tkinter.Button(fi,text="Submit",font=("Poppins", 14, "bold"),bg="#347928",fg="#FCCD2A",padx=30,pady=10, command= insert_pro_food) 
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