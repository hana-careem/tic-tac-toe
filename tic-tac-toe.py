# tic tac toe

grid = [["_" for _ in range(3)] for _ in range(3)]
name = []

for i in range(3):
    for j in range(3):
        print(grid[i][j], end=" ")
    print()
print()

for i in range(1,3):
    player_name = input(f'Player {i} name: ')
    name.append(player_name)
    
print("The players are", name[0], "and", name[1], ".\n",name[0], "is X.",name[1], "is O.\n")

count = 0
turn = 1
winner = ""

while (True):
    # player 1
    print(f"{name[0]}'s turn")
    while count < turn:
        player1_row = int(input("Which row (1-3): "))
        player1_col = int(input("Which column (1-3): "))
        if player1_row < 1 or player1_row > 3 or player1_col < 1 or player1_col > 3:
            print("Invalid: out of bounds.")
        else:
            if grid[player1_row - 1][player1_col - 1] != "_":
                print("Please choose an empty space.")
            else:
                grid[player1_row - 1][player1_col - 1] = "X"
                count += 1
        
    print() # displaying the updated grid
    for i in range(3):
        for j in range(3):
            print(grid[i][j], end=" ")
        print()
    
    # checks horizontally
    if grid[player1_row - 1][0] == "X" and grid[player1_row - 1][1] == "X" and grid[player1_row - 1][2] == "X":
        winner = name[0]
        print(f'The winner is {winner}! Congratulations!!')
        break
    else:	 # checks vertically
        if grid[0][player1_col - 1] == "X" and grid[1][player1_col - 1] == "X" and grid[2][player1_col - 1] == "X":	
            winner = name[0]
            print(f'The winner is {winner}! Congratulations!!')
            break
        else:	# checking diagonally
            if grid[0][0] == "X" and grid[1][1] == "X" and grid[2][2] == "X":
                winner = name[0]
                print(f'The winner is {winner}! Congratulations!!')
                break
            else:
                if grid[0][2] == "X" and grid[1][1] == "X" and grid[2][0] == "X":
                    winner = name[0]
                    print(f'The winner is {winner}! Congratulations!!')
                    break
    
    turn+=1
    
    print()
    if turn == 10 and winner == "":
        print("It's a draw.")
        break

    print()

    # player 2
    print(f"{name[1]}'s turn")
    while count < turn:
        player2_row = int(input("Which row (1-3): "))
        player2_col = int(input("Which column (1-3): "))
        if player2_row < 1 or player2_row > 3 or player2_col < 1 or player2_col > 3:
            print("Invalid: out of bounds.")
        else:
            if grid[player2_row - 1][player2_col - 1] != "_":
                print("Please choose an empty space.")
            else:
                grid[player2_row - 1][player2_col - 1] = "O"
                count += 1
            
    print()		# displaying the updated grid
    for i in range(3):
        for j in range(3):
            print(grid[i][j], end=" ")
        print()
            
    if grid[player2_row - 1][0] == "O" and grid[player2_row - 1][1] == "O" and grid[player2_row - 1][2] == "O":
        winner = name[1]
        print(f'The winner is {winner}! Congratulations!!')
        break
    else:	
        if grid[0][player2_col - 1] == "O" and grid[1][player2_col - 1] == "O" and grid[2][player2_col - 1] == "O":
            winner = name[1]
            print(f'The winner is {winner}! Congratulations!!')
            break
        else:
            if grid[0][0] == "O" and grid[1][1] == "O" and grid[2][2] == "O":
                winner = name[1]
                print(f'The winner is {winner}! Congratulations!!')
                break
            else:
                if grid[0][2] == "O" and grid[1][1] == "O" and grid[2][0] == "O":
                    winner = name[1]
                    print(f'The winner is {winner}! Congratulations!!')
                    break
        
    turn += 1
    
    print()
    if turn == 10 and winner == "":
        print("It's a draw.")
        break
        
    print()