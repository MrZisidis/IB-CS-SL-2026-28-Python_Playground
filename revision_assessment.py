# Student Exercise 2
# code = "cs2027-SL-EXAM"
# # print(code[7:9])
#
# def get_prefix(product_code):
#   # Write your solution here
#   return product_code[:3].upper()
#
# print(get_prefix(code))


# Student Exercise 3
# Unsafe Code

try:
  num1 = float(input("Enter numerator: "))
  num2 = float(input("Enter denominator: "))
  result = num1 / num2
  print("Result:", result)

except ValueError:
  print("Please enter a number as numerator and denominator")
except ZeroDivisionError:
  print("Please enter a non-zero denominator: ")

user_input = int(input("Enter your choice: "))


# def get_valid_age():
#   while True:
#     try:
#       age = int(input("Enter your age: "))
#       if age < 0:
#         print("Age cannot be negative.")
#       else:
#         return age
#     except ValueError:
#       print("Invalid input! Please enter a numeric integer.")
#     # finally:
#     print("This is always going to run!")
#
# return_value = get_valid_age()
# print(return_value)
# print(type(return_value))