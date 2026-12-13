# Set password
password = 'Biddulph'

# Ask password
print('What is the password?')
given_password = input('>')

#See if password correct and provide response
if password == given_password:
     print('Access granted')
else:
     print('Wrong password')

# Ask for mark
print('What mark did you get?')
mark = input('>')

# Assign grade
mark = int(mark)
if mark >= 70:
     print('You got a First.')
elif mark >= 60:
     print ('You got a 2:1.')
elif mark >= 50:
     print ('You got a 2:2.')
elif mark >= 40:
     print ('You got a Third.')
else:
     print ('You failed.')