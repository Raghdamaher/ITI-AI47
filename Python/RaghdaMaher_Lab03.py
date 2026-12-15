"""
Employee Database Management System

This module manages employee records using Python lists and provides
a menu-driven interface for importing, adding, searching, deleting,
displaying, and exporting employee data.

Employee information is stored in four parallel lists:
    - ids: Employee identification numbers.
    - names: Employee names.
    - salaries: Employee salaries.
    - departments: Employee departments.

Main Features:
    - Import employee data from CSV and Pickle files.
    - Add new employees with input validation.
    - Search for employees by first name.
    - Delete employees matching a search criterion.
    - Display all employee records.
    - Export all employee records to a text file.
    - Export employee records grouped by department.
    - Export employee records to a Pickle file.
    - Display a menu to let users select operations.

The module imports RaghdaMaher_Lab02 as ra, which provides helper
functions for adding, searching, deleting, and displaying employees.

File Handling:
    - Employee_Data.csv: Source CSV file for importing employees.
    - test1.pkl: Pickle file used for importing and exporting employees.
    - emp.txt: Text file containing all employee records.
    - dep.txt: Text file containing employee records grouped by department.

The main() function runs the program menu until the user chooses to quit.

Dependencies:
    - time: Adds delays between menu operations.
    - os: Operating-system utilities.
    - csv: Reads employee records from CSV files.
    - pickle: Serializes and deserializes employee records.
    - pathlib.Path: Handles text file operations.
    - RaghdaMaher_Lab02: Custom module containing employee-management
      helper functions.
"""
import time
import os
import csv
import pickle
import RaghdaMaher_Lab02 as ra
from pathlib import Path
ids = [] 
names = [] 
salaries = [] 
departments = []

def import_csv():
        """Import employee records from a CSV file into the employee lists."""
        try :
           reader = csv.DictReader(open("Employee_Data.csv", "r"))
        except FileNotFoundError :
             print("csv file does not exist")
        else:
            count=0
            for row in reader:
                
                if not ids:
                    ids.append(1)
                    count=1
                    first_id_added=1
                else:
                     ids.append(ids[-1]+1)
                     if(count==0):
                         first_id_added=ids[-1]
                         print(first_id_added)
                         count=1
                names.append(row["name"])
                departments.append(row["department"])
                
                salaries.append(float(row["salary"])) 
            for count in range(first_id_added-1,len(ids)):
                 print("Added New Employee")
                 print(f"ID :{ids[count]} , Name: {names[count]} , Salary: {salaries[count]} ,Department : {departments[count]} ")

def add_new_employee():
    """Collect employee information and add a new employee."""
    user_info = input("Enter employee info separated by comma: ")
    ra.add_new(user_info, ids, names, salaries, departments)
def import_pickle():
    """Load employee records from a Pickle file."""
    try:
        with open("test1.pkl", "rb") as file:
            reader = pickle.load(file)
    except FileNotFoundError:
        print("Error: The pickle file does not exist.")
        return

    start = len(ids)
    count=0
    for row in reader:
        if count==0 :
           ids.append(row["id"]+start)
           count=1
           first_id_add=row["id"]+start
        else:
          ids.append(row["id"]+start)
        names.append(row["name"])
        salaries.append(float(row["salary"]))
        departments.append(row["department"])

    for count in range(first_id_add-1, len(ids)):
        print("Added New Employee")
        print(
            f"ID: {ids[count]}, Name: {names[count]}, "
            f"Salary: {salaries[count]}, "
            f"Department: {departments[count]}"
        )
def search_by_name():
   """Search for employees by first name and display the results."""
   result= ra.search_key(input("search by first name :").strip(), ids, names, salaries, departments)
   if (len(result)==0):
                  print("no employees found")
   else :
                  for emp_id, name, salary, dept in result:
                               print( f"ID : {emp_id}, Name : {name}, "
                                f"Salary: {salary}, Department: {dept}")

def delete_name():
    """Delete employee records matching the search criteria."""
    ra.del_name(ids, names, salaries, departments)

def show_all_data():
    """Display all employee records."""
    ra.show_all(ids, names, salaries, departments)
   
def export():
    """Export all employee records to a text file."""
    file_path = Path("emp.txt")

    content = ""

    for i in range(len(ids)):
        content += f"ID: {ids[i]}, Name: {names[i]}, "f"Salary: {salaries[i]}, Department: {departments[i]}\n"
        

    file_path.write_text(content, encoding="utf-8")


def export_by_department():
        """Export employee records grouped by department and return the grouped data."""
        dect = {}

        for index, value in enumerate(departments):
            department = value.strip().lower()

            if department not in dect:
                dect[department] = []

            dect[department].append([ids[index],names[index],salaries[index] ])

        with open("dep.txt", "w", encoding="utf-8") as file:
            for department, employees in dect.items():
                file.write(f"\nDepartment: {department}\n")

                for employee in employees:
                    file.write(
                        f"ID: {employee[0]}, Name: {employee[1]}, "
                        f"Salary: {employee[2]}, "
                        f"Department: {department}\n"
                    )

        return dect
                                             
def export_pickle():
        """Serialize and save all employee records to a Pickle file."""

        employees = [{ "id": ids[i],"name": names[i],"salary": salaries[i],"department": departments[i] }for i in range(len(ids))]
                        
        with open("test1.pkl", "wb") as file:
           pickle.dump(employees, file)


def quit():
    """Display a goodbye message before exiting the program."""
    print("Goodbye!")
    time.sleep(2)

def main():

    """Run the interactive employee database menu."""

    while True:
        # Clear the screen
        
        # --- MENU ---
        print("Welcome to Employees Database")
        print("0 - Import csv or pickle")
        print("1 - New")
        print("2 - Search")
        print("3 - Delete")
        print("4 - Show All")
        print("5 - Export")
        print("6 - Export Department")
        print("7 - Export Pickle")
        print("8 - Quit")

        choice = input("Choose Process: ")

        match choice:
            
            case "0":
                choice2 = input("Enter 1 for CSV or 2 for Pickle: ")
                if choice2 == "1":
                    import_csv()
                elif choice2 == "2":
                    import_pickle()
                else :
                    print("Invalid Choice")
                    continue
                time.sleep(2)
            case "1":
                add_new_employee()
                time.sleep(2)

            case "2":
                search_by_name()
                time.sleep(2)

            case "3":
                delete_name()
                time.sleep(2)

            case "4":
                show_all_data()
                time.sleep(2)
            
            case "5":
                export()
                time.sleep(2)

            case '6':
                export_by_department()
                time.sleep(2)
                
            case '7':
                export_pickle()
                time.sleep(2)
                    
            case "8":
                quit()
                break
            case _:
                print('Invalid Choice')
                time.sleep(2)
                continue
                  

if __name__=='__main__':
    main()