# One of my favorite types of exercises involves reimplementing functionality
# that we’ve seen elsewhere, either inside of Python or in Unix. That’s the
# background for this next exercise, in which you’ll reimplement the sum
# (http://mng.bz/MdW2) function that comes with Python. That function takes
# a sequence of numbers and returns the sum of those numbers. So if you were
# to invoke sum([1,2,3]), the result would be 6.
# The challenge here is to write a mysum function that does the same thing as
# the built-in sum function. However, instead of taking a single sequence as a
# parameter, it should take a variable number of arguments. Thus, although you
# might invoke sum([1,2,3]), you’d instead invoke mysum(1,2,3) or
# mysum(10,20,30,40,50).


def mysum(numbers, output = 0):
    
    """The built-in version of sum takes an optional second argument, which is
    used as the starting point for the summing. (That’s why it takes a list of
    numbers as its first argument, unlike our mysum implementation.) So
    sum([1,2,3], 4) returns 10, because 1+2+3 is 6, which would be
    added to the starting value of 4. Reimplement your mysum function such
    that it works in this way. If a second argument is not provided, then it
    should default to 0. Note that while you can write a function that defines
    a "keyword-only" parameter after *args, your function should just take
    two arguments—a list and an optional starting point."""

    for number in numbers:
        output += number
    return output


def my_average(numbers, output = 0):

    """Write a function that takes a list of numbers. It should return the average
    (i.e., arithmetic mean) of those numbers."""

    for number in numbers:
        output += number
    return output / len(numbers)


def low_high_average_len(words):

    """Write a function that takes a list of words (strings). It should return a
    tuple containing three integers, representing the length of the shortest
    word, the length of the longest word, and the average word length."""
    
    if len(words) == 0:
        return (0, 0, 0)

    low, high, total_len = len(words[0]), len(words[0]), 0

    for word in words:
        word_len = len(word)

        if word_len < low:
            low = word_len

        if word_len > high:
            high = word_len

        total_len += word_len

    return (low, high, total_len / len(words))
            

def sum_ints(objects):

    """Write a function that takes a list of Python objects. Sum the objects
    that either are integers or can be turned into integers, ignoring the
    others."""

    total = 0

    for obj in objects:

        ## validate it for nested sequences
        if isinstance(obj, (list, tuple)):
            total += sum_ints(obj)
            
        elif isinstance(obj, (int, str)):
            try:
                total += int(obj)
            except:
                continue
            
        else:
            continue
        
    return total
