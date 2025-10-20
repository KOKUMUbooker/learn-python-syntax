fruits_set = {"mango","apple","pear","avocado","orange"}
print("Press q to exit")

while True:
    input_val = input("Enter a fruit : ")
    if input_val == "q" :
     print("Exiting program...")
     break
    elif input_val.strip().__len__() > 0 :
      fruits_set.add(input_val.strip())

if len(fruits_set) > 0:
 separator =','
 fruits_set_set =  fruits_set
 print(fruits_set_set)

# Creating sets
# 1) Convert a list to a set eg
#   my_list = ["b","c","d"]
#   my_set = set(my_list)
# 2) Using {} eg 
#   months_set = { "Jan", "Feb", "Mar" }

# - Accessing of items is not possible using an index as is
# the case for lists

# - Items in a set are not ordered

# - To add an item to a set call add method on the set
# eg months_set.add("Apr")

# - To remove an item to a set call remove method on the set
# eg months_set.add("Jan")