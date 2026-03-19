
import os
import tkinter as tk
from tkinter import messagebox, ttk
from openpyxl import Workbook
from openpyxl import load_workbook
from PIL import Image, ImageTk
def img(window):
    bg_img = Image.open("bilal_bank .jpeg")
    bg_img = bg_img.resize((300, 200), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_img)
    bg_label = tk.Label(window, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    

def main_window():
    main_window = tk.Tk()
    #main_window = tk.Toplevel()
    main_window.title("Bank System")
    main_window.geometry("400x450")
    global atm_chk
    atm_chk = 2
    

    tk.Label(main_window, text="Bank System Menu", font=("Arial", 14)).pack(pady=10)

    tk.Button(main_window, text="1. Account Opening", width=25,bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=BilalBank_accopen).pack(pady=5)
    tk.Button(main_window, text="2. Account Closing", width=25,bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=BilalBank_accclose).pack(pady=5)
    tk.Button(main_window, text="3. Check Balance", width=25,bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=BilalBank_chk_bal).pack(pady=5)
    tk.Button(main_window, text="4. Deposit Amount", width=25,bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=cheq_deposit_BBForm).pack(pady=5)
    tk.Button(main_window, text="5. WithDraw Amount", width=25,bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=cash_BBForm).pack(pady=5)
    tk.Button(main_window, text="5. View All Customer", width=25,bg="darkblue", fg="white",font=("Arial", 12, "bold"),command=admin_password).pack(pady=5)

    """bg_img = Image.open("bilal_bank .jpeg")
    bg_img = bg_img.resize((300, 200), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_img)
    bg_label = tk.Label(main_window, image=bg_photo)
    bg_label.image = bg_photo
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)"""
    
    
def atm_menu():
            main_window = tk.Toplevel()
            main_window.title("Bank System")
            main_window.geometry("400x450")
            
            tk.Label(main_window, text="ATM System Menu", font=("Arial", 14)).pack(pady=10)

            tk.Button(main_window, text="3. Check Balance", width=25, bg="darkblue", fg="white",font=("Arial", 12, "bold"),command=BilalBank_chk_bal).pack(pady=5)
            tk.Button(main_window, text="5. WithDraw Amount", width=25, bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=cash_BBForm).pack(pady=5)
           

def login(): 
        acc_id = ent_acc.get()

        if not os.path.exists("Bank_Bilal.xlsx"):
            messagebox.showerror("Error", "Bank file not found")
            return

        wb = load_workbook("Bank_Bilal.xlsx")
        ws = wb.active

        A = 0
        
        for row in ws.iter_rows(min_row=2):
            if str(row[0].value) == str(acc_id):
            
                current_row = row
                A = 1
                messagebox.showinfo("Success", "BHOOT MUBRAK HOO AP KA ACCUONT mil gaya ")
                
                break
                

        if A==1:
            
            atm_menu()
        else:
            messagebox.showerror("Error", "Account not found")


def atm():
        atm = tk.Toplevel()
        atm.title("ATM System")
        atm.geometry("400x400")

        global ent_acc

        tk.Label(atm, text="ATM MACHINE", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(atm, text="ENTER ATM CARD").pack()

     #   global acc_id
        global atm_chk
        atm_chk = 1
        ent_acc = tk.Entry(atm)
        ent_acc.pack(pady=5)
        
        tk.Button(atm, text="Login", width=20, bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=login).pack(pady=10)
        tk.Button(atm, text="Exit", width=20,  bg="darkblue", fg="white",font=("Arial", 12, "bold"),command=atm.destroy).pack(pady=5)

def BilalBank_accopen():
    Bilal_Bank = tk.Toplevel()
    Bilal_Bank.title("Account Opening Form")
    Bilal_Bank.geometry("350x400")

    """tk.Label(Bilal_Bank, text="Account Number").grid(row=0, column=0, padx=10, pady=10)
    acc_num = tk.Entry(Bilal_Bank)
    acc_num.grid(row=0, column=1, padx=10, pady=10)"""

    tk.Label(Bilal_Bank, text="Name").grid(row=1, column=0, padx=10, pady=10)
    cust_name = tk.Entry(Bilal_Bank)
    cust_name.grid(row=1, column=1, padx=10, pady=10)

    tk.Label(Bilal_Bank, text="Father Name").grid(row=2, column=0, padx=10, pady=10)
    cust_fname = tk.Entry(Bilal_Bank)
    cust_fname.grid(row=2, column=1, padx=10, pady=10)

    tk.Label(Bilal_Bank, text="CNIC").grid(row=3, column=0, padx=10, pady=10)
    cust_cnic = tk.Entry(Bilal_Bank)
    cust_cnic.grid(row=3, column=1, padx=10, pady=10)

    tk.Label(Bilal_Bank, text="Address").grid(row=4, column=0, padx=10, pady=10)
    cust_address = tk.Entry(Bilal_Bank)
    cust_address.grid(row=4, column=1, padx=10, pady=10)

    tk.Label(Bilal_Bank, text="Deposit Amount").grid(row=5, column=0, padx=10, pady=10)
    enter_amount = tk.Entry(Bilal_Bank)
    enter_amount.grid(row=5, column=1, padx=10, pady=10)

    def BilalBank_Save():

        #acc_no = acc_num.get()
        name = cust_name.get()
        father = cust_fname.get()
        cnic = cust_cnic.get()
        address = cust_address.get()
        amount = enter_amount.get()

        if   name == "" or father==""or address ==""or  cnic =="" :
            messagebox.showerror("Error", "Please fill all fields")
        else:
            
            messagebox.showinfo("Success", "Account Created Successfully")
            Bilal_Bank.destroy()
       
           # 2. Check file exists or not
            if os.path.exists("Bank_Bilal.xlsx"):
                # If it exists, LOAD it
                wb = load_workbook("Bank_Bilal.xlsx")
                ws = wb.active
            else:
                # If not exist, create and add labels
                wb = Workbook()
                ws = wb.active
                
                ws['A1'] = "Account Number"
                ws['B1'] = "Name"
                ws['C1'] = "Father Name"
                ws['D1'] = "CNIC"
                ws['E1'] = "Address"
                ws['F1'] = "Deposit Amount"

                #else:                   #Modify
            #ws = wb[sheet]
            if ws.max_row >1:
                    last_id_value = ws.cell(row=ws.max_row, column=1).value
                    acc_no = int(last_id_value) + 1
    

            else:
                    acc_no = 1

            ws.append([ acc_no,name,father,cnic,address,amount])  # Adds all rows
            wb.save("Bank_Bilal.xlsx")
            wb.close()    
            
    tk.Button(Bilal_Bank, text="Submit", bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=BilalBank_Save).grid(row=8, columnspan=2, padx=10, pady=10)



def BilalBank_accclose():
    Bilal_Bank = tk.Toplevel()
    Bilal_Bank.title("Account Closing")
    Bilal_Bank.geometry("300x200")

    tk.Label(Bilal_Bank, text="Enter Account Number").pack()
    acc_num = tk.Entry(Bilal_Bank)
    acc_num.pack()

    def close_acc():
        acc_no = acc_num.get()
        wb = load_workbook("Bank_Bilal.xlsx")
        ws = wb.active
        row_val=ws["A1"].value
        a = 1
        for row_val in range(ws.max_row,1,-1):
            acc_id =  ws.cell(row = int(row_val),column=1).value    
            if str (acc_id) == str(acc_no):
                ws.delete_rows(row_val)
                wb.save("Bank_Bilal.xlsx")
                a = 0
                break
        if a==0:
             messagebox.showinfo("Closed", "Account Closed Successfully")
        else:
             messagebox.showerror("Error", "Account Not Found")
                    
            

    tk.Button(Bilal_Bank, text="Close Account", bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=close_acc).pack(pady=10)



def BilalBank_chk_bal():
   
    def chk_bal():
        acc_no = acc_num.get()
        wb = load_workbook("Bank_Bilal.xlsx")
        ws = wb.active
        a = 1

        if  atm_chk == 1:
             
             if  acc_no != ent_acc.get():
                 messagebox.showerror("Error", "Ye Tumhara Account nahi ha")
                 Bilal_Bank.destroy
             else:
                
                for row in ws.iter_rows(min_row=2,max_col=6):
                    
                    if str(row[0].value) == str(acc_no):
                    
                            amount=row[5].value
                            a=0
                            
                            messagebox.showinfo("Balance", f"Your balance is {amount}")
                            Bilal_Bank.destroy()
                    
                if a==1:
                     messagebox.showinfo("Not Found", "Sorry Your account not found")
        

        elif  atm_chk == 2:
        
                for row in ws.iter_rows(min_row=2,max_col=6):
                    
                    if str(row[0].value) == str(acc_no):
                    
                            amount=row[5].value
                            a=0
                            
                            messagebox.showinfo("Balance", f"Your balance is {amount}")
                    
                if a==1:
                     messagebox.showinfo("Not Found", "Sorry Your account not found")
        
        
    Bilal_Bank = tk.Toplevel()
    Bilal_Bank.title("Check Balance")
    Bilal_Bank.geometry("300x200")

    tk.Label(Bilal_Bank, text="Enter Account Number").pack()
    acc_num = tk.Entry(Bilal_Bank)
    acc_num.pack()
    tk.Button(Bilal_Bank, text="Submit", bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=chk_bal).pack(pady=10)


def cheq_deposit_BBForm():
   
    def BilalBank_deposit():
        acc_no = acc_num.get()
        amount = float(rec_amount.get())

        wb = load_workbook("Bank_Bilal.xlsx")
        ws = wb.active
        a = 1
        
        for row in ws.iter_rows(min_row=2,max_col=6):
            
            if str(row[0].value) == str(acc_no):
            
                    cur_amount=float(row[5].value)
                    Total= cur_amount+amount
                    row[5].value=Total
                    a=0
                    wb.save("Bank_Bilal.xlsx")
                    
                    messagebox.showinfo("Balance", f"Your Total balance is {Total}")
            
        if a==1:
             messagebox.showinfo("Not Found", "Sorry Your account not found")
        Bilal_Bank.destroy()
        
    Bilal_Bank = tk.Toplevel()
    Bilal_Bank.title("Check Receiving")
    Bilal_Bank.geometry("300x200")

    tk.Label(Bilal_Bank, text="Enter Account Number").pack()
    acc_num = tk.Entry(Bilal_Bank)
    acc_num.pack()
    tk.Label(Bilal_Bank, text="Enter Deposit Amount").pack()
    rec_amount = tk.Entry(Bilal_Bank)
    rec_amount.pack()

    tk.Button(Bilal_Bank, text="Deposit Amount", bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=BilalBank_deposit).pack(pady=10)


def cash_BBForm():
    
    def BilalBank_cash():
        acc_no = acc_num.get()
        if atm_chk == 1:
            if acc_no != ent_acc.get():
                messagebox.showerror("Error", "Ye Tumhara Account nahi ha")
                Bilal_Bank.destroy
                return
            
            cash = float(rec_amount.get())

            wb = load_workbook("Bank_Bilal.xlsx")
            ws = wb.active
            a = 1
                
            for row in ws.iter_rows(min_row=2,max_col=6):
                    
                if str(row[0].value) == str(acc_no):
                    
                        cur_amount=float(row[5].value)
                        if cur_amount >= cash:
                            Total= cur_amount-cash
                            row[5].value=Total
                            a=0
                            wb.save("Bank_Bilal.xlsx")
                                
                            messagebox.showinfo("Balance", f"Your sucessfully withdraw {cash}.\n Remaining balance is {Total}")
                        else:
                            messagebox.showinfo("Balance", f"Sorry You Dont have amount of {cash}.\n Your Current Balance is {cur_amount}")
                            a=0 
            if a==1:
                messagebox.showinfo("Not Found", "Sorry Your account not found")
                Bilal_Bank.destroy()

        elif atm_chk == 2:
            cash = float(rec_amount.get())
            wb = load_workbook("Bank_Bilal.xlsx")
            ws = wb.active
            a = 1
                
            for row in ws.iter_rows(min_row=2,max_col=6):
                    
                if str(row[0].value) == str(acc_no):
                    
                        cur_amount=float(row[5].value)
                        if cur_amount >= cash:
                            Total= cur_amount-cash
                            row[5].value=Total
                            a=0
                            wb.save("Bank_Bilal.xlsx")
                                
                            messagebox.showinfo("Balance", f"Your sucessfully withdraw {cash}.\n Remaining balance is {Total}")
                        else:
                            messagebox.showinfo("Balance", f"Sorry You Dont have amount of {cash}.\n Your Current Balance is {cur_amount}")
                            a=0 
            if a==1:
                messagebox.showinfo("Not Found", "Sorry Your account not found")
                Bilal_Bank.destroy()
            


    Bilal_Bank = tk.Toplevel()
    Bilal_Bank.title("WithDraw")
    Bilal_Bank.geometry("300x200")

    tk.Label(Bilal_Bank, text="Enter Account Number").pack()
    acc_num = tk.Entry(Bilal_Bank)
    acc_num.pack()
    tk.Label(Bilal_Bank, text="Enter withdraw Amount").pack()
    rec_amount = tk.Entry(Bilal_Bank)
    rec_amount.pack()

    tk.Button(Bilal_Bank, text="Withdraw Amount", bg="darkblue", fg="white",font=("Arial", 12, "bold"), command=BilalBank_cash).pack(pady=10)

#MISS PASSWORD FUNCTION START
def admin_password():

    pwd_window = tk.Toplevel()
    pwd_window.title("Admin Login")
    pwd_window.geometry("300x200")

    tk.Label(pwd_window, text="Enter Admin Password", font=("Arial",12)).pack(pady=10)

    pwd_entry = tk.Entry(pwd_window, show="*")
    pwd_entry.pack(pady=5)

    def check_password():
        if pwd_entry.get() == "1234":   
            messagebox.showinfo("Success","Login Successful")
            pwd_window.destroy()
            All_customer()  
        else:
            messagebox.showerror("Error","Wrong Password")

    tk.Button(pwd_window,text="Login", bg="darkblue", fg="white",font=("Arial", 12, "bold"),command= check_password ).pack(pady=10)

#MISS PASSWORD FUNCTION END
def All_customer():
    
    All_view = tk.Toplevel()
    All_view.title("View all Worker")
    All_view.geometry("700x400")

    lblwork = tk.Label(All_view, text="All Account Holders Sheet",font=("Arial", 18))
    lblwork.grid(column=0, row=0, padx=20, pady=20,sticky="nsew")

    view = ttk.Treeview(All_view, show="headings")
    view.grid(columnspan = 2, padx = 20, pady=20)

    button_back = tk.Button(All_view, text="Back",  bg="darkblue", fg="white",font=("Arial", 12, "bold"),command=All_view.destroy)
    button_back.grid(column=0, row=5, padx=20, pady=20)
    
    wb = load_workbook("Bank_Bilal.xlsx")

    ws = wb.active
    data = list(ws.iter_rows(values_only=True))
    headers = data[0]

    view["columns"] = data[0]
    for col in headers:
        view.heading(col, text=col)
        view.column(col, width=100,anchor="center")

    for row in data[1:]:
        view.insert("", "end", values=row)



