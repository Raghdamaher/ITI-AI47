import time
import os

def search_key(search_key, ids, names, salaries, departments):
                        result=[]
                        if search_key and not search_key.isalpha():
                            print("invalid search key")
                            return []
                        elif not search_key :
                          for index,value in enumerate(names) :
                              if value=="":
                                result.append([ids[index],value,salaries[index],departments[index]])
                        else :
                          for index,value in enumerate(names) :
                              if value.lower().startswith(search_key.lower().strip()):
                                result.append([ids[index],value,salaries[index],departments[index]])
                        return result
def add_new(user_info, ids, names, salaries, departments):
            parts = user_info.split(",")
            if len(parts) != 3:
                print("Invalid entry")
                time.sleep(2)
                return


            name, salary, dept = [part.strip() for part in parts]
            if name and not name.replace(" ", "").isalpha():
                print("Invalid name")
                time.sleep(2)
                return

            if dept and not dept.replace(" ", "").isalpha():
                print("Invalid department")
                time.sleep(2)
                return
            if len(ids)==0 :
              ids.append(1)
            else:
               ids.append(ids[-1] + 1)
            names.append(" ".join(name.split()))
            departments.append(" ".join(dept.split()))
            if  not salary or not salary.isdigit():
                 salaries.append(0.0)
            else :
                salaries.append(float(salary))

            print(
                f"New Employee Added: ID: {ids[-1]}, "
                f"Name: {names[-1]}, Salary: {salaries[-1]}, "
                f"Department: {departments[-1]}"
            )

            time.sleep(2)

def del_name(ids, names, salaries, departments):
               result=search_key(input("search by first name :").strip(), ids, names, salaries, departments)
               if len(result) !=0 :
                      for emp_id, name, salary, dept in result:
                                      print(
                                      f"Emplyee deleted : \n"
                                      f"ID: {emp_id}, Name: {name}, "
                                      f"Salary: {salary}, Department: {dept}"
                                      )
                      for del_val in result :
                          ids.remove(del_val[0])
                          names.remove(del_val[1])
                          salaries.remove(del_val[2])
                          departments.remove(del_val[3])
               else :
                  print("no employees found")
               time.sleep(2)
def show_all(ids, names, salaries, departments):
            for count in range(len(ids)):
                 print(f"ID :{ids[count]} , Name: {names[count]} , Salary: {salaries[count]} ,Department : {departments[count]} ")
            time.sleep(2)
def main():

    ids = [1, 2, 3, 4]
    names = ["ahmed ali", "Ali ahmed", 'amr ahmed', 'ali mahmoud']
    salaries = [2000, 3000, 4000, 5000]
    departments = ['finance', 'HR','Eng','HR']
    while True:
        # Clear the screen
        # --- MENU ---
        print("Welcome to Employees Database")
        print("1 - New")
        print("2 - Search")
        print("3 - Delete")
        print("4 - Show All")
        print("5 - Quit")

        choice = input("Choose Process: ")

        match choice:

          case "1":
            user_info = input("Enter Name, Salary, Department: ")
            add_new(user_info, ids, names, salaries, departments)

          case "2":
                result=search_key(input("search by first name :").strip(), ids, names, salaries, departments)
                if (len(result)==0):
                  print("no employees found")
                else :
                  for emp_id, name, salary, dept in result:
                         print(
                                f"ID : {emp_id}, Name : {name}, "
                                f"Salary: {salary}, Department: {dept}"
                          )


          case "3" :
                del_name(ids, names, salaries, departments)
                time.sleep(2)
          case "4":
                show_all(ids, names, salaries, departments)
                time.sleep(2)
          case "5":
                print("Goodbye!")
                time.sleep(2)
                break

if __name__=='__main__':
    main()



