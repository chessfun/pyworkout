### Hexadecimal output


"""For this exercise, you need to write a function (hex_output) that asks the
user for a hex number, and prints the decimal equivalent. That is, if the user
enters 50, you’ll assume that it’s a hex number (equal to 0x50) and will print
the value 80 to the screen. And no, you shouldn’t convert the number all at
once using the int function, although it’s permissible to use int one digit at a
time."""


def hex_2dec(hexnum): # hexmnum is a string object, e.g. '0xAABBCCDD'
    decnum = 0

    for power, digit in enumerate(reversed(hexnum[2:])): #1
        decnum += int(digit, 16) * (16 ** power) #2

    return decnum


def another_hex_2dec(hexnum):
    ## NOTE! The hexnum must bee a str and begin with prefix '0x'.
    ## Otherwise it can raise exception or calculate wrong result

    """Reimplement the solution for this exercise such that it doesn’t use the
    int function at all, but rather uses the built-in ord and chr functions to
    identify the character. This implementation should be more robust,
    ignoring characters that aren’t legal for the entered number base."""

    assoc = {
        'a' : 10,
        'b' : 11,
        'c' : 12,
        'd' : 13,
        'e' : 14,
        'f' : 15
    }
    decnum = power = 0

    for ch in reversed(hexnum[2:]):

        if ch.isdigit():
            decnum += (ord(ch) - ord('0')) * (16 ** power)
            
        elif (tmp := assoc.get(ch.lower())):
            decnum += tmp * (16 ** power)
            
        else:
            print(f'Incorrect input data: hexnum = {hexnum}')
            return 0

        power += 1
        
    return decnum         


def name_triangle():

    """Write a program that asks the user for their name and then produces a
    “name triangle”: the first letter of their name, then the first two letters,
    then the first three, and so forth, until the entire name is written on the
    final line."""

    name = input('Input your name: ')
    l, end = len(name), 1

    for ch in name:
        print(f'{name[0:end].center(l)}')
        end += 1
