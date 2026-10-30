import random

############################################################
# Program Name: Tic Tac Toe                                #
# Author: Skye Gattegno                                    #
# Description: This is a two player game of tic tac toe    #
# Both players guess a number and he closest to the        #
# randomly generated number gets to go first               #
# Challenges: function to decide who goes first            #
# and a play again function                                #
# Bugs: N/A                                                #
############################################################

def display_board(board):
    '''
    Discription:
        Display Tic Tac Toe board

    Parameters:
        board (3 columns, 3 rows)

    Returns:
        board prints in main functions as a 3 by 3 with 9 total spots
    '''
    for row in range (3):
        #repeat 3 times to display each row
        print(board[row][0], "|", board[row][1], "|", board[row][2])
        if row < 2:
             #check to make sure it only prints line under the first two rows
             print("-----------")
             #prints line between rows

def go_first():
            '''
            Description:
                Generates a random number between 1 and 10 and the pkayer that guesses closest to that number goes first (if they both guess the same number or distance is equal, first player is randomly generated)
            
            Returns:
                Random number and player who gets to go first (player 1 or player 2)
            '''
            number = random.randint(1, 10)
            #generate a number between 1 and 10
            while True:
                try:
                    player1 = int(input("Player 1, type a number between 1 and 10 (closest to computer's random number goes first): "))
                    #ask player 1 to pick a number between 1 and 10
                    if player1 >= 1 and player1 <= 10:
                        #check if number is between 1 and 10
                        break
                    #stops if number is invalid
                    else:
                        print("Invalid Response. Please choose a number between 1 and 10")
                except ValueError:
                    #if input is not a valid whole number
                    print("Invalid Response. Please enter a whole number. ")
            
            while True:
                try:
                    player2 = int(input("Player 2, type a number between 1 and 10 (closest to computer's random number goes first): "))
                    #ask player 2 to pick a number between 1 and 10
                    if player2 >= 1 and player2 <= 10:
                        #check if number is between 1 and 10
                          break
                    else:
                          print("Invalid Response. Please choose a number between 1 and 10")
                except ValueError:
                      #if input is not a valid whole number
                      print("Invalid Response. Please enter a whole number. ")
            dif1 = player1 - number
            #find difference betwen player 1's number, player 2's number, and the random number
            if dif1 < 0:
                  dif1 = dif1 * -1
                  #if the difference is negative make it a positive difference
            dif2 = player2 - number
            if dif2 < 0:
                  #if the difference is negative make it a positive difference
                  dif2 = dif2 * -1
            if dif1 < dif2:
                return number, "Player 1"
            elif dif2 < dif1:
                return number, "Player 2"
            #check for each player who is closest to random number
            else:
                  return number, random.choice(["Player 1", "Player 2"])

def get_player_move(board, move):
            '''
            Description:
                Checks if space selected by user is a valid and open space

            Parameters:
                board (3 rows, 3 columns, 9 total spaces)
                move (number between 1 and 9 selected by player)

            Returns:
                User (player1 or player2) mark (x or o) on the spot user selected
            '''
    # Ensure the move is just a single valid board string character
    #checks and sets spot
            if move < 1 or move > 9:
                return 0  
            if move == 1: 
                row, col = 0, 0
            elif move == 2: 
                row, col = 0, 1
            elif move == 3: 
                row, col = 0, 2
            elif move == 4: 
                row, col = 1, 0
            elif move == 5: 
                row, col = 1, 1
            elif move == 6: 
                row, col = 1, 2
            elif move == 7: 
                row, col = 2, 0
            elif move == 8: 
                row, col = 2, 1
            elif move == 9: 
                row, col = 2, 2 
            if board[row][col] == "x" or board[row][col] == "o":
                 return 0
            else:
                 return move
                    
def check_winner(board):
    '''
    Description
        Check if a player has won

    Parameters:
        board (to declare winner there must be 3 marks in a row on the board)

    Returns:
        Winner (name 1 or name 2)
    '''

    for row in board:
          #check every row of board
          if row[0] == row[1] == row[2] and row[0] in ["x", "o"]:
                #check row for 3 of the same
                return row[0]
    for col in range (3):
          #check every column of board
          if board[0][col] == board[1][col] == board[2][col] and board[0][col] in ["x", "o"]:
                #check column for 3 of the same
                return board[0][col]

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] in ["x", "o"]:
          #check diagonal for 3 of the same
          return board[0][0]
    if board[0][2] == board [1][1] == board [2][0] and board[0][2] in ["x", "o"]:
          #check other diagnal for 3 of the same
          return board[0][2]
    return "No winner"

