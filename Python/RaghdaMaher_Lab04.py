
import json
import re
def read_file():
    count=0
    while(count==0):
        name=input("Enter file name:")    
        try :
                with open(name, "r") as file:
                  content = file.read()
        except FileNotFoundError :
                # Raised when the requested file does not exist.
                print (f"Error: File '{name}' not found.")
                flag=input("Would you like to try again? (yes/no):")
                if flag.strip().lower()=="yes":
                    continue
                else :
                    return
        else :
                count=1
                return content
def write_on_file():
        name=input("Enter file name:")  
        content=input("Enter text to save:")        
        try :
             with open(name, "w") as file:
                 file.write(content)
        except PermissionError :
                         # Raised when the program does not have permission to read the file.
                        print (f"Error: Permission denied to write to {name}'.")
        except IOError:
        # Handles other file-writing errors.
            print(f"Error: Unable to write to '{name}'.")
        else:
           
            with open(name, "r") as file:
                    content_to_read = file.read()
            print(f"Data saved successfully to {name}.\nContents of {name}:{content_to_read}")
def save_on_json():
    data = {
            "name": "Alice",
            "age": 25,
            "city": "New York"
            }       
    try:
        with open("data.json","w") as file :
                json.dump(data,file,indent=4)
    except IOError:
          # Handles other input/output errors while reading the file.
        print("Error: Unable to write to the file.")

    else:
        print(f"Data saved successfully to data.json")
        try:
            with open("data.json", "r") as file:
                content = json.load(file)
                print("Contents of data.json:")
                print(content)

        except IOError:
            print("Error: Unable to read the file.")
def validate_user_input():
      name=input("Enter Your name:")
      
      if not (name.replace(" ","").isalpha()) or not name.strip():
         print("Error: Name must contain only alphabetic characters and spaces and cannot be empty.")
         return
      try:
        age = int(input("Enter your age: "))

        if age <= 0:
            print("Error: Age must be a positive integer.")
            return

      except ValueError:
         # Raised when the age cannot be converted into an integer.
        print("Error: Age must be a valid integer.")
        return
      email=input("Enter Your email:")
      pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

      if not re.match(pattern,email):
        print("Invalid email format")
        return 
      
      city = input("Enter your city: ")
      if not (city.replace(" ","").isalpha()) or not city.strip():
        print("Error: City must be a non-empty string.")
        return
      return [name,age,email,city]
def save_on_json_cus():
    valid = validate_user_input()

    if valid is None:
        return

    name, age, email, city = valid

    data = {
        "name": name,
        "age": age,
        "email": email,
        "city": city
    }

    try:
        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

    except IOError:
        print("Error: Unable to write to the file.")
        return

    print("Data saved successfully to data.json.")

    try:
        with open("data.json", "r") as file:
            content = json.load(file)

        print("Contents of data.json:")
        print(json.dumps(content))

    except IOError:
        print("Error: Unable to read or decode the file.")

def main():
      while True:
          
        print("   FILE MENU   ")
        print("1. Read a file")
        print("2. Write to a file")
        print("3. Save data to JSON")
        print("4.Validate data")
        print("5.customized data to save in json ")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            content=read_file()
            print(content)

        elif choice == "2":
            write_on_file()

        elif choice == "3":
            save_on_json()

        elif choice == "4":
            valid=validate_user_input()
            if valid :
                 print("\nValidated Data:")
                 print(f"Name: {valid[0]}")
                 print(f"Age: {valid[1]}")
                 print(f"Email: {valid[2]}")
                 print(f"city: {valid[3]}")     
        elif choice=="5":
            save_on_json_cus()  
        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")
main()