import array
import json

students ={}

def save_students_to_file():
    data={}
    for sid, info in students.items():
        data[sid]={
            "name":info["name"],
            "age":info["age"],
            "courses":info["courses"],
            "grades":list(info["grades"])
        }

    with open("student.json","w") as f:
        json.dump(data,f, indent=4)

def load_students_from_file():
    global students
    try:
        with open("student.json","r") as f:
            data=json.load(f)
        for sid, info in data.items():
            info['grades']=array.array('f',info['grades'])

        students=data
    except FileNotFoundError:
        students={}
            
def add_student():
    ID=input("Enter student ID: ")
    name=input("Enter student name: ")
    age=int(input("Enter student age: "))
    courses=input("Enter courses (comma separated): ").split(",")
    gardes_list=list(map(float,input("Enter grades (comma separated): ").split(",")))
    gardes=array.array('f',gardes_list)

    students[ID]={
        "name":name,
        "age":age,
        "courses":courses,
        "grades":gardes
    }
    save_students_to_file()
    print("students added successfully.")

def remove_student():
    ID=input("Enter student ID to remove: ")
    if ID in students:
        del students[ID]
        save_students_to_file()
        print("Student removed successfully.")
    else:
        print("Student ID not found.")

def students_details():
    for sid, info in students.items():
        print(f"ID:{sid}, Name:{info['name']},Age:{info['age']}")
        print(f"Courses:{info['courses']}")
        print(f"Grades:{list(info['grades'])}")

def search_students():
    name=input("Enter student name to search: ")
    found=False
    for sid, info in students.items():
        if info['name'].lower()==name.lower():
            print(f"ID:{sid}, Name:{info['name']}, Age:{info['age']}")
            print(f'Courses:{info['courses']}')
            print(f'Grades:{list(info['grades'])}')
            found=True
    if not found:
        print("Student not found.")

def unique_courses():
    course_set=set()
    for info in students.values():
        course_set.update(info['courses'])
    print("Unique courses offered:",course_set)

def avg_grade():
    for sid, info in students.items():
        avg=sum(info["grades"])/len(info["grades"])
        print(f"name:{info['name']}'s, Average Grade:{avg: .2f}")


load_students_from_file()
while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. View Students Details")           
    print("4. Search Student by Name")
    print("5. View Unique Courses Offered")
    print("6. View Average Grade for Each Student")
    print("7. Exit") 

    choice=input("Enter your choice (1-7): ")
    if choice=='1':
        add_student()
    elif choice=='2':
        remove_student()
    elif choice=='3':
        students_details()
    elif choice=='4':
        search_students()
    elif choice=='5':
        unique_courses()
    elif choice=='6':
        avg_grade()
    elif choice=='7':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")


                   
    



              