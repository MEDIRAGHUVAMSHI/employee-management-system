
from database import connect_db


def add_employee():
    print("\n--- Register Employee ---")

    name = input("Enter employee name: ").strip()
    email = input("Enter email: ").strip()
    phone = input("Enter phone number: ").strip()
    department = input("Enter department: ").strip()
    designation = input("Enter designation: ").strip()

    try:
        salary = float(input("Enter salary: "))
        if salary < 0:
            print("Salary cannot be negative.")
            return
    except ValueError:
        print("Invalid salary.")
        return

    joining_date = input("Enter joining date (YYYY-MM-DD): ").strip()

    connection = connect_db()

    try:
        connection.execute("""
            INSERT INTO employees
            (name, email, phone, department, designation, salary, joining_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, email, phone, department, designation,
              salary, joining_date))

        connection.commit()
        print("Employee registered successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        connection.close()


def view_employees():
    connection = connect_db()

    employees = connection.execute(
        "SELECT * FROM employees ORDER BY employee_id"
    ).fetchall()

    total_employees = connection.execute(
        "SELECT COUNT(*) FROM employees"
    ).fetchone()[0]

    connection.close()

    print("\n========== EMPLOYEE LIST ==========")
    print("Total Employees:", total_employees)

    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        print("\nEmployee ID:", employee[0])
        print("Name:", employee[1])
        print("Email:", employee[2])
        print("Phone:", employee[3])
        print("Department:", employee[4])
        print("Designation:", employee[5])
        print("Salary:", employee[6])
        print("Joining Date:", employee[7])

    print("\n===================================")


def update_employee():
    print("\n--- Update Employee ---")

    try:
        employee_id = int(input("Enter employee ID to update: "))
    except ValueError:
        print("Invalid employee ID.")
        return

    connection = connect_db()

    employee = connection.execute(
        "SELECT * FROM employees WHERE employee_id = ?",
        (employee_id,)
    ).fetchone()

    if employee is None:
        print("Employee not found.")
        connection.close()
        return

    print("\nCurrent Employee Details:")
    print("Name:", employee[1])
    print("Email:", employee[2])
    print("Phone:", employee[3])
    print("Department:", employee[4])
    print("Designation:", employee[5])
    print("Salary:", employee[6])
    print("Joining Date:", employee[7])

    print("\nEnter new details:")

    name = input("New name: ").strip()
    email = input("New email: ").strip()
    phone = input("New phone: ").strip()
    department = input("New department: ").strip()
    designation = input("New designation: ").strip()

    try:
        salary = float(input("New salary: "))
        if salary < 0:
            print("Salary cannot be negative.")
            connection.close()
            return
    except ValueError:
        print("Invalid salary.")
        connection.close()
        return

    joining_date = input("New joining date (YYYY-MM-DD): ").strip()

    try:
        connection.execute("""
            UPDATE employees
            SET name = ?, email = ?, phone = ?,
                department = ?, designation = ?,
                salary = ?, joining_date = ?
            WHERE employee_id = ?
        """, (name, email, phone, department, designation,
              salary, joining_date, employee_id))

        connection.commit()
        print("Employee updated successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        connection.close()


def delete_employee():
    print("\n--- Delete Employee ---")

    try:
        employee_id = int(input("Enter employee ID to delete: "))
    except ValueError:
        print("Invalid employee ID.")
        return

    connection = connect_db()

    try:
        employee = connection.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,)
        ).fetchone()

        if employee is None:
            print("Employee not found.")
            return

        print("\nEmployee Details:")
        print("Name:", employee[1])
        print("Email:", employee[2])

        confirm = input("Confirm deletion? (yes/no): ").strip()

        if confirm.lower() == "yes":
            connection.execute(
                "DELETE FROM employees WHERE employee_id = ?",
                (employee_id,)
            )
            connection.commit()
            print("Employee deleted successfully!")
        else:
            print("Delete operation cancelled.")

    except Exception as error:
        print("Error:", error)

    finally:
        connection.close()


def search_employee():
    print("\n--- Search Employee ---")

    keyword = input(
        "Enter employee name, email, or department: "
    ).strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    connection = connect_db()

    try:
        employees = connection.execute("""
            SELECT * FROM employees
            WHERE name LIKE ?
               OR email LIKE ?
               OR department LIKE ?
            ORDER BY employee_id
        """, (
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%"
        )).fetchall()

    except Exception as error:
        print("Search error:", error)
        return

    finally:
        connection.close()

    if not employees:
        print("No matching employees found.")
        return

    print("\n========== SEARCH RESULTS ==========")

    for employee in employees:
        print("\nEmployee ID:", employee[0])
        print("Name:", employee[1])
        print("Email:", employee[2])
        print("Phone:", employee[3])
        print("Department:", employee[4])
        print("Designation:", employee[5])
        print("Salary:", employee[6])
        print("Joining Date:", employee[7])

    print("\n====================================")


def main():
    while True:
        print("\n=================================")
        print("EMPLOYEE MANAGEMENT SYSTEM")
        print("=================================")
        print("1. Register Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Search Employee")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            update_employee()

        elif choice == "4":
            delete_employee()

        elif choice == "5":
            search_employee()

        elif choice == "6":
            print("Application closed.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
