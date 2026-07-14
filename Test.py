
marks={"Alice": 85, "Bob": 92, "Charlie": 78, "David": 90, "Eve": 88}
average_score=sum(marks.values())/len(marks)
print("Average score of the class:", average_score)
Top_student=max(marks, key=marks.get)
print("Top student:", Top_student, "with score:", marks[Top_student])
Bottom_student=min(marks, key=marks.get)
print("Bottom student:", Bottom_student, "with score:", marks[Bottom_student])
Totalmarks=100
min_marks=50
name2=input("Enter student name: ")
if name2 in marks:
    score=marks[name2]
    if score < 50:
        print("Fail")
    elif score > 50 and score < 75:
        print("Pass")
    else:
        print("Distinction")
else:
    print("Student not found")
