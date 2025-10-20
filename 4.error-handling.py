cur_year = 2025
age_val = input("Enter your age : ")

# Some Error handling using try-except block
try:
 age = int(age_val) # type casting 
 if age > 0:
  print("You were born in the year : " + str(cur_year - age))
 elif age == 0:
  print("Provide a value greater than 0")
 else:
  print("Enter a postive integer for your age value")
except ValueError:
 print("⚠️⚠️⚠️⚠️ Conversion failed, Please provided a number 💣💣💣💣")