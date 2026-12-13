total = 0
for i in range(5): # Five times:
    print('Give me a number') # Ask the user for a number
    num = int(input('>')) # Turn it into an integer
    total = total + num # Add it to the total
print(total) # Print the total


# Ask player for their move
import random
print('Make your move, (r)ock, (p)aper, (s)cissors!')
player_wins = 0
player_losses = 0
while True:
    player_move = input('>')
    if player_move != 'r' and player_move != 'p' and player_move != 's':
        print('Enter r, p, or s!')
        continue
    move_number = random.randint(1, 3)
    if move_number == 1:
        computer_move = 'r'
    elif move_number == 2:
        computer_move = 'p'
    elif move_number == 3:
        computer_move = 's'
    print('Player move is ' + player_move)
    print('Computer move is ' + computer_move)
    if player_move == computer_move:
        round_result = 'tie'
    elif (player_move == 'r' and computer_move == 's') or (player_move == 's' and computer_move == 'p') or (player_move == 'p' and computer_move == 'r'):
        round_result = 'win'
    elif (player_move == 's' and computer_move == 'r') or (player_move == 'p' and computer_move == 's') or (player_move == 'r' and computer_move == 'p'):
        round_result = 'loss'
    print(round_result)
    if(round_result == 'win'):
        player_wins = player_wins + 1
    elif(round_result == 'loss'):
        player_losses = player_losses + 1
    print('Wins: ' + str(player_wins))
    print('Losses: ' + str(player_losses))
    if player_wins >= 2:
        print('Best of three, you won!')
        break
    elif player_losses >= 2:
        print('Best of three, you lost!')
        break
       
        





