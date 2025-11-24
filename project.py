import json
import os

CONTACTS_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(CONTACTS_FILE):
        return []
    with open(CONTACTS_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    if not name or not phone:
        print("Name and phone number are required!")
        return
    contacts = load_contacts()
    for c in contacts:
        if c["phone"] == phone:
            print("Contact with this phone already exists.")
            return
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact added successfully!")

def display_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found!")
        return
    for idx, c in enumerate(contacts, 1):
        print(f"{idx}. Name: {c['name']}, Phone: {c['phone']}, Email: {c.get('email', '')}")

def search_contact():
    search = input("Enter name or phone number to search: ").strip().lower()
    contacts = load_contacts()
    found = False
    for c in contacts:
        if search in c["name"].lower() or search in c["phone"]:
            print(f"Name: {c['name']}, Phone: {c['phone']}, Email: {c.get('email', '')}")
            found = True
    if not found:
        print("Contact not found.")

def update_contact():
    phone = input("Enter the phone number of contact to update: ").strip()
    contacts = load_contacts()
    for c in contacts:
        if c["phone"] == phone:
            new_name = input(f"Enter new name ({c['name']}): ").strip() or c["name"]
            new_phone = input(f"Enter new phone ({c['phone']}): ").strip() or c["phone"]
            new_email = input(f"Enter new email ({c.get('email', '')}): ").strip() or c.get("email", "")
            c["name"] = new_name
            c["phone"] = new_phone
            c["email"] = new_email
            save_contacts(contacts)
            print("Contact updated successfully!")
            return
    print("Contact not found.")

def delete_contact():
    phone = input("Enter the phone number of contact to delete: ").strip()
    contacts = load_contacts()
    new_contacts = [c for c in contacts if c["phone"] != phone]
    if len(new_contacts) == len(contacts):
        print("Contact not found.")
        return
    save_contacts(new_contacts)
    print("Contact deleted successfully!")

def main():
    while True:
        print("\nContact Book Menu")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            display_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Thank you for using Contact Book!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
