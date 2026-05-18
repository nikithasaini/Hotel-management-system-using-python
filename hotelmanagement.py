from os import system

class Customer:
    def __init__(self):
        self.userid = 0
        self.room_no = 0
        self.username = ""
        self.userphone_no = ""

    def read(self):
        self.userid = int(input("Enter user ID: "))
        self.username = input("Enter user Name: ")
        self.userphone_no = input("Enter user Phone Number: ")
        self.room_no = int(input("Enter user Room Number: "))

    def display(self):
        print("User ID:", self.userid)
        print("User Name:", self.username)
        print("User Phone Number:", self.userphone_no)
        print("User Room Number:", self.room_no)


r = 0
totalrooms = 100


def Room():
    global r

    c = Customer()

    if r < totalrooms:
        print("Room is available")
        r += 1
    else:
        print("Room not available")
        return

    c.read()

    file = open("Details.txt", "a")

    file.write(
        str(c.userid) + " " +
        c.username + " " +
        c.userphone_no + " " +
        str(c.room_no) + "\n"
    )

    file.close()

    print("Room has Booked")


def CustomerDetails():
    try:
        file = open("Details.txt", "r")

        for line in file:
            data = line.split()

            userid = data[0]
            username = data[1]
            userphone_no = data[2]
            room_no = data[3]

            print("Customer ID:", userid, end=" ")
            print("Customer Name:", username, end=" ")
            print("Customer Phone Number:", userphone_no, end=" ")
            print("Customer Room Number:", room_no)

        file.close()

    except FileNotFoundError:
        print("No customer records found")


def Totalbill():
    print("Enter your choice")
    print("1.NON AC")
    print("2.AC")
    print("3.DELUXE")

    ch = int(input())

    no_of_sessions = int(input("Enter the number of sessions stayed: "))

    if ch == 1:
        per_session = 500

    elif ch == 2:
        per_session = 700

    else:
        per_session = 1000

    price = per_session * no_of_sessions

    print("Total bill:", price)


while True:
    print("\nHotel management system")
    print("1.Room")
    print("2.CustomerDetails")
    print("3.Totalbill")
    print("4.Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        Room()

    elif choice == 2:
        CustomerDetails()

    elif choice == 3:
        Totalbill()

    elif choice == 4:
        break

    else:
        print("Invalid choice")