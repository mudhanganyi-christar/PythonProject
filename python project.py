students = {
    "Mitchell": [70, 80, 90],
    "Christar": [60, 75, 85],
    "Stacy": [50, 76,92],
    "Panashe": [20, 46,92],
    "Trish": [35, 85,100],
    "Takuety    ": [100, 10,15]
    }

search = input("Enter student name: ")

if search in students:
    print("Scores:", students[search])

    average = sum(students[search]) / len(students[search])
    print("Average:", average)

else:
    print("Student not found")