todo = {}
task_id = 0
menu_input = 0
running = True

def start_menu():
    print("✏️|1| ADD", "💣|2| REMOVE", "✅|3| COMPLETE", "👋|4| EXIT", sep="\n")
    return int(input("CHOOSE A NUMBER 1-4: "))

def lines(l=""):
    match l:
        case "start":
            print("\n==================================")
        case "end":
            print("==================================\n")
        case _:
            print("==================================")

def print_list():
    lines("start")
    print("📋 MY TODO LIST 📋")
    lines()
    for list_id, contents in sorted(todo.items(), key=lambda item: item[1]["completed"]):
        symbol = "✅" if contents["completed"] else "⬜️"
        print(f"{symbol}|{list_id}| {contents['task']}")
    lines("end")

def todo_not_empty():
    return bool(todo)

def get_valid_index(my_item):
    if my_item.isdigit():
        index = int(my_item)
        if index in todo:
            return index
    return None

def add_task():
    todo[task_id] = {"task": input("✏️ Add a task: "), "completed": False}
    print_list()

def remove_item(my_item):
    index = get_valid_index(my_item)
    if index is not None:
        removed = todo[index]["task"]
        todo.pop(index)
        print("💥 REMOVED:", removed)
        
        if not todo_not_empty():
            lines("start")
    else:
        print("❌ PLEASE ENTER A NUMBER FROM LIST")

def mark_complete(my_item):
    index = get_valid_index(my_item)
    if index is not None:
        todo[index]["completed"] = True
        print("👍 Completed:", todo[index]["task"])
    else:
        print("❌ PLEASE ENTER A NUMBER FROM LIST")

lines()
print("📋 WELCOME TO THE TODO LIST APP 📋")
lines()
while running:
    try:
        menu_input = start_menu()

        # Add Item
        if menu_input == 1:
            if todo_not_empty():
                print_list()
            task_id += 1
            add_task()
        
        # Remove Item
        elif menu_input == 2:    
            if todo_not_empty():
                print_list()
                remove_item(input("💣 LIST NUMBER YOU WANT REMOVED: "))
                if todo_not_empty():
                    print_list()
            else:
                print("😱 TODO LIST EMPTY! 😱")
        
        # Complete Item
        elif menu_input == 3:
            if todo_not_empty():
                print_list()
                mark_complete(input("✅ LIST NUMBER TO MARK COMPLETED: "))
                print_list()
            else:
                print("😱 TODO LIST EMPTY! 😱")
        
        # End Program
        elif menu_input == 4:
            if todo_not_empty():
                print_list()
            print("👋 GOODBYE! 👋")
            running = False

        else:
            print("Please enter a valid number, 1-4!")

    except ValueError:
        print("Please enter a valid number, 1-4!")
