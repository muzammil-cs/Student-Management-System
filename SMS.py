
class SMS:
    def __init__(self):
        self.filename = 'student_record.csv'
        
        try:
            with open(self.filename,'r') as f:
                pass
        except FileNotFoundError:
            with open(self.filename,'w') as f:
                f.write("ID,Name,Grade,University\n")

    def addStudent(self):
      
        existing_ids = set()
        with open(self.filename, 'r') as f:
            next(f)  
            for line in f:
                fields = line.strip().split(',')
                existing_ids.add(fields[0])

        new_records = []
        while True:
            record = input('Add record in format(id,name,grade,university): ').strip()
            fields = record.split(',')
            if len(fields) != 4:
                print("Please enter all 4 fields.")
                continue

            id_, name, grade, university = fields

            if not id_.isdigit():
                print("ID must be numeric.")
            elif id_ in existing_ids:
                print(f"ID {id_} already exists. Please enter a unique ID.")
            elif not name.replace(" ","").isalpha():
                print("Name must contain only letters and spaces.")
            elif not grade.isalnum():
                print("Grade must be alphanumeric.")
            elif not university.replace(" ","").isalpha():
                print("University must contain only letters and spaces.")
            else:
                new_records.append(f"{id_},{name},{grade},{university}\n")
                existing_ids.add(id_) 
                print("Record added successfully.")

            inp = input('Do you want to add again (y/n): ').strip().lower()
            if inp == 'n':
                break

        if new_records:
            with open(self.filename,'a') as f:
                f.writelines(new_records)

    def display_students(self):
        with open(self.filename,'r') as f:
            lines = f.readlines()
            if len(lines)<=1:
                print("No student records found.")
                return
            print("\n--- Student Records ---")
            for line in lines[1:]:  
                id_, name, grade, university = line.strip().split(',')
                print(f"ID: {id_}, Name: {name}, Grade: {grade}, University: {university}")
            print("----------------------\n")

    def search_student(self):
        inp=input('Enter student id: ').strip()
        found = False
        with open(self.filename,'r') as f:
            next(f)  
            for line in f:
                fields = line.strip().split(',')
                if fields[0]==inp:
                    print(f"Record found: ID: {fields[0]}, Name: {fields[1]}, Grade: {fields[2]}, University: {fields[3]}")
                    found = True
                    break
        if not found:
            print(f"No student found with ID {inp}.")

    def delete_student(self):
        inp=input('Enter student id: ').strip()
        new_record=[]
        deleted = False
        with open(self.filename,'r') as f:
            header = f.readline()
            new_record.append(header)
            for line in f:
                fields = line.strip().split(',')
                if fields[0]!=inp:
                    new_record.append(line)
                else:
                    deleted=True
        with open(self.filename,'w') as f:
            f.writelines(new_record)
        if deleted:
            print(f"Student with ID {inp} deleted successfully.")
        else:
            print(f"No student found with ID {inp}.")

st=SMS()
while True:
    inp=input("To add student,press 1\nTo delete a Student,Press 2\nTo view all students,press 3\nTo Search a Student,press 4\nTo exit ,press 5\n").strip()
    if inp=='1':
        st.addStudent()
    elif inp=='2':
        st.delete_student()
    elif inp=='3':
        st.display_students()
    elif inp=='4':
        st.search_student()
    elif inp=='5':
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Try again.\n")
