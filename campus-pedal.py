
from datetime import datetime
import math

# Campus Pedal - Bicycle Rental Management System

HOURLY_RATE = 10  # ETB per hour

bicycles = []
customers = []
rentals = []

next_bicycle_id = 1
next_rental_id = 1


# ---------------- BICYCLE MANAGEMENT ----------------

def add_bicycle():
    print("Not implemented yet.")


def view_bicycles():
    print("Not implemented yet.")


def bicycle_menu():
    print("Not implemented yet.")


# ---------------- CUSTOMER MANAGEMENT ----------------

def register_customer():
    print("Not implemented yet.")


def view_customers():
    print("Not implemented yet.")


def customer_menu():
    print("Not implemented yet.")


# ---------------- BICYCLE RENTAL ----------------

def rent_bicycle():
    print("Not implemented yet.")


# ---------------- BICYCLE RETURN ----------------

def return_bicycle():
    print("Not implemented yet.")


# ---------------- RENTAL FEE ----------------

def calculate_fee(rental):
    print("Not implemented yet.")


def fee_menu():
    print("Not implemented yet.")


# ---------------- RENTAL RECORDS ----------------

def view_records():
    print("Not implemented yet.")


# ---------------- DASHBOARD ----------------

def dashboard():
    print("Not implemented yet.")


# ---------------- MAIN MENU ----------------

def main():

    while True:

        print("\n================================")
        print("          CAMPUS PEDAL")
        print(" Bicycle Rental Management System")
        print("================================")

        print("1. Bicycle Management")
        print("2. Customer Management")
        print("3. Rent a Bicycle")
        print("4. Return a Bicycle")
        print("5. Calculate Rental Fee")
        print("6. View Rental Records")
        print("7. Dashboard")
        print("0. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            bicycle_menu()

        elif choice == "2":
            customer_menu()

        elif choice == "3":
            rent_bicycle()

        elif choice == "4":
            return_bicycle()

        elif choice == "5":
            fee_menu()

        elif choice == "6":
            view_records()

        elif choice == "7":
            dashboard()

        elif choice == "0":
            print("Thank you for using Campus Pedal!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
