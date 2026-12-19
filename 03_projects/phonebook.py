import json

# Load saved contacts
try:
    with open("phonebook.json", "r") as f:
        phonebook = json.load(f)
except FileNotFoundError:
    phonebook = {}

def save_contacts():
    with open("phonebook.json", "w") as f:
        json.dump(phonebook, f)

while True:
    print("\nPhonebook Menu:")
    print("1. Add Contact")
    print("2. Search Contacts")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. View all Contacts")
    print("6. Exit")

    choice = input("Enter your Choice (1-6): ")

    if choice == '1':
        name = input("Enter name: ").strip().title()
        if name in phonebook:
            print("Contact already exists.")
        else:
            number = input("Enter Phone number: ")
            phonebook[name] = number
            save_contacts()
            print(f"{name} added to phonebook successfully")

    elif choice == '2':
        name = input("Enter name to search: ").strip().title()
        if name in phonebook:
            print(f"{name}: {phonebook[name]}")
        else:
            print("Contact not found in phonebook.")

    elif choice == '3':
        name = input("Enter name to update: ").strip().title()
        if name in phonebook:
            number = input("Enter new phone number: ")
            phonebook[name] = number
            save_contacts()
            print("Contact updated successfully.")
        else:
            print("Contact not found in phonebook.")

    elif choice == '4':
        name = input("Enter name to delete: ").strip().title()
        if name in phonebook:
            del phonebook[name]
            save_contacts()
            print("Contact deleted successfully.")
        else:
            print("Contact not found in phonebook.")

    elif choice == '5':
        if not phonebook:
            print("Phonebook is empty.")
        else:
            for name, number in phonebook.items():
                print(f"name: {name}, number: {number}")

    elif choice == '6':
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")