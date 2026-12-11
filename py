
employees = {}

def add_employee():
    emp_id = input("Enter Employee ID: ")
    if emp_id in employees:
        print("Employee ID already exists!")
        return

    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    employees[emp_id] = {
        "name": name,
        "department": department,
        "salary": salary
    }

    print("Employee added successfully!")

def display_employees():
    if not employees:
        print("No employee records found.")
        return

    for emp_id, details in employees.items():
        print("\nEmployee ID:", emp_id)
        print("Name:", details["name"])
        print("Department:", details["department"])
        print("Salary:", details["salary"])

def search_employee():
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        print("Employee Details:", employees[emp_id])
    else:
        print("Employee not found!")

def update_employee():
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        employees[emp_id]["name"] = input("Enter new name: ")
        employees[emp_id]["department"] = input("Enter new department: ")
        employees[emp_id]["salary"] = float(input("Enter new salary: "))
        print("Employee updated successfully!")
    else:
        print("Employee not found!")

def delete_employee():
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        del employees[emp_id]
        print("Employee deleted successfully!")
    else:
        print("Employee not found!")

while True:
    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        display_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        update_employee()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")
