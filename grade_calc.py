def grade_calculator(subject1,subject2,subject3):
    total = subject1 + subject2 + subject3
    if subject1<35 or subject2<35 or subject3<35:
        return "F"
    avg=total//3
    if avg>=35 and avg<50:
        return "C"
    elif avg>=50 and avg<75:
        return "B"
    else:
        return "A"
test1=grade_calculator(100,80,70)
test2=grade_calculator(70,60,50)
print("Grade of test1 :",test1)
print("Grade of test2 :",test2)