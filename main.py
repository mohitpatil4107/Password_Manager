from tkinter import messagebox
from tkinter import *
from random import *
import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)
    p3.insert(0, password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def add_details():
    platform = p1.get()
    password = p3.get()
    email=p2.get()
    new_data={
        platform:{
            "Password":password,
            "Email":email
        }
    }
    if len(platform)==0 or len(password)==0 or len(email)==0:
        messagebox.showerror(title="Error", message="Please fill all fields")
    else:
        message=messagebox.askokcancel(title="Details", message=f" Platform: {platform}\n Password: {password}\n Email: {email} \n")
        if message:
            try:
                with open("details.json", "r") as file:
                    data=json.load(file)
            except FileNotFoundError:
                with open("details.json", "w") as file:
                    json.dump(new_data,file)
            else:
                    data.update(new_data)

                    with open("details.json", "w") as file:
                        json.dump(new_data, file, indent=4)
            finally:
                    p1.delete(0,END)
                    p3.delete(0,END)
                    p2.delete(0,END)

def search_details():
    website=p1.get()
    try:
        with open("details.json", "r") as file:
            data=json.load(file)
    except FileNotFoundError:
        messagebox.showerror(title="Error", message="Details file not found")
    else:
        if website in data:
            email=data[website]["Email"]
            password=data[website]["Password"]
            messagebox.showinfo(title="Details", message=f"Password: {password}\n Email: {email} \n")
        else:
            messagebox.showerror(title="Error", message=f"Website of {website} not found")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=40, pady=40)

# --- Canvas (Logo) ---
image = PhotoImage(file="logo.png")
photo = Canvas(width=200, height=200, highlightthickness=0)
photo.create_image(100, 100, image=image)

photo.grid(row=0, column=1, columnspan=2, pady=20)

# --- Row 1: Platform & Search ---
p = Label(window, text="Platform:")
p.grid(row=1, column=0, sticky="E", pady=5)

p1 = Entry(window, width=21)
p1.grid(row=1, column=1, sticky="W", pady=5)
p1.focus()

search = Button(window, text="Search", width=15, command=search_details)
search.grid(row=1, column=2, columnspan=2, sticky="W", padx=(5, 0), pady=5)

# --- Row 2: Email/Username ---
e = Label(window, text="Email/Username:")
e.grid(row=2, column=0, sticky="E", pady=5)

p2 = Entry(window, width=41)
p2.grid(row=2, column=1, columnspan=3, sticky="W", pady=5)


# --- Row 3: Password & Generate ---
ps = Label(window, text="Password:")
ps.grid(row=3, column=0, sticky="E", pady=5)

p3 = Entry(window, width=21)
p3.grid(row=3, column=1, sticky="W", pady=5)

generate = Button(window, text="Generate Password", width=15, command=generate_password)
generate.grid(row=3, column=2, columnspan=2, sticky="W", padx=(5, 0), pady=5)

# --- Row 4: Add Button ---

add = Button(window, text="Add", width=35, command=add_details)
add.grid(row=4, column=1, columnspan=3, sticky="W", pady=10)

window.mainloop()