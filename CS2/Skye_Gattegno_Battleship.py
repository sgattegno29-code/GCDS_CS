#############################################################
# Final Name: Battleship_Skye_Gattegno                      #
#                                                           #
# Author: Skye Gattegno                                     #
#                                                           #
# Description: The user places 5 ships and is unaware of    #
# the spot of their oppoenent's ships. The user then had 10 #
# guesses to hit their opponent's ship and whoever hits the #
# most ships wins                                           #
#                                                           #
# Challenges: play again                                    #
#                                                           #
# Bugs: none                                                #
#############################################################

import random

def display_board(board):
        '''
    Di=escription:
        Displays user's 5 by 5 battelship board, including ships and spot numbers

    Parameters:
        board (list with 5 columns and 5 rows)

    Returns:
        None
    '''
        for row in range (5):                                                      #goes through 5 rows on board user_board
            print(board[row][0], "|", board[row][1], "|", board[row][2], "|", board[row][3], "|", board[row][4])
            if row < 4:                                                            #checks all rows have been printed
                print("----------------------")

def display_computer_board(board):
    '''
    Description:
        Prints computer's board without numbers or the computer's ship placements (spaces shown as "-")
        When the user tries to hit a spot on the computer's board it prints "M" for miss or "H" for hit
    
    Parameters:
        board (list with 5 columns and 5 rows)

    Returns:
        None      
    '''
    for row in range(5):                                                                #goes through each row on computer_board
        for col in range(5):                                                            #goes through each column in current row on computer_board
            if board[row][col] == "H" or board[row][col] == "M":                        #checks if spot has already been guessed
                print(board[row][col], end = " ")                                       #print board with hit and miss marks (H = hit and M = miss)
            else:
                print("-", end = " ")                                                   #print a dash in spots on computer_board and move to next line at blank space
        print()

def user_place_ship(board, spot):
    '''
    Description:
        User places their ships on their board (S = ship)
        The spot must be an empty space between 1 and 25

    Parameters:
        board (list with 5 columns and 5 rows)
        spot (Number on user's board (int))

    Returns:
        False if spot already has a ship in it, otherwise it returns True
    '''
    counter = 1                                                                        #count starts at 1 and checks spaces on board
    for row in range(5):                                                               #goes through each row on user_board
        for col in range(5):                                                           #goes through each column in current row on user_board
            if counter == spot:                                                        #checks if spot matches user's number
                if board[row][col] == "S":                                             #checks if a ship is already placed in the user's selected spot
                    return False                                                       #space already taken
                else:                                                                  #otherwise places ship in selected spot
                    board[row][col] = "S"
                    return True

            counter = counter + 1                                                     

def computer_place_pieces(board):
    '''
    Description:
        Randomly places 5 ships on computer's board
        Must place 5 ships each in different spots

    Parameters:
        board (list with 5 columns and 5 rows)

    Returns:
        None
    '''
    pieces = 0                                                                        #keeps track of number of ships placed     
    while pieces < 5:                                                                 #repeats process until 5 ships are placed
        spot = random.randint(1, 25)                                                  #chooses random number between 1 and 25 
        if user_place_ship(board, spot):                                              #places ship in randomly chosen spot
            pieces = pieces + 1                                                       #adds 1 to pieces if ship is placed

def user_shot(board, spot):
    '''
    Description:
        Takes user's shot and checks if it hit a ship (S), or missed
        If user hits "S" it becomes "H" for hit and if it hits nothing it becomes "M" for miss

    Parameters:
        board (list with 5 columns and 5 rows)
        spot (Number ouser guesses on computer's board (int))

    Returns:
        "Already guessed" if user enters same spot again
        "Hit" if user hits a ship
        "Miss" if user does not hit a ship
    '''
    counter = 1                                                                #count starts at 1 and checks spaces on board
    for row in range(5):                                                       #goes through each row
        for col in range(5):                                                   #goes through each column in the current row
            if counter == spot:                                                #checks if the space matches the shot number
                if board[row][col] == "H" or board[row][col] == "M":           #checks if space was already guessed
                    return "Already guessed"

                elif board[row][col] == "S":                                   #checks if spaces contains a ship
                    board[row][col] = "H"
                    return "Hit"

                else:
                    board[row][col] = "M"                                      #otherwise the space is empty, so it is a miss
                    return "Miss"

            counter = counter + 1


