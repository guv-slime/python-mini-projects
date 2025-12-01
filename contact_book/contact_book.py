import json

app_file = "contacts.json"
running = True
menu_input = 0

def start_menu():
    print("✏️|1| Add", 
            "🆙|2| Update", 
            "💣|3| Delete", 
            "👀|4| View Contacts", 
            "🚪|5| Exit", sep="\n")
    return int(input("Choose a number 1-5: "))

def print_contacts():
    contact_list_positions = load_contacts()
    if len(contact_list_positions) > 0:
        contact_selection_id = 0

        print()
        for x in contact_list_positions:
            print(f"|{contact_selection_id}|", x)
            contact_selection_id += 1
        print()

def load_contacts():
    try:
        with open(app_file, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"\nFile Not Found, created new file:\n{app_file}\n")
        return []

def save_contacts(contacts):
    with open(app_file, "w") as file:
        json.dump(contacts, file, indent=2)

def add_contact():
    contact_file = load_contacts()
    new_contact = {
        "name": input("Name: "),
        "city": input("City: "),
        "phone": input("Phone: ")
        }
    contact_file.append(new_contact)
    save_contacts(contact_file)
    print_contacts()

def update_contact():
    contact_file = load_contacts()
    if len(contact_file) > 0:
        position = input("Index Number: ")
        key = input("Key: ")
        updated_value = input(f"New {key} value: ")
        try:
            print(f"Old Contact:", f"|{position}|", contact_file[int(position)])
            contact_file[int(position)][key] = updated_value
            print("Updated Contact:", f"|{position}|", contact_file[int(position)])
            save_contacts(contact_file)
        except ValueError:
            print("\nPlease enter a valid index!")
        except IndexError:
            print("\nIndex out of range!")
        except KeyError:
            print("\nNot a valid key value!")
    else:
        print("Contact Book Empty!")

def delete_contact():
    contact_file = load_contacts()
    if len(contact_file) > 0:
        print_contacts()
        position = input("Enter the contact number you'd like to delete: ")
        try:
            print("Deleted: ", contact_file.pop(int(position)))
            save_contacts(contact_file)
        except ValueError:
            print("Please enter a valid index!")
        except IndexError:
            print("Index out of range!")
    else:
        print("Contact Book Empty!")


print("📒 Welcome to your Contact Book! 📒")
print_contacts()
while running:
    try:
        menu_input = start_menu()

        if menu_input == 1:
            add_contact()

        elif menu_input == 2:
            update_contact()

        elif menu_input == 3:
            delete_contact()

        elif menu_input == 4:
            print_contacts()
        
        elif menu_input == 5:
            print(menu_input)
            running = False

        else:
            print("Please enter a valid number, 1-5!")

    except ValueError:
        print("Please enter a valid number, 1-5!")
