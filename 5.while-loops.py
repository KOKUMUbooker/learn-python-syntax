cur_year = 2025
print("Press q to exit program")
age_val = input("Enter your age : ")

def print_msg(input_val):
 # Some Error handling using try-except block
 try:
  age = int(input_val) # type casting 
  if age > 0:
   print("🎄🎄🎄 You were born in the year : " + str(cur_year - age))
  elif age == 0:
   print("Provide a value greater than 0")
  else:
   print("Enter a postive integer for your age value")
 except ValueError:
  print("⚠️⚠️⚠️ Conversion failed, Please provided a number 💣💣💣")

while True:
 if age_val == "q":
  print("Exiting program...")
  break
 elif age_val.isdigit() :
  print_msg(age_val)
  break
 else:
  print("⚠️ Please provided a number ⚠️")
  age_val = input("Enter your age : ")


