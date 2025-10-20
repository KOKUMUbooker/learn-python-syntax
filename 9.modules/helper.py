# logging is a built-in python module
import logging

logger = logging.getLogger()

def print_msg(input_val,cur_year):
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
  logger.error("An error occured in the program")
  print("⚠️⚠️⚠️ Conversion failed, Please provided a number 💣💣💣")
