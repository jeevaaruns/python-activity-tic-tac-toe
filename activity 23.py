'''board=[' ' for _ in range(9)]

def displayboard():
    print()
    print(board[0],'|',board[1],'|',board[2])
    print('---+-+---')
    print(board[3],'|',board[4],'|',board[5])
    print('---+-+---')
    print(board[6],'|',board[7],'|',board[8])
    print('---+-+---')
    print()


def check_winner(player):
    win_conditions=[[0,1,2],[3,4,5],[6,7,8],
     [0,3,6],[1,4,7],[2,5,8],
     [0,4,8],[2,4,6]

    ]
    for condition in win_conditions:
        if board[condition[0]]==board[condition[1]]==board[condition[2]]==player:
            return True
    return False

current_player='X'

for turn in range(9):
    displayboard()
    move=int(input(f'player {current_player} ,enter position 1-9 : '))-1
    if board[move]==' ':
        board[move]=current_player
    else:
        print('position already taken ....try again')
        continue
    if check_winner(current_player):
        displayboard()
        print(f'{current_player} wins the game')
        break
    
    current_player='O' if current_player=='X' else 'X'

else:
    displayboard()
    print('it is a draw')'''



import random
computer=random.randint(1,50)
userguess=int(input('enter a number : '))
if computer==userguess:
    print('you win')
else:
    print('you lose')
    print(f'computer guess is {computer}')
    print(f'your guess is {userguess}')
    


    
    
