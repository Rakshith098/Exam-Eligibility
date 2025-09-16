present = int(input("Enter the number of days present during July to October: "))
absent = int(input("Enter the number of days absent during July to October: "))

percentage = present/(present + absent) * 100

print("Your total present percentage during July to October is ",percentage)

if percentage>= 75:
    print("You are eligible for the exam")
else:
    print("You are not eligible for the exam due to being absent for many days")