# Hotel Management System

A simple hotel management program I made in Python. It runs in the terminal and lets you book rooms, check guests out and print their bill. Room data is saved in a CSV file, so nothing is lost when the program is closed.

## What it can do
- Show the rooms that are free, with their prices
- Book a room for a guest
- Check out a guest and print the bill
- Show who is staying in the hotel right now

## Rooms and prices
| Type | Rooms | Price per night |
|---|---|---|
| Single | 101 to 104 | Rs 3000 |
| Double | 105 to 108 | Rs 5000 |
| Suite | 109 and 110 | Rs 9000 |

## Files
- `main.py` is the main program
- `rooms.csv` stores the room data (room number, type, guest name, nights)

## How to run
You need Python 3. Keep both files in the same folder and run:

    python main.py

Then choose an option from the menu.

## Example
This is the bill after checking out a guest:

    ----- BILL -----
    Guest : Ali
    Room  : 101 (single)
    Nights: 3
    Total : Rs 9000
    ----------------

## What I learned
This project helped me practice functions, dictionaries and loops in one program. I learned how to save data in a CSV file and read it back, so the bookings stay even after I close the program. I also learned to handle wrong input, like an invalid room number or an empty name, so the program does not crash. It was my first project that I put on GitHub.