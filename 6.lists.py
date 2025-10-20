fruits = ["mango","apple","pear","avocado","orange"]
your_fruits = []
print("Press q to exit")

while True:
    input_val = input("Enter a fruit : ")
    if input_val == "q" :
     print("Exiting program...")
     break
    elif input_val.strip().__len__() > 0 :
      your_fruits.append(input_val.strip())

if len(your_fruits) > 0:
 separator =','
 print("Existing fruits : [" + separator.join(fruits),"]")
 print("Your fruits : ")
 for fruit in fruits: 
    print(fruit)