def computer_shot(board):
    '''
    Description:
        Randomly chooses an available spot to shoot at on user's board

    Parameters:
        board (list with 5 columns and 5 rows)

    Returns:
        None
    '''
    while True:                                                                 #keeps going until a spot not already guessed is found
        spot = random.randint(1, 25)                                            #chooses random number from from 1 through 25
        counter = 1                                                             #count starts at 1 and checks spaces on board
        for row in range(5):                                                    #goes through each row
            for col in range(5):                                                #goes through each column in current row
                if counter == spot:                                             #checks if space matches computer's spot number
                    if board[row][col] != "H" and board[row][col] != "M":       #checks if the space was already guessed
                        return spot
                    
                counter = counter + 1

def get_winner(user_hits, computer_hits, name):
    '''
    Description:
        Checks if the user or computer has hit 5 ships

    Parameters:
        user_hits (Number of the computer's ships the user has hit (int))
        computer_hits (Number of user's ships the computer has hit (int))
        name (User's inputed name)
        
    Returns:
        returns user's name if user won
        returns "computer" if computer won
        returns "no winner" if its a draw
    '''
    if user_hits == 5:                              #checks if user has hit all 5 of computer's ships
        return name                                 #returns user as winner
    elif computer_hits == 5:                        #checks if computer has hit all 5 of user's ships
        return "computer"                           #returns computer as winner
    else:                                           #otherwise game continues and no winner is found yet
        return "no winner"

def is_draw(user_turns, computer_turns, user_hits, computer_hits):
    '''
    Description:
        Checks for a tie by checking if user_hits are equal to computer_hits once they have both had 10 turns

    Parameters:
        user_turns (Number of turns user has taken (int))
        computer_turns (Number of turns computer has taken (int))
        user_hits (Number of the computer's ships the user has hit (int))
        computer_hits (Number of user's ships the computer has hit (int))

    Returns:
        True if it is a tie, otherwise returns False
    '''
    if user_turns == 10 and computer_turns == 10:                   #checks if user and computer have each taken 10 turns
        if user_hits == computer_hits:                              #checks if user and computer have same number of ships hit
            return True                                             #tie
    return False                                                    #not a tie

def play_again(answer):
    '''
    Description:
        Checks if user would like to play again and either restarts or ends the game based on the user's answer
    
    Parameters:
        answer (user answers yes or no)

    Returns:
        True if user answers "yes", otherwise returns False
    '''
    if answer == "yes":                                     #checks if user's answer is "yes"
        return True                                         #starts a new game of battleship
    else:
        return False                                        #otherwise ends the game

