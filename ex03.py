# Write a function (run_timing) that asks how long it took for you to run 10
# km. The function continues to ask how long (in minutes) it took for
# additional runs, until the user presses Enter. At that point, the function exits
# —but only after calculating and displaying the average time that the 10 km
# runs took.


from decimal import Decimal


def run_timing():

    """Asks the user repeatedly for numeric input. Prints the average time and
    number of runs."""
    
    time_vector = []

    print('To break press <Enter>')

    while True:

        try:
            current_time = float(input('Enter 10 km run time: '))
            time_vector.append(current_time)
        except:
            print(f'incorrect floating point input: {current_time}')
            continue

    total = len(time_vector)

    print(f'Average of {sum(time_vector) / total}, over {total:.2f} runs')


def foo(value, before, after):

    """Write a function that takes a float and two integers (before and after).
    The function should return a float consisting of before digits before
    the decimal point and after digits after. Thus, if we call the function
    with 1234.5678, 2 and 3, the return value should be 34.567."""
    
    number = Decimal(str(value))
    sign = -1 if number < 0 else 1
    number = abs(number)

    integer = int(number)
    fraction = number - integer

    integer %= 10 ** before
    fraction = int(fraction * 10 ** after)

    result = Decimal(integer) + Decimal(fraction) / (10 ** after)

    return float(sign * result)


def boo():

    """Write a function that takes two strings from the user, turns them into
    decimal instances, and then prints the floating-point sum of the user’s two
    inputs. In other words, make it possible for the user to enter 0.1 and 0.2,
    and for us to get 0.3 back."""

    a = input('a = ')
    b = input('b = ')

    try:
        a, b = Decimal(a), Decimal(b)
        print(float(a + b))
    except:
        print(f'incorrect input: a = {a}, b = {b}')
        
