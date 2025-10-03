import tkinter as tk
from tkinter import messagebox
import send_mail, data
window = tk.Tk()
window.title("CoreXManzoid")
window.config(padx= 20, pady= 20)
email_status = False
#button funcationality

OTP = send_mail.OTPClass()
def send_otp():
    user_email = entry_4.get()
    global email_status
    if email_status == False:
        try:
            email_status = OTP.send_email(user_email)
        except:
            messagebox.showerror(title="There is something wrong.", message= "Please Enter Valid Email.")
            email_status = False
        else:
            button_1.config(text="Verfiy OTP")
    else:
        userOTP = entry_5.get()
        if OTP.verify_OTP(userOTP):
            messagebox.showinfo(title="Access Guranted", message="Your Email is confirmed through OTP.\nNow you can submit your form.")
            button_1.config(state= "disabled", bg= 'yellow')
            button_2.config(state= "active", fg= 'white', bg= 'green')
            entry_4.config(state= "disabled")
            entry_5.config(state= "disabled")
        else:
            messagebox.showerror(title= "There is something wrong.", message= "Your OTP doesn't match Please try again.")
            email_status = False
            button_1.config(text= "Send OTP")
            
def saving_data():
    name = entry_1.get().title()
    depart = entry_2.get().title()
    cnic = entry_3.get()
    email = entry_4.get()
    if len(name) == 0 or len(depart) == 0 or len(email) == 0:
        messagebox.showerror('OOPS',"Don't leave any field empty")
    else:
        confirmation = messagebox.askokcancel("Confirm your DATA", f"Name: {name}\nDepartment: {depart}\nCNIC: {cnic}")
        if confirmation:
            new_data = data.DataStudents(name, depart, cnic, email)
            messagebox.showinfo("Congratulations", "Your Data is added successfully to our database.")
            entry_1.delete(0, tk.END)
            entry_2.delete(0, tk.END)
            entry_3.delete(0, tk.END)
            entry_4.delete(0, tk.END)
            button_1.config(state= "active", bg= 'orange')
            button_2.config(state= "disabled", fg= 'white', bg= 'green')
            entry_4.config(state= "normal")
            entry_4.delete(0, tk.END)
            entry_5.config(state= "normal")
            entry_5.delete(0, tk.END)
# corexmanzoid- label
label_1 = tk.Label(text="CoreXManzoid")
label_1.config(fg="red", font=("Arial", 20, 'italic'))
label_1.grid(row=0, column=0, columnspan=2, pady=20)

# name-section
label_2 = tk.Label(text="Name: ")
label_2.grid(row=2, column=0)
entry_1 = tk.Entry(width= 25)
entry_1.grid(row=2, column=1)

# department-section
label_3 = tk.Label(text="Department: ")
label_3.grid(row=3, column=0)
entry_2 = tk.Entry(width= 25)
entry_2.grid(row=3, column=1)

# CNIC- section
label_4 = tk.Label(text="CNIC: ")
label_4.grid(row=4, column=0)
entry_3 = tk.Entry(width= 25)
entry_3.grid(row=4, column=1)

# email- section
label_5 = tk.Label(text="email: ")
label_5.grid(row=5, column=0)
entry_4 = tk.Entry(width= 25)
entry_4.grid(row=5, column=1)

# Verification- section
button_1 = tk.Button(text="Send OTP", command= send_otp)
button_1.config(bg= "orange", fg="white", width= 16)
button_1.grid(row=6, column=1, pady=10)
entry_5 = tk.Entry(width= 25)
entry_5.config(width= 10)
entry_5.grid(row=6, column=0)

# submit-button
button_2 = tk.Button(text= "Submit", state= "disabled", command= saving_data)
button_2.config(bg="green", fg='white', width= 30)
button_2.grid(row=7, column=0, columnspan=2, pady=15)






window.mainloop()