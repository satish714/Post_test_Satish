
students = {"shivani", "satish", "shivangi", "ram", "ranu", "ram", "ravi", "tishi", "satish"}
print("Students set:", students)


students.add("priya")
students.add("ankit")
print("Updated students set:", students)


student_marks = {
    "shivani": 82,
    "satish": 74,
    "shivangi": 59,
    "ram": 65,
}


for name, marks in student_marks.items():
    if marks >= 75:
        print(name, "Distinction")
    elif marks >= 60:
        print(name, "Pass")
    else:
        print(name, "Fail")
