# # ONLINE EXAM SIMILATION
# Registered = input("Are you registered for Exam: (Yes/No):")
# Tuition_fee = input("Are The Tuition Paid Already?:): (Yes/No):")
# if Registered == "Yes" and Tuition_fee == "Yes":
#     print ("You're Cleared")
# elif Registered == "Yes" and Tuition_fee == "No":
#     print("Not Allowed into the Exam")
# elif Registered == "No" and Tuition_fee == "Yes":
#     print("Not Allowed into the Exam")
# else:
#     print("Not Allowed to come to School")

# # CHECKING NUMBER
# number = float(input("Enter a Number of Your choice: "))
# if number > 0:
#     print("The Number is positive")
# elif number < 0:
#     print("The Number is Negative")
# else:
#     print("The Number is Neutral")  
   
# # GADING System
# Grades = float(input("Enter Your Grades: "))
# if Grades >= 80:
#     print("A")
# elif Grades >= 70:
#     print("B")
# elif Grades >= 60:
#     print("C")
# elif Grades >= 50:
#     print("D")
# else:
#     print("F")


# # SALARY GROWN (initial Salary is 100,000Frw)
# Year = float(input("Enter Your Year: "))
# if Year >= 10:
#     print(int((100000*0.5)+100000))
# elif Year >= 5:
#     print(int((100000*0.2)+100000))
# else:
#     print(int((100000*0)+100000))

# # ______ other way (2)
# new_salary = float(input("Enter Your Salary: "))
# Experience = int(input("Enter Your Experience: "))
# if Experience >= 10:
#     new_salary = new_salary + (0.5*new_salary)
#     print(f"Your New Salary is {new_salary}Frw")
# elif Experience >= 5:
#     new_salary = new_salary + (0.2*new_salary)
#     print(f"Your New Salary is {new_salary}Frw")
# else:
#     print(f"Your New Salary is {new_salary}Frw")

# # DAYS OF WEEK
# Day: str = input("Enter Day: ")

# match Day:
#     case "1":
#         print("Monday")
#     case "2":
#         print("Tuesday")
#     case "3":
#         print("Wednesday")
#     case "4":
#         print("Thursday")
#     case "5":
#         print("Friday")
#     case "6":
#         print("Saturday")
#     case "7":
#         print("Sunday")
#     case _:
#         print("Please choose a valid number for Day")

# # menu: str = input("Choose a category:\n1. Drinks\n2. Food\n3. Desserts\nEnter choice: ")

# match menu:
#     case "1":
#         print("Drinks Menu:")
#         print("1. Water - Frw1")
#         print("2. Soda - Frw2")
#         print("3. Juice - Frw3")

#     case "2":
#         print("Food Menu:")
#         print("1. Burger - Frw5")
#         print("2. Pizza - Frw8")
#         print("3. Pasta - Frw7")

#     case "3":
#         print("Desserts Menu:")
#         print("1. Ice Cream - Frw3")
#         print("2. Cake - Frw4")
#         print("3. Pie - Frw4")

#     case _:
#         print("Invalid choice. Please select 1, 2, or 3.")

# # Traffic_light = input("Enter Color Representing Traffic Light: ")

# match Traffic_light:
#     case "Red" | "red":
#         print("Please Stop the vehicle")
#     case "Yellow" | "yellow":
#         print("Please Go Slow!")
#     case "Green" | "green":
#         print("Please start Moving")
#     case _:
#         print("you entered an invalid input!")     
# match Traffic_light:
#     case "Red" | "red":
#         print("Please Stop the vehicle")
#     case "Yellow" | "yellow":
#         print("Please Go Slow!")
#     case "Green" | "green":
#         print("Please start Moving")
#     case _:
#         print("you entered an invalid input!")

# # Example of Loan Request simulation
# credit_score = int(input("Enter the credit score: "))
# match credit_score:
#     case score if score >= 750:
#         print("Loan Approved!")
#     case score if 650 <= score < 750:
#         print("Loan Approved with a condition for now")
#     case score if 550 <= score < 650:
#         print("Loan requires manual review.")
#     case _:
#         print("Your Loan is rejected please!")