def is_draw(board):
     '''
     Decription:
        Checks in game is a tie

    Parameters:
        board (if every space on board is filled but there is no 3 marks in a row)

    Returns:
        Says if the game is a tie
     '''
     for row in range(3):
          #checks every row
          for col in range(3):
               #checks every column
               if board[row][col] != "x" and board[row][col] != "o":
                    #checks if spot does not contain either player's mark
                    return False
               #not all spots full
     return True
    #all spots are full

def play_again(answer1, answer2):
     '''
     Description:
        Give both users the option to play again and if they both agree then the game with reset

    Parameters:
        answer1 (first user's answer to question (yes or no))
        answer2 (seconf user's answer to question (yes or no))

    Returns:
        Resets game if both players agree to play again and if not it ends the game
        '''
     if answer1 == "yes" and answer2 == "yes":
          return True
     else:
          return False
def main():
    '''
    Description:
        Print all functions
    Prints:
        board, name1, name2, player mark on board, winner, draw, play again
    '''
    while True:
        name1 = input('Player 1 enter your name: ').strip()
        #first player enter a name
        if not name1:
            #if name does not have characters
            print("Invalid response, name must have characters. Please enter a valid name")
            #display message and have user try again
        else:
            print(f'Hi {name1}, you are player 1 and will be x')          
            break
        #got name 1
    while True:
        name2 = input('Player 2 enter your name: ').strip()
        #second player enter a name
        if not name2:
            #if name does not have characters
            print("Invalid response, name must have characters. Please enter a valid name")
            #display messgae and have user try again
        else:
            print(f'Hi {name2}, you are player 2 and will be o')
            break
        #got name 2

    print(f'The matchup is Player 1: {name1} x vs Player 2: {name2} o')
    #display matchup
    while True:

        board = [
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"]
            ]
        
        display_board(board)
        number, first_player = go_first()
        #get random number to decide who goes first
        print("The number was: ", number)
        #show computer's randomly generated number
        print(first_player, "goes first")
        #player who guessed closest to that number is first player

        if first_player == "Player 1":
            #if the first player is player1 its mark is X
            player = "x"
            player_name = name1
        else:
            #if the first player is player2 its mark is o
            player = "o"
            player_name = name2
        turn = 0
        #turns in game starts at 0
        while turn < 9:
            #while board is not full
            print(f'It is {player_name} turn')

            while True:
                    try:
                        move = int(input("Type the number that corresponds to the spot you would like to take (1-9): "))
                        #user enters an integers cooresponding to spot on the board they would like to take
                        move = get_player_move(board, move)
                        if move == 0:
                                print("Invalid response, try again. ")
                        else:
                                break
                    except ValueError:
                        #if user does not enter a whole number
                        print("Invalid response, try again. ")
            if move == 1: 
                board[0][0] = player
            elif move == 2: 
                board[0][1] = player
            elif move == 3: 
                board[0][2] = player
            elif move == 4:
                board[1][0] = player
            elif move == 5:
                board[1][1] = player
            elif move == 6:
                board[1][2] = player
            elif move == 7: 
                board[2][0] = player
            elif move == 8: 
                board[2][1] = player
            elif move == 9: 
                board[2][2] = player

            display_board(board)
            #print board with player mark
                    
            result = check_winner(board)
            
            if result == "x":
                #if winner is x
                print(f'{name1} wins!')
                break   
            elif result == "o":
                #if winner is o
                print(f'{name2} wins!')
                break

            if is_draw(board):
                    print("its a tie")
                    break
                
            turn = turn + 1
            
            if player == "x":
                player = "o"
                #if player who just went is x, then it is o's turn
                player_name = name2
            else:
                player = "x"
                player_name = name1
        answer1 = input(f"{name1}, would you like to play again? (yes/no(type anything other than 'yes' and hit return for no)): ")
        answer2 = input(f"{name2}, would you like to play again? (yes/no(type anything other than 'yes' and hit return for no)): ")

        answer1 = answer1.lower().strip()
        answer2 = answer2.lower().strip()
            #make lowercase and remove any extra spaces

        if play_again(answer1, answer2):
            #if both players say they would like to play again
            print("Starting new game")
        else:
            #if neither of only one of players say they would like to play again
            print("Thanks for playing")
            break
main()
