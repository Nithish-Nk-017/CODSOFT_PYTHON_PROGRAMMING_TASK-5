import tkinter as tk
from tkinter import messagebox

contacts = []

# Add Contact
def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()

    if name == "" or phone == "":
        messagebox.showwarning("Warning", "Name and Phone are required!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    clear_entries()
    refresh_list()
    messagebox.showinfo("Success", "Contact Added Successfully")

# View Contacts
def refresh_list():
    listbox.delete(0, tk.END)
    for c in contacts:
        listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

# Search Contact
def search_contact():
    search = search_entry.get().lower()
    listbox.delete(0, tk.END)

    for c in contacts:
        if search in c["name"].lower() or search in c["phone"]:
            listbox.insert(tk.END, f"{c['name']} - {c['phone']}")

# Update Contact
def update_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a contact to update")
        return

    index = selected[0]

    contacts[index]["name"] = name_entry.get()
    contacts[index]["phone"] = phone_entry.get()
    contacts[index]["email"] = email_entry.get()
    contacts[index]["address"] = address_entry.get()

    refresh_list()
    clear_entries()
    messagebox.showinfo("Success", "Contact Updated Successfully")

# Delete Contact
def delete_contact():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select a contact to delete")
        return

    contacts.pop(selected[0])
    refresh_list()
    messagebox.showinfo("Success", "Contact Deleted Successfully")

# Load selected contact into fields
def load_contact(event):
    selected = listbox.curselection()

    if not selected:
        return

    index = selected[0]
    c = contacts[index]

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

    name_entry.insert(0, c["name"])
    phone_entry.insert(0, c["phone"])
    email_entry.insert(0, c["email"])
    address_entry.insert(0, c["address"])

# Clear fields
def clear_entries():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

# GUI Design
root = tk.Tk()
root.title("Contact Management System")
root.geometry("500x500")

tk.Label(root, text="Contact Manager", font=("Arial", 16, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Name").grid(row=0, column=0)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Phone").grid(row=1, column=0)
phone_entry = tk.Entry(frame)
phone_entry.grid(row=1, column=1)

tk.Label(frame, text="Email").grid(row=2, column=0)
email_entry = tk.Entry(frame)
email_entry.grid(row=2, column=1)

tk.Label(frame, text="Address").grid(row=3, column=0)
address_entry = tk.Entry(frame)
address_entry.grid(row=3, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Contact", command=add_contact).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update Contact", command=update_contact).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete Contact", command=delete_contact).grid(row=0, column=2, padx=5)

tk.Label(root, text="Search").pack()
search_entry = tk.Entry(root)
search_entry.pack()

tk.Button(root, text="Search", command=search_contact).pack(pady=5)

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)
listbox.bind("<<ListboxSelect>>", load_contact)

root.mainloop()
