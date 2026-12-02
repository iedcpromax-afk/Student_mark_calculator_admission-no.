maths = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total and average marks
total = maths + python + chemistry
average = total / 3

# Assign grade based on average marks
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display the final result
print("\n----- Student Result -----")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)