name = input("Enter student name: ")

m1 = int(input("Enter marks in English: "))
m2 = int(input("Enter marks in Maths: "))
m3 = int(input("Enter marks in Science: "))

total = m1 + m2 + m3
average = total / 3

print("\n----- Student Report -----")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")