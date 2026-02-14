print("Select your ride: ")
print("1. Bike")
print("2. Car")

choice = int(input("ENter your choice: "))

if (choice == 1):
    print("What type of bike?")
    print("1.Scooty\n")
    print("2.Scooter\n")
    print("3.Electric Scooter\n")
    print("4.Biceycle\n")
    print("5.MOtorbike\n")

    choice2 = int(input("ENter your second choice: "))
    if choice2 == 1:
        print("You chose Scooty")
    elif choice2 == 2:
        print("You chose Scooter")
    elif choice2 == 3:
        print("You chose Electric Scooter")
    elif choice2 == 4:
        print("You chose Bicycle")
    elif choice2 == 5:
        print("You chose Motoribike")
    else:
        print("Select 1-5")

elif (choice == 2):
    print("What type of car?")
    print("1.Sedan\n")
    print("2.XUV\n")
    print("3.BMW\n")
    print("4.Lamborghini\n")
    print("5.Ferrari\n")

    choice3 = int(input("Entery your second choice: "))
    if choice3 == 1:
        print("You chose Sedan")
    elif choice3 == 2:
        print("You chose XUV")
    elif choice3 == 3:
        print("You chose BMW")
    elif choice3 == 4:
        print("You chose Lamborghini")
    elif choice3 == 5:
        print("You chose Ferrari")
    else:
        print("Select 1-5")
else:
    print("Wrong Choice!")