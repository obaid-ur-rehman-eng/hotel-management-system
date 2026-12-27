# Hotel Management System (command line)

import csv

DATA_FILE = "rooms.csv"
FIELDS = ["room_number", "room_type", "guest", "nights"]
PRICES = {"single": 3000, "double": 5000, "suite": 9000}


def load_rooms():
    rooms = {}
    with open(DATA_FILE, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rooms[row["room_number"]] = {
                "type": row["room_type"],
                "guest": row["guest"],
                "nights": int(row["nights"]),
            }
    return rooms


def save_rooms(rooms):
    with open(DATA_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(FIELDS)
        for number, room in rooms.items():
            writer.writerow([number, room["type"], room["guest"], room["nights"]])


def show_available(rooms):
    print("\nAvailable rooms:")
    found = False
    for number, room in rooms.items():
        if room["guest"] == "":
            price = PRICES[room["type"]]
            print(f"  Room {number} | {room['type']} | Rs {price} per night")
            found = True
    if not found:
        print("  No rooms available")


def book_room(rooms):
    number = input("Room number: ").strip()
    if number not in rooms:
        print("Invalid room number")
        return
    if rooms[number]["guest"] != "":
        print("Room is already booked")
        return

    guest = input("Guest name: ").strip()
    if guest == "":
        print("Name cannot be empty")
        return

    try:
        nights = int(input("Number of nights: "))
    except ValueError:
        print("Please enter a number")
        return
    if nights <= 0:
        print("Nights must be at least 1")
        return

    rooms[number]["guest"] = guest
    rooms[number]["nights"] = nights
    save_rooms(rooms)
    print(f"Room {number} booked for {guest} ({nights} nights)")


def check_out(rooms):
    number = input("Room number: ").strip()
    if number not in rooms or rooms[number]["guest"] == "":
        print("This room has no guest")
        return

    room = rooms[number]
    bill = PRICES[room["type"]] * room["nights"]
    print("\n----- BILL -----")
    print(f"Guest : {room['guest']}")
    print(f"Room  : {number} ({room['type']})")
    print(f"Nights: {room['nights']}")
    print(f"Total : Rs {bill}")
    print("----------------")

    room["guest"] = ""
    room["nights"] = 0
    save_rooms(rooms)


def show_guests(rooms):
    print("\nCurrent guests:")
    found = False
    for number, room in rooms.items():
        if room["guest"] != "":
            print(f"  Room {number}: {room['guest']} ({room['nights']} nights)")
            found = True
    if not found:
        print("  No guests right now")


def main():
    rooms = load_rooms()
    while True:
        print("\n=== Hotel Management ===")
        print("1. View available rooms")
        print("2. Book a room")
        print("3. Check out")
        print("4. View guests")
        print("5. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show_available(rooms)
        elif choice == "2":
            book_room(rooms)
        elif choice == "3":
            check_out(rooms)
        elif choice == "4":
            show_guests(rooms)
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()