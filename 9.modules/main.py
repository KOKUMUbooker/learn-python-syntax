# import helper # 1st Approach 
from helper import print_msg # 2nd Approach

cur_year = 2025
print("Press q to exit program")
age_val = input("Enter your age : ")


while True:
 if age_val == "q":
  print("Exiting program...")
  break
 elif age_val.isdigit() :
#   helper.print_msg(age_val,cur_year) # 1st Approach
  print_msg(age_val,cur_year) # 2nd Approach
  break
 else:
  print("⚠️ Please provided a number ⚠️")
  age_val = input("Enter your age : ")

