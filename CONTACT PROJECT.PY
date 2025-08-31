import os
import json

class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def to_dict(self):
        return {'name': self.name, 'phone': self.phone, 'email': self.email}

    @staticmethod
    def from_dict(data):
        return Contact(data['name'], data['phone'], data['email'])

class ContactBook:
    def __init__(self, filename='contacts.txt'):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as file:
                try:
                    data = json.load(file)
                    self.contacts = [Contact.from_dict(c) for c in data]
                except json.JSONDecodeError:
                    self.contacts = []

    def save_contacts(self):
        with open(self.filename, 'w') as file:
            json.dump([c.to_dict() for c in self.contacts], file, indent=4)

    def add_contact(self, name, phone, email):
        self.contacts.append(Contact(name, phone, email))
        self.save_contacts()
        print(" Contact added successfully!")

    def view_contacts(self):
        if not self.contacts:
            print("📭 No contacts available.")
        else:
            print("\n Contact List:")
            for idx, c in enumerate(self.contacts, 1):
                print(f"{idx}. Name: {c.name}, Phone: {c.phone}, Email: {c.email}")

    def search_contact(self, keyword):
        found = False
        for c in self.contacts:
            if keyword.lower() in c.name.lower() or keyword in c.phone:
                print(f" Found - Name: {c.name}, Phone: {c.phone}, Email: {c.email}")
                found = True
        if not found:
            print(" No contact found with that keyword.")

    def update_contact(self, name):
        for c in self.contacts:
            if c.name.lower() == name.lower():
                new_name = input("Enter new name: ") or c.name
                new_phone = input("Enter new phone: ") or c.phone
                new_email = input("Enter new email: ") or c.email
                c.name, c.phone, c.email = new_name, new_phone, new_email
                self.save_contacts()
                print(" Contact updated.")
                return
        print(" Contact not found.")

    def delete_contact(self, name):
        for c in self.contacts:
            if c.name.lower() == name.lower():
                self.contacts.remove(c)
                self.save_contacts()
                print(" Contact deleted.")
                return
        print(" Contact not found.")

def menu():
    book = ContactBook()

    while True:
        print("\n Contact Book Menu")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            book.add_contact(name, phone, email)
        elif choice == '2':
            book.view_contacts()
        elif choice == '3':
            keyword = input("Enter name or phone to search: ")
            book.search_contact(keyword)
        elif choice == '4':
            name = input("Enter the name of the contact to update: ")
            book.update_contact(name)
        elif choice == '5':
            name = input("Enter the name of the contact to delete: ")
            book.delete_contact(name)
        elif choice == '6':
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print(" Invalid choice. Please enter 1 to 6.")

if __name__ == "__main__":
    menu()
