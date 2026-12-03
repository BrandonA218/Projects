#Brandon Agoston, 000996552

studentData = []
print("Enter 'exit' to end input.\n")

while True:
    name = input("Enter student name: ")

    if (name.lower() == "exit"):
        break
    
    grade = input("Enter student grade: ")

    student = [name, grade]
    studentData.append(student)

print("\nOutput Results:")

for item in studentData:
    print(item[0], "- Grade:", item[1])
