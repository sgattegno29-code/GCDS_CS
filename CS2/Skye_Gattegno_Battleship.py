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
    Description:
        Displays user's 5 by 5 battelship board, including ships and spot numbers

    Parameters:
        board (list with 5 columns and 5 rows)

    Returns:
        None
    '''
        for row in range (5):
            print(board[row][0], "|", board[row][1], "|", board[row][2], "|", board[row][3], "|", board[row][4])
            if row < 4:
                print("----------------------")                                #Display 5 by 5 board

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
    for row in range(5):
        for col in range(5):
            if board[row][col] == "H" or board[row][col] == "M":             #H = hit and M = miss
                print(board[row][col], end = " ")                            #print board with hit and miss marks
            else:
                print("-", end = " ")                                        #blank space = end of line
        print()                                                              #print each line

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
    counter = 1
    for row in range(5):
        for col in range(5):
            if counter == spot:                           
                if board[row][col] == "S":
                    return False
                else:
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
    pieces = 0
    while pieces < 5:
        spot = random.randint(1, 25)
        if user_place_ship(board, spot):
            pieces = pieces + 1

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
    counter = 1
    for row in range(5):
        for col in range(5):
            if counter == spot:
                if board[row][col] == "H" or board[row][col] == "M":
                    return "Already guessed"

                elif board[row][col] == "S":
                    board[row][col] = "H"
                    return "Hit"

                else:
                    board[row][col] = "M"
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
    while True:
        spot = random.randint(1, 25)
        counter = 1

        for row in range(5):
            for col in range(5):
                if counter == spot:
                    if board[row][col] != "H" and board[row][col] != "M":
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
    if user_hits == 5:
        return name
    elif computer_hits == 5:
        return "computer"
    else:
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
    if user_turns == 10 and computer_turns == 10:
        if user_hits == computer_hits:
            return True
    return False

def play_again(answer):
    '''
    Description:
        Checks if user would like to play again and either restarts or ends the game based on the user's answer
    
    Parameters:
        answer (user answers yes or no)

    Returns:
        True if user answers "yes", otherwise returns False
    '''
    if answer == "yes":
        return True
    else:
        return False

def main():
    '''
    Description:
        Runs battleship game using all the functions
    
    Parameters:
        None

    Returns:
        None
    '''
    name = input('Enter your name: ').strip()
    #first player enter a name
    while not name:
        #if name does not have characters
        print("Invalid response, name must have characters. Please enter a valid name")
        name = input('Enter your name: ').strip()
        #display message and have user try again
    
    print(f"Hi {name}, welcome to battleship.") 
    print("Each player has 5 ships and 10 guesses. ")
    print("Each ship takes up one spot ")
    print("S is a ship you have placed on your own board")
    print("M means you have alrready guessed that spot and missed")
    print("H means you have already guessed that spot and the ship in that spot has been hit")

    answer = "yes".lower()

    while play_again(answer):

        user_board = [
            [" 1", " 2", " 3", " 4", " 5"],
            [" 6", " 7", " 8", " 9", "10"],
            ["11", "12", "13", "14", "15"],
            ["16", "17", "18", "19", "20"],
            ["21", "22", "23", "24", "25"],
        ]

        computer_board = [
            ["1", "2", "3", "4", "5"],
            ["6", "7", "8", "9", "10"],
            ["11", "12", "13", "14", "15"],
            ["16", "17", "18", "19", "20"],
            ["21", "22", "23", "24", "25"],
        ]

        display_board(user_board)
        print("Please place your 5 ships: ")

        pieces = 0
        while pieces < 5:
            try:
                spot = int(input("Chose a spot to place your piece on your board (1-25): "))

                if spot < 1 or spot > 25:
                    print("Invalid response. Try again: ")

                else:
                    if user_place_ship(user_board, spot):
                        pieces = pieces + 1
                        print("Ship is placed")
                    else:
                        print("Spot already taken. Try again: ")
            except ValueError:
                print("Invalid response. Answer must be a whole number. Try again: ")

        computer_place_pieces(computer_board)
        print("All ships have been place")
        print("Here is your board: ")
        display_board(user_board)

        user_hits = 0
        computer_hits = 0

        user_turns = 0
        computer_turns = 0

        winner = "no winner"

        for turn in range(10):
            print(f"Turn {turn + 1} of 10")
            while True:
                try:
                    shot = int(input("Type the number corresponding to the spot you would like to hit (1-25): "))
                    if shot < 1 or shot > 25:
                        print("Invalid response. Number must be from 1 to 25. Try again: ")
                    else:
                        result = user_shot(computer_board, shot)
                        if result == "Already guessed":
                            print("Already guessed. Try again: ")
                        else:
                            break
                except ValueError:
                    print("Invalid response. Anwer must be a whole number. Try again: ")
            user_turns = user_turns + 1

            if result == "Hit":
                print("You sunk a ship!")
                user_hits = user_hits + 1
            else:
                print("You missed")

            print(f"You have hit {user_hits} ships")

            print("You guesses on your opponent's board: ")
            display_computer_board(computer_board)

            winner = get_winner(user_hits, computer_hits, name)

            if winner != "no winner":
                break

            computer_guess = computer_shot(user_board)
            print(f"The other player guessed {computer_guess}")
            computer_result = user_shot(user_board, computer_guess)
            computer_turns = computer_turns + 1

            if computer_result == "Hit":
                print("One of your ships has been sunk")
                computer_hits = computer_hits + 1

            else:
                print("None of your ships were hit!")

            print(f"You opponent has hit {computer_hits} ships ")
            print("Here is your board: ")
            display_board(user_board)

            winner = get_winner(user_hits, computer_hits, name)
            if winner != "no winner":
                break

        draw = is_draw(user_turns, computer_turns, user_hits, computer_hits)
        if winner == "no winner":
            if draw:
                winner = "tie"
            elif user_hits > computer_hits:
                winner = name
            elif computer_hits > user_hits:
                winner = "computer"
            else:
                winner = "tie"
        
        print("Game over")
        print(f"You hit {user_hits} ships")
        print(f"You opponent hit {computer_hits} ships")
        if winner == name:
            print(f"{name} wins!")
        elif winner == "computer":
            print("You lost")
        else:
            print("It's a tie")

        answer = input(f"{name}, would you like to play again? (yes/no): ").strip().lower()
            #make lowercase and remove any extra spaces
        if play_again(answer):
            print("Starting new game")
        else:
            print("Thanks for playing")
main()
