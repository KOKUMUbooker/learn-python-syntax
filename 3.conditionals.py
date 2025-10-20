cur_year = 2025
age_val = input("Enter your age : ")

# Simple Error handling to ensure entered input is a valid number
if(age_val.isdigit()):
 age = int(age_val) # type casting 
 if age > 0:
  print("You were born in the year : " + str(cur_year - age))
 elif age == 0:
  print("Provide a value greater than 0")
 else:
  print("Enter a postive integer for your age value")
else:  
  print("⚠️⚠️⚠️⚠️ Please provided a number for your age value 💣💣💣💣")