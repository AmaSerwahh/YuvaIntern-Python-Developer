FILE_NAME = "contacts.txt"

# Function to add a contact
def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{name},{phone},{email}\n")

    print("Contact added successfully.")

# Function to view contacts
def view_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

        if not contacts:
            print("No contacts found.")
            return

        print("\nContact List")

        for contact in contacts:
            name, phone, email = contact.strip().split(",")

            print("Name:", name)
            print("Phone:", phone)
            print("Email:", email)

    except FileNotFoundError:
        print("No contact file found.")

# Function to search for a contact
def search_contact():
    search_name = input("Enter the name to search: ").lower()

    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

        found = False

        for contact in contacts:
            name, phone, email = contact.strip().split(",")

            if name.lower() == search_name:
                print("\nContact Found")
                print("Name:", name)
                print("Phone:", phone)
                print("Email:", email)
                found = True
                break

        if not found:
            print("Contact not found.")

    except FileNotFoundError:
        print("No contact file found.")


# Main menu
while True:
    print("\nContact Book")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1-4.")