def main():
    '''
    Description:
        Runs battleship game using all the functions
    
    Parameters:
        None

    Returns:
        None
    '''
    
    name = input('Enter your name: ').strip()            #asks user to enter name
    while not name:           #if user does not enter a name
        print("Invalid response, name must have characters. Please enter a valid name")
        name = input('Enter your name: ').strip()        #asks user for name again
    
    print(f"Hi {name}, welcome to battleship.")  #display instructions
    print("Each player has 5 ships and 10 guesses. ")
    print("Each ship takes up one spot ")
    print("S is a ship you have placed on your own board")
    print("M means you have alrready guessed that spot and missed")
    print("H means you have already guessed that spot and the ship in that spot has been hit")

    answer = "yes".lower()      #sets answer to yes

    while play_again(answer):            #while user wants to play/play again

        user_board = [          #creates user's 5 by 5 board
            [" 1", " 2", " 3", " 4", " 5"],
            [" 6", " 7", " 8", " 9", "10"],
            ["11", "12", "13", "14", "15"],
            ["16", "17", "18", "19", "20"],
            ["21", "22", "23", "24", "25"],
        ]

        computer_board = [      #creates computer's 5 by 5 board
            ["1", "2", "3", "4", "5"],
            ["6", "7", "8", "9", "10"],
            ["11", "12", "13", "14", "15"],
            ["16", "17", "18", "19", "20"],
            ["21", "22", "23", "24", "25"],
        ]

        display_board(user_board)                    #shows user's numbered board
        print("Please place your 5 ships: ")         #asks user to place 5 ships by selecting numbered spots on user_board

        pieces = 0          #0 ships placed
        while pieces < 5:     #repeats until 5 ships are placed
            try:
                spot = int(input("Chose a spot to place your piece on your board (1-25): "))       #user selects spot to place ships

                if spot < 1 or spot > 25:           
                    print("Invalid response. Try again: ")       #if spot number user types is greater than 25 or less than 1 it is an invalid response

                else:                   #if number is between 1 and 25
                    if user_place_ship(user_board, spot):           #adds ship to selected space
                        pieces = pieces + 1
                        print("Ship is placed")
                    else:            #if selected space already has a ship
                        print("Spot already taken. Try again: ")
            except ValueError:                #if user does not enter a whole integer
                print("Invalid response. Answer must be a whole number. Try again: ")

        computer_place_pieces(computer_board)      #randomly places computer's 5 ships
        print("All ships have been place")       
        print("Here is your board: ")
        display_board(user_board)                  #displays user_board with ships placed


    #user_hits, computer_hits, user_turns, and computer_turns all start at 0
        user_hits = 0
        computer_hits = 0

        user_turns = 0
        computer_turns = 0

        winner = "no winner"         #no winner at beginning of the game

        for turn in range(10):           #10 turns
            print(f"Turn {turn + 1} of 10")        #displays turn number out of 10 turns
            while True:            
                try:
                    shot = int(input("Type the number corresponding to the spot you would like to hit (1-25): "))          #gets user's shot that is a number between 1 and 25
                    if shot < 1 or shot > 25:                                   #if shot is greater than 25 or less than 1 it is an invalid response
                        print("Invalid response. Number must be from 1 to 25. Try again: ")
                    else:        #if user's shot is between 1 through 25
                        result = user_shot(computer_board, shot)         #checks if spot choosen by user is a hit, miss, or already guessed
                        if result == "Already guessed":             #if user already guessed their choosen spot
                            print("Already guessed. Try again: ")
                        else:
                            break         #ends loop when valid shot is entered
                except ValueError:         #if user does not enter a whole integer
                    print("Invalid response. Anwer must be a whole number. Try again: ")
            user_turns = user_turns + 1          #add 1 to user's turn count

            if result == "Hit":                #if user's shot hits a ship
                print("You sunk a ship!")        #tell user they hit a ship
                user_hits = user_hits + 1           #add 1 to user's hit count
            else:                                #otherwise tell user they missed
                print("You missed")

            print(f"You have hit {user_hits} ships")    #displays total number of ships the user has hit

            print("You guesses on your opponent's board: ")         #displays hits and misses
            display_computer_board(computer_board)

            winner = get_winner(user_hits, computer_hits, name)      #checks if user or computer has won yet

            if winner != "no winner":                       #if there is a winner end the loop
                break

            computer_guess = computer_shot(user_board)                    #gets computer's randomized shot
            print(f"The other player guessed {computer_guess}")           #display computer's guess
            computer_result = user_shot(user_board, computer_guess)       #checks if computer hits a ship or misses
            computer_turns = computer_turns + 1                           #adds 1 to computer's turn count

            if computer_result == "Hit":                                  #if computer hits one of the user's ships
                print("One of your ships has been sunk")                  #tell user their ship was hit
                computer_hits = computer_hits + 1                         #add 1 to computer's hit count

            else:
                print("None of your ships were hit!")

            print(f"You opponent has hit {computer_hits} ships ")       #displays total number of computer's hits
            print("Here is your board: ")
            display_board(user_board) 

            winner = get_winner(user_hits, computer_hits, name)      #checks if user or computer has wone
            if winner != "no winner":            #if the user or computer has won end the loop
                break

        draw = is_draw(user_turns, computer_turns, user_hits, computer_hits)         #checks if game ended in a tie
        if winner == "no winner":                            #if neither player has hit all 5 of the other player's ships
            if draw:                #if both players have the same number of hits
                winner = "tie"
            elif user_hits > computer_hits:     #if user has more hits than computer, user wins
                winner = name
            elif computer_hits > user_hits:     #if computer has more hits than user, computer wins
                winner = "computer"
            else:
                winner = "tie"          #otherwise the game is a tie
        
        print("Game over")      #tells user game is over
        print(f"You hit {user_hits} ships")                     #tells user how many of the computer's ships they hit
        print(f"You opponent hit {computer_hits} ships")         #tells user how many ships the computer hit
        if winner == name:      #if the user won, display message
            print(f"{name} wins!")
        elif winner == "computer":     #if computer won, display message
            print("You lost")
        else:                   #otherwise, it's a tie
            print("It's a tie")

        answer = input(f"{name}, would you like to play again? (yes/no): ").strip().lower()            #asks if user would like to play again
        if play_again(answer):               #if user enters yes start new game
            print("Starting new game")
        else:                   #if user does not say yes thank the user for playing
            print("Thanks for playing")
main()
