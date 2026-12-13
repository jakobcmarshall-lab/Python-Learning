import random

#Rolling dice
roll_one = random.randint(1,6) 
roll_two = random.randint(1,6)
print('First dice gave ' + str(roll_one))
print('Second dice gave ' + str(roll_two))

#Asking user how many rolls they want
print('How many rolls do you want?')
rolls_requested = int(input('>'))

#Generating random numbers, printing both and total
roll_match = 0
roll_high = 0
for i in range(rolls_requested):
    roll_one = random.randint(1,6) 
    roll_two = random.randint(1,6)
    print('First dice gave ' + str(roll_one))
    print('Second dice gave ' + str(roll_two))
    roll_total = roll_one + roll_two
    print('Both together gave ' + str(roll_total))
#Count how many times the dice match
    if roll_one == roll_two:
        roll_match = roll_match + 1
#Report total number of doubles
#Report highest single roll total achieved
    if roll_total > roll_high:
        roll_high = roll_total
print('There were ' + str(roll_match) + ' doubles')
print('The highest total was ' + str(roll_high))






