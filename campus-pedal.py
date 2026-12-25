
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
    global next_bicycle_id

    model = input("Enter bicycle model: ").strip()

    if not model:
        print("Model cannot be empty.")
        return

    bicycle = {
        "id": next_bicycle_id,
        "model": model,
        "status": "Available"
    }

    bicycles.append(bicycle)
    next_bicycle_id += 1

    print("Bicycle added successfully.")


def view_bicycles():
    if not bicycles:
        print("No bicycles registered.")
        return

    print("\n--- Bicycle List ---")

    for bike in bicycles:
        print(
            f"ID: {bike['id']} | "
            f"Model: {bike['model']} | "
            f"Status: {bike['status']}"
        )


def bicycle_menu():
    while True:
        print("\n--- Bicycle Management ---")
        print("1. Add bicycle")
        print("2. View bicycles")
        print("0. Back")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_bicycle()
        elif choice == "2":
            view_bicycles()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# ---------------- CUSTOMER MANAGEMENT ----------------

def register_customer():
    customer_id = input("Enter customer ID: ").strip()

    if not customer_id:
        print("Customer ID cannot be empty.")
        return

    if any(c["id"] == customer_id for c in customers):
        print("Customer ID already exists.")
        return

    name = input("Enter customer name: ").strip()
    phone = input("Enter phone number: ").strip()

    if not name or not phone:
        print("Name and phone number are required.")
        return

    customer = {
        "id": customer_id,
        "name": name,
        "phone": phone
    }

    customers.append(customer)

    print("Customer registered successfully.")


def view_customers():
    if not customers:
        print("No customers registered.")
        return

    print("\n--- Customer List ---")

    for customer in customers:
        print(
            f"ID: {customer['id']} | "
            f"Name: {customer['name']} | "
            f"Phone: {customer['phone']}"
        )


def customer_menu():
    while True:
        print("\n--- Customer Management ---")
        print("1. Register customer")
        print("2. View customers")
        print("0. Back")

        choice = input("Choose: ").strip()

        if choice == "1":
            register_customer()
        elif choice == "2":
            view_customers()
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# ---------------- BICYCLE RENTAL ----------------

def rent_bicycle():
    global next_rental_id

    customer_id = input("Enter customer ID: ").strip()

    customer = next(
        (c for c in customers if c["id"] == customer_id),
        None
    )

    if customer is None:
        print("Customer not found.")
        return

    available = [b for b in bicycles if b["status"] == "Available"]

    if not available:
        print("No bicycles available.")
        return

    view_bicycles()

    try:
        bicycle_id = int(input("Enter bicycle ID to rent: "))
    except ValueError:
        print("Invalid bicycle ID.")
        return

    bike = next(
        (b for b in bicycles
         if b["id"] == bicycle_id and b["status"] == "Available"),
        None
    )

    if bike is None:
        print("Bicycle not found or already rented.")
        return

    rental = {
        "id": next_rental_id,
        "bicycle_id": bicycle_id,
        "customer_id": customer_id,
        "rented_at": datetime.now(),
        "returned_at": None
    }

    rentals.append(rental)
    next_rental_id += 1

    bike["status"] = "Rented"

    print("Bicycle rented successfully!")


# ---------------- BICYCLE RETURN ----------------

def return_bicycle():

    if not rentals:
        print("No rental records found.")
        return

    try:
        rental_id = int(input("Enter rental ID: "))
    except ValueError:
        print("Invalid rental ID. Please enter a number.")
        return

    # Find an active rental
    rental = next(
        (r for r in rentals
         if r["id"] == rental_id and r["returned_at"] is None),
        None
    )

    if rental is None:
        print("Active rental not found.")
        return

    # Find the bicycle
    bicycle = next(
        (b for b in bicycles if b["id"] == rental["bicycle_id"]),
        None
    )

    if bicycle is None:
        print("Bicycle not found. Return cancelled.")
        return

    return_time = datetime.now()
    duration = return_time - rental["rented_at"]

    if duration.total_seconds() < 0:
        print("Invalid rental time. Return cancelled.")
        return

    # Calculate fee: 10 ETB per started hour
    hours = max(1, math.ceil(duration.total_seconds() / 3600))
    fee = hours * HOURLY_RATE

    # Update rental and bicycle
    rental["returned_at"] = return_time
    bicycle["status"] = "Available"

    print("\n--- Bicycle Return Successful ---")
    print(f"Rental ID: {rental_id}")
    print(f"Bicycle: {bicycle['model']}")
    print(f"Returned at: {return_time}")
    print(f"Rental duration: {duration}")
    print(f"Rental fee: {fee} ETB")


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
