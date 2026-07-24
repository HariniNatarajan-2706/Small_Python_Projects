students = []

n = int(input("Enter the number of students: "))

for i in range(n):
    print(f"\nEnter details of Student {i+1}")

    name = input("Name: ")
    age = int(input("Age: "))
    cutoff = float(input("Cutoff: "))
    percentage = float(input("Percentage: "))

    students.append((name, age, cutoff, percentage))

print("\nSort Student Records")
print("1. Name")
print("2. Age")
print("3. Cutoff")
print("4. Percentage")

a = int(input("Enter your choice: "))

match a:
    case 1:
        students.sort(key=lambda x: x[0])
    case 2:
        students.sort(key=lambda x: x[1])
    case 3:
        students.sort(key=lambda x: x[2], reverse=True)
    case 4:
        students.sort(key=lambda x: x[3], reverse=True)
    case _:
        print("Invalid Choice")
print("\nSorted Student Records:")
for student in students:
    print(*student)