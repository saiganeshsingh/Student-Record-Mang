FILE_NAME="record.txt"

def add_student():
    data = {
        "name": input("Enter name of the student: "),
        "age": input("Enter age of the student: "),
        "roll_no": input("Enter roll no of the student: "),
        "mobile_no": input("Enter mobile no of the student: ")
    }


    with open(FILE_NAME, "a") as file:
        file.write(
            f"{data['name']},{data['age']},{data['roll_no']},{data['mobile_no']}\n"
        )

    print("Student record added successfully")
    print(data)   


def display_student():
    print("\nStudent Records\n")
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                name, age, roll_no, mobile_no = line.strip().split(",")
                print(f"Name: {name}, Age: {age}, Roll No: {roll_no}, Mobile: {mobile_no}")
    except FileNotFoundError:
        print("File not found")


while True:
    choice = int(input("\nEnter your choice:\n1. Add student\n2. Display students\n3. Exit\n"))

    if choice == 1:
        add_student()
    elif choice == 2:
        display_student()
    elif choice == 3:
        print("Exiting program...")
        break
    else:
        print("Invalid choice")
