# Student Marks Calculator

math = float(input("Enter Mathematics mark: "))
python = float(input("Enter Python mark: "))
chemistry = float(input("Enter Chemistry mark: "))

total = math + python + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("\n----- RESULT -----")
print("Total Marks =", total)
print("Average Marks =", average)
print("Grade =", grade)
