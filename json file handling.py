import json

contacts = []


def load_contacts():
    global contacts

    file = open("contacts.json", "r")
    contacts = json.load(file)
    file.close()


def save_contacts():
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact():
    name = input("Enter Name : ")
    phone = input("Enter Phone Number : ")
    email = input("Enter Email : ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts()
    print("Contact added successfully.")


def view_contacts():
    if len(contacts) == 0:
        print("No contacts available.\n")
        return

    for person in contacts:
        print(f"Name  : {person['name']}")
        print(f"Phone : {person['phone']}")
        print(f"Email : {person['email']}")
        print("------------------------------------------------------------")


def search_contact():

    val = input("Enter the name : ")

    found = False

    for person in contacts:
        a = person["name"].lower()
        b = val.lower()

        if a == b:
            print("\nContact Found!")
            print(f"Name  : {person['name']}")
            print(f"Phone : {person['phone']}")
            print(f"Email : {person['email']}")
            print("------------------------------------------------------------")
            found = True
            break

    if not found:
        print("Contact not found.\n")


def update_contact():

    val = input("Enter the name : ")

    found = False

    for person in contacts:
        a = person["name"].lower()
        b = val.lower()

        if a == b:
            new_phone = input("Enter New Phone Number : ")
            new_email = input("Enter New Email : ")

            person["phone"] = new_phone
            person["email"] = new_email

            found = True
            save_contacts()

            print("Contact updated successfully.")
            break

    if not found:
        print("Contact not found.\n")


def delete_contact():

    val = input("Enter the contact name : ")

    found = False

    for person in contacts:
        a = person["name"].lower()
        b = val.lower()

        if a == b:
            contacts.remove(person)
            found = True
            save_contacts()
            print("Contact deleted successfully!\n")
            break

    if not found:
        print("Contact not found.\n")


load_contacts()

while True:
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. EXIT")

    choice = int(input("\nEnter your choice : "))

    match choice:

        case 1:
            add_contact()

        case 2:
            view_contacts()

        case 3:
            search_contact()

        case 4:
            update_contact()

        case 5:
            delete_contact()

        case 6:
            print("Thank you for using Contact Book.")
            break

        case _:
            print("Give Valid Input")