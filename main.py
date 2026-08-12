from tkinter import *
from tkinter import messagebox
import pyperclip
import json
FONT_NAME = "Courier"
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    """ This function generates a random password. """
    import random
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    letter_list = [random.choice(letters) for char in range(nr_letters)]
    symbols_list = [random.choice(symbols) for char in range(nr_symbols)]
    number_list = [random.choice(numbers) for char in range(nr_numbers)]

    password_list = letter_list + symbols_list + number_list
    random.shuffle(password_list)

    password = "".join(password_list)
    password_entry.delete(0, END)
    password_entry.insert(0, str(password))

    # Generated Password saved in clipboard
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    """ This function saves the provided data into a text file. """
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    password_entry.delete(0, END)
    website_entry.delete(0, END)
    new_data = {
        website: {
            "email": email,
            "password": password
        }
    }
    if len(website) == 0 or len(password) == 0:
        messagebox.showerror("Error", "Please fill all fields")
    else:
        if len(password) < 8:
            messagebox.showerror("Error", "Password must be at least 8 characters long")
        else:
            try:
                with open("passwords.json", "r") as passwords:
                    data = json.load(passwords)
                    data.update(new_data)
                with open("passwords.json", "w") as passwords:
                    json.dump(data, passwords, indent=4)
            except (FileNotFoundError, json.JSONDecodeError):
                with open("passwords.json", "w") as passwords:
                    json.dump(new_data, passwords, indent=4)

# ---------------------------- SEARCH FUNCTIONALITY ------------------------------- #

def search_password():
    """ This function searches for a password and displays it. """
    website = website_entry.get()
    try:
        with open("passwords.json", "r") as passwords:
            data = json.load(passwords)
        if website in data:
            messagebox.showinfo("Success", f"Email: {data[website]["email"]}\n Password: {data[website]["password"]}")
        else:
            messagebox.showerror("Oops!", "This website is not in the file")
    except (FileNotFoundError, json.JSONDecodeError):
        messagebox.showinfo("Error", "No details found")
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("SimpliPass")
window.config(padx=50, pady=50, bg="white")

canvas = Canvas(window, width=200, height=200, highlightthickness=0, bg="white")
canvas.pack()
logo_img = PhotoImage(file="logo2.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=0)

# Labels
website_label = Label(text="Website: ", font=(FONT_NAME, 8), bg="white")
website_label.grid(row=1, column=0)
email_label = Label(text="Email/Username: ", font=(FONT_NAME, 8), bg="white")
email_label.grid(row=2, column=0)
password_label = Label(text="Password: ", font=(FONT_NAME, 8), bg="white")
password_label.grid(row=3, column=0)

# Entries

website_entry = Entry(width=35, bg="white")
website_entry.grid(row=1, column=1, columnspan=2)
website_entry.focus()
email_entry = Entry(width=35, bg="white")
email_entry.grid(row=2, column=1, columnspan=2)
email_entry.insert(0, "your.email@example.com")
password_entry = Entry(width=18, bg="white")
password_entry.grid(row=3, column=1, columnspan=1)

#Buttons

add_button = Button(text="Add", width=36, bg="white", command=save)
add_button.grid(row=4, column=1, columnspan=2)
generate_button = Button(text="Generate", bg="white", command=generate_password)
generate_button.grid(row=3, column=2)
search_button = Button(text="Search", bg="white", command=search_password, width=7)
search_button.grid(row=1, column=2)


window.mainloop()