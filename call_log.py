calls = []


def load_calls():
    try:
        file = open("calls.txt", "r")
    except FileNotFoundError:
        return
    for line in file:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        call = {"number": int(parts[0]), "user": parts[1], "issue": parts[2], "status": parts[3]}
        calls.append(call)
    file.close()


def save_calls():
    file = open("calls.txt", "w")
    for call in calls:
        file.write(str(call["number"]) + "," + call["user"] + "," + call["issue"] + "," + call["status"] + "\n")
    file.close()


def add_call():
    user = input("User name: ")
    print("Issue types: Network, Login, Software, Hardware")
    issue = input("Issue type: ")
    if len(calls) == 0:
        number = 1
    else:
        number = calls[-1]["number"] + 1
    calls.append({"number": number, "user": user, "issue": issue, "status": "Open"})
    save_calls()
    print("Call logged with number", number)


def show_open_calls():
    found = False
    for call in calls:
        if call["status"] == "Open":
            print(call["number"], call["user"], call["issue"])
            found = True
    if found == False:
        print("No open calls.")


def close_call():
    number = int(input("Call number to close: "))
    for call in calls:
        if call["number"] == number:
            call["status"] = "Closed"
            save_calls()
            print("Call closed.")
            return
    print("Call not found.")


def show_all_calls():
    if len(calls) == 0:
        print("No calls logged yet.")
    for call in calls:
        print(call["number"], call["user"], call["issue"], call["status"])


load_calls()

while True:
    print("\n1. Log a call")
    print("2. Show open calls")
    print("3. Close a call")
    print("4. Show all calls")
    print("5. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        add_call()
    elif choice == "2":
        show_open_calls()
    elif choice == "3":
        close_call()
    elif choice == "4":
        show_all_calls()
    elif choice == "5":
        break
    else:
        print("Invalid option.")
