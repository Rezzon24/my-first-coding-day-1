name = input("enter your name: ")
age = input("enter your age: ")
if"." in age:
    print("age must be a whole number")
    exit()
if int(age) >= 110:
    print(" you can not be alive if you are that age")
    exit()
if int(age) <=  17:
    print("you are under 18 and will not be removed")
    exit()
else:
    print("you are old enough to proceed welcome!")

print ("hello" , name , " welcome to your ai journey with python!" )

height = input("now enter your height:")
if int(height) < 150:
    print("you are to short to proceed")
    exit()
else:
    print ("you are tall enough to proceed")

chips = input("do you like chips! (yes/no): ")
if chips.lower() == "no":
    print ("you must like chips to proceed")
    exit()
else: 
    print("nice me too :) now into the last question")

potato = input ("do you love potatoes! (yes/no):")
if potato.lower () == "no":
    print ("you must love potatoes to countinue BYEEEE!")
    exit()
else:
    print (" LESSS GOOO, i also love potatoes and i love all of them but wait now i  have realised potatoes are made of chips. uhm im kinda stupid but whatever lol")    