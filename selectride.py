print('Select your ride:')
print('1. Bike')
print('2. Car')

choice = int(input('Enter your choice: '))
if (choice == 1):
    print('What type of Bike?')
    print("1. Scooty\n")
    print('2. Scooter\n')
    choice2 = int(input('Enter your choice: '))
    if (choice2 == 1):
        print('You have selected Scooty')
    else:
        print('You have selected Scooter')
elif (choice == 2):
    print('What type of Car?')
    print("1. Sedan\n")
    print('2. SUV\n')
    choice3 = int(input('Enter your choice: '))
    if (choice3 == 1):
        print('You have selected Sedan')
    else:
        print('You have selected SUV')
else:
    print('Invalid choice')

