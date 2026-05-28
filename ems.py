# ============================================
#       Employee Management System (EMS)
# ============================================

employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Priya', 'age': 32, 'department': 'Engineering', 'salary': 85000},
    103: {'name': 'Rajan', 'age': 45, 'department': 'Finance', 'salary': 72000},
}


# ---------- MAIN MENU ----------
def main_menu():
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("\nThank you for using EMS. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


# ---------- ADD EMPLOYEE ----------
def add_employee():
    print("\n--- Add New Employee ---")

    # Employee ID (must be unique)
    while True:
        try:
            emp_id = int(input("Enter Employee ID: "))
            if emp_id in employees:
                print(f"ID {emp_id} already exists. Please enter a unique ID.")
            else:
                break
        except ValueError:
            print("Invalid! Employee ID must be a number.")

    # Name
    name = input("Enter Employee Name: ").strip()

    # Age
    while True:
        try:
            age = int(input("Enter Employee Age: "))
            if 18 <= age <= 80:
                break
            else:
                print("Age must be between 18 and 80.")
        except ValueError:
            print("Invalid! Age must be a number.")

    # Department
    department = input("Enter Employee Department: ").strip()

    # Salary
    while True:
        try:
            salary = float(input("Enter Monthly Salary: "))
            if salary >= 0:
                break
            else:
                print("Salary cannot be negative.")
        except ValueError:
            print("Invalid! Salary must be a number.")

    # Save to dictionary
    employees[emp_id] = {
        'name': name,
        'age': age,
        'department': department,
        'salary': salary
    }

    print(f"\nEmployee '{name}' (ID: {emp_id}) added successfully!")


# ---------- VIEW ALL EMPLOYEES ----------
def view_employees():
    print("\n--- All Employees ---")

    if not employees:
        print("No employees available.")
        return

    print(f"\n{'ID':<8} {'Name':<20} {'Age':<6} {'Department':<15} {'Salary':>12}")
    print("-" * 65)

    for emp_id in sorted(employees):
        e = employees[emp_id]
        print(f"{emp_id:<8} {e['name']:<20} {e['age']:<6} {e['department']:<15} Rs.{e['salary']:>10,.0f}")

    print("-" * 65)
    avg = sum(e['salary'] for e in employees.values()) / len(employees)
    print(f"Total: {len(employees)} employees  |  Avg Salary: Rs.{avg:,.0f}")


# ---------- SEARCH EMPLOYEE ----------
def search_employee():
    print("\n--- Search Employee ---")

    try:
        emp_id = int(input("Enter Employee ID to search: "))
    except ValueError:
        print("Invalid! Please enter a numeric ID.")
        return

    if emp_id in employees:
        e = employees[emp_id]
        print(f"\nEmployee Found:")
        print(f"  ID         : {emp_id}")
        print(f"  Name       : {e['name']}")
        print(f"  Age        : {e['age']}")
        print(f"  Department : {e['department']}")
        print(f"  Salary     : Rs.{e['salary']:,.0f}")
    else:
        print(f"\nEmployee with ID {emp_id} not found.")


# ---------- RUN PROGRAM ----------
if __name__ == "__main__":
    main_menu()