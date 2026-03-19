import tkinter as tk
import Bank_Function
from PIL import Image, ImageTk

main_bank = tk.Tk()
main_bank.title("Main Menu")
main_bank.geometry("700x450")

Top_frame = tk.Frame(main_bank, bg="darkblue")
Top_frame.pack(fill="both", side="top")

lbl_title = tk.Label(Top_frame,text="Bilal Bank",bg="darkblue",fg="white",font=("Arial", 22, "bold"))
lbl_title.pack(pady=12)

Bottom_frame = tk.Frame(main_bank)
Bottom_frame.pack(fill="both", expand=True)

Left_frame = tk.Frame(Bottom_frame, bg="#1B365D", width=350)
Left_frame.pack(side="left", fill="both", expand=True)

Right_frame = tk.Frame(Bottom_frame, bg="#1B365D", width=350)
Right_frame.pack(side="right", fill="both", expand=True)

bg_img = Image.open("bilal_bank .jpeg")
bg_img = bg_img.resize((500, 380), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_img)

bg_label = tk.Label(Right_frame, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

btn_bank = tk.Button(Left_frame, text="Bank",font=("Arial", 16, "bold"), bg="#A6894C", fg="white", command=Bank_Function.main_window)
btn_bank.pack(pady=10)

btn_ATM = tk.Button(Left_frame, text="ATM",font=("Arial", 16, "bold"), bg="#A6894C", fg="white", command=Bank_Function.atm)
btn_ATM.pack(pady=10)

btn_exit = tk.Button(Left_frame, text="Exit",font=("Arial", 16, "bold"), bg="#A6894C", fg="white", command=main_bank.destroy)
btn_exit.pack(pady=30, side="bottom")

main_bank.mainloop()
