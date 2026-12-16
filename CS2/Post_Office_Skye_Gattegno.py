##############################################################
# Final Name: Post_Office_Skye_Gattegno                      #
#                                                            #
# Author: Skye Gattegno                                      #
#                                                            #
# Log: Initial Release 1.0                                   #
#                                                            #
# Description: take length, height, and width of package     #
# and starting zip code and ending zip code for delivery.    #
# From this information determine price                      #
#                                                            #
# Bugs: None                                                 #
#                                                            #
# Source: https://www.geeksforgeeks.org/python/how-to-       #
# format-numbers-as-currency-strings-in-python/              #                                   
##############################################################
#import locale

def get_size (length, height, width):

    '''
    DESCRIPTION:
        Gets size of package my taking length, height, and width from user
    
    PARAMETERS:
        length, height, width
    
    RETURNS:
        size of package
    '''
    size = ""
    #DETERMINES MAIL TYPE
    if length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and width >= 0.007 and width <= 0.016:
        size = "card"
    elif length >= 4.25 and length <= 6 and height >= 6 and height <= 11.5 and width >= 0.007 and width <= 0.015:
        size = "large card"
    elif length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and width >= 0.016 and width <= 0.25:
        size = "evelope"
    elif length >= 6.125 and length <= 24 and height >=11 and height <= 18 and width >= 0.25 and width <= 0.5:
        size = "large envelope"
    elif length + 2 * width + 2 * height <= 84:
    #if size exceeds large envelope and the length, width, and height is less than or equal to 84 inches: size is package
        size = "package" 
    elif length + 2 * width + 2 * height > 84 and length + 2 * width + 2 * height <= 130:
    #if length, height, and width exceeds 84 inches, but is less than or equal to 130 inches: size is large package
        size = "large package"
    else:
    #else is unmailable
        size = "UNMAILABLE"
    return size

def get_zone(zip_code):

    '''
    DESCRIPTION:
        Gets user's starting zip code to determine the starting zone
    
    PARAMETERS:
        zip_code (user's starting zip code)

    RETURNS:
        zone
    '''
    zip_code = int(zip_code)

    if zip_code >= 1 and zip_code <= 6999:
        zone = 1
    elif zip_code >= 7000 and zip_code <= 19999:
        zone = 2
    elif zip_code >= 20000 and zip_code <= 35999:
        zone = 3
    elif zip_code >= 36000 and zip_code <= 62999:
        zone = 4
    elif zip_code >= 63000 and zip_code <= 84999:
        zone = 5
    elif zip_code >= 85000 and zip_code <= 99999:
        zone = 6
    else:
        zone = 0
    return zone

def get_ending_zone(end_zip):

    '''
    DESCRIPTION:
        Gets the zip code of where the user would like to deliver the mail to determine ending zone

    PARAMETERS:
        end_zip (zip code the mail is being delivered to)

    RETURNS:
        end_zone
    '''
    end_zip = int(end_zip)

    if end_zip >= 1 and end_zip <= 6999:
        end_zone = 1
    elif end_zip >= 7000 and end_zip <= 19999:
        end_zone = 2
    elif end_zip >= 20000 and end_zip <= 35999:
        end_zone = 3
    elif end_zip >= 36000 and end_zip <= 62999:
        end_zone = 4
    elif end_zip >= 63000 and end_zip <= 84999:
        end_zone = 5
    elif end_zip >= 85000 and end_zip <= 99999:
        end_zone = 6
    else:
        end_zone = 0
    return end_zone

def get_distance(start_zone, end_zone):
    '''
    DESCRIPTION:
        subtracts end zone from start zone to find the zone distance
    
    PARAMETERS:
        start_zone, end_zone

    RETURNS:
        distance
    '''
    distance = start_zone - end_zone
    #total distance is starting zip code minus ending zip code
    if distance < 0:
    #if distance is a negative multiply by -1 to make it positive
        distance = distance * -1
    return distance

def get_price(size, distance):
    '''
    DESCRIPTION:
        Takes the size and distance to calculate the price

    PARAMETERS:
        size, distance

    RETURNS:
        price
    '''
    if size == "card":
        price = 0.20 + 0.03 * distance
    elif size == "large card":
        price = 0.37 + 0.03 * distance
    elif size == "envelope":
        price = 0.37 + 0.04 * distance
    elif size == "large envelope":
        price = 0.60 + 0.05 * distance
    elif size == "package":
        price = 2.95 + 0.25 * distance
    elif size == "large package":
        price = 3.95 + 0.35 * distance
    else:
        price = "UNMAILABLE"
    return price

def main():
    turns = 1
    #turns starts at 1
    while turns <= 4:
        #while turns is less than or equal to 4
        data = input("Please enter data: ")
        #ask user to enter data
        words = data.split(",")
        #words in data is seperated by a comma

        length = float(words[0])
        height = float(words[1])
        width = float(words[2])
        zip_code = float(words[3])
        end_zip = float(words[4])

        size = get_size(length, height, width)
        #get size
        start_zone = get_zone(zip_code)
        #get starting zone
        end_zone = get_ending_zone(end_zip)
        #get ending zone
        distance = get_distance(start_zone, end_zone)
        #get distance
        price = get_price(size, distance)
        #get price
        #print(f"{price:.2f}".lstrip("0"))
        print (price)
        turns = turns + 1
        #add one to turns
main()
