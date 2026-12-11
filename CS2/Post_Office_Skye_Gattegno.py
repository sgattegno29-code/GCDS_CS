########################################################
# Final Name: Post_Office_Skye_Gattegno
#
# Author: Skye Gattegno
#
# Description: 
#
#
#
#



def get_size (length, height, width):
    size = ""
    if length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and width >= 0.007 and width <= 0.016:
        size = "card"
    elif length >= 4.25 and length <= 6 and height >= 6 and height <= 11.5 and width >= 0.007 and width <= 0.015:
        size = "large card"
    elif length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and width >= 0.016 and width <= 0.25:
        size = "evelope"
    elif length >= 6.125 and length <= 24 and height >=11 and height <= 18 and width >= 0.25 and width <= 0.5:
        size = "large envelope"
    elif length + 2 * width + 2 * height > 84:
        size = "package" 
    elif length + 2 * width + 2 * height > 84 and length + 2 * width + 2 * height < 130:
        size = "large package"
    else:
        size = "UNMAILABLE"
    return size

def get_zone(zip_code):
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

def get_distance(distance):
    distance = int(get_zone - get_ending_zone)
    if distance < 0:
        distance = distance * -1
    return distance


def main():
    data =input("Please enter data: ")
    words = data.split(",")
    length = float(words[0])
    height = float(words[1])
    width = float(words[2])
    zip_code = float(words[3])
    end_zip = float(words[4])
    print(get_size(length, height, width))
    print(get_zone(zip_code))
    print(get_ending_zone(end_zip))
    print(get_distance)
main()
