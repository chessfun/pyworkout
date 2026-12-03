# Write a function, firstlast, that takes a sequence (string, list, or tuple)
# and returns the first and last elements of that sequence, in a two-element
# sequence of the same type. So firstlast('abc') will return the string ac,
# while firstlast([1,2,3,4]) will return the list [1,4].

from typing import Any, Iterable
from common import isempty

def firstlast(sequence: str | list | tuple) -> str | list | tuple:
    
    """firstlast('abc') will return the string 'ac'"""
    
    return sequence[:1] + sequence[-1:]


def largest_word(file_obj):

    """Don’t write one function to find the largest word in a file that works on
    files and another that works on the io.StringIO (http://mng.bz/PAOP)
    file simulator used in testing. Write one function that works on both."""
    
    return max(
        (word for line in file_obj for word in line.split()),
        key=len,
        default=""
    )


def even_odd_sums(numbers: list | tuple) -> list [int|float, int|float]:

    """Write a function that takes a list or tuple of numbers. Return a two-
    element list, containing (respectively) the sum of the even-indexed
    numbers and the sum of the odd-indexed numbers. So calling the
    function as even_odd_sums([10, 20, 30, 40, 50, 60]) , you’ll get
    back [90, 120]."""

    
    return [float(sum(numbers[::2])), float(sum(numbers[1::2]))]


def plus_minus(numbers: list | tuple) -> int | float:

    """Write a function that takes a list or tuple of numbers. Return the result
    of alternately adding and subtracting numbers from each other. So calling
    the function as plus_minus([10, 20, 30, 40, 50, 60]), you’ll get back the
    result of 10+20-30+40-50+60, or 50."""

    result, trigger = 0, True

    if not isempty(numbers):
        result = numbers[0]

        for index, number in enumerate(numbers[1:]):
            if trigger:
                result += number
            else:
                result -= number
            trigger = not trigger

    return result



def myzip(*iterables: Iterable[Any]) -> list[tuple[Any, ...]]:

    """Write a function that partly emulates the built-in zip function, taking
    any number of iterables and returning a list of tuples. Each tuple will
    contain one element from each of the iterables passed to the function. Thus,
    if I call myzip([10, 20,30], 'abc'), the result will be [(10, 'a'),
    (20, 'b'), (30, 'c')]. You can return a list (not an iterator) and can
    assume that all of the iterables are of the same length."""
    
    iterators = [iter(item) for item in iterables]
    result = []

    while iterators:
        row = []

        try:
            for iterator in iterators:
                row.append(next(iterator))
        except StopIteration:
            break

        result.append(tuple(row))

    return result



def even_odd_test():
    test_input = [
        [10, 20, 30, 40, 50, 60], [1, 2, 3, 4, 5], [100], [],
        (10, 20, 30, 40), [-1, -2, -3, -4, -5], [0, 0, 0, 0],
        [1.5, 2.5, 3.5, 4.5]
    ]
    test_output = [[90, 120], [9, 6], [100, 0], [0, 0], [40, 60],
        [-9, -6], [0, 0], [5.0, 7.0]
    ]

    for numbers, expected in zip(test_input, test_output):
        result = even_odd_sums(numbers)

        assert result == expected, (
            f"Input: {numbers}, "
            f"Expected: {expected}, "
            f"Got: {result}"
        )

    print('Test [even_odd_sums]: done.')


def plus_minus_test():
    test_input = [
        [10, 20, 30, 40, 50, 60], [1, 2, 3, 4, 5], [1, 2, 3, 4],
        [100], [10, 20], [5, 5, 5, 5, 5], [-1, -2, -3, -4],
        (10, 20, 30, 40), [], [1.5, 2.5, 3.5, 4.5]
    ]

    expected_output = [50, -1, 4, 100, 30, 5, -4, 40, 0, 5.0]

    for data, expected in zip(test_input, expected_output):
        result = plus_minus(data)
        assert result == expected, (
            f"Input: {data}, "
            f"Expected: {expected}, "
            f"Got: {result}"
        )        

    print("Test [plus_minus]: done.")


def myzip_test():

    test_cases = [
        (
            ([10, 20, 30], 'abc'),
            [(10, 'a'), (20, 'b'), (30, 'c')]
        ),
        (
            ([1, 2], [3, 4], [5, 6]),
            [(1, 3, 5), (2, 4, 6)]
        ),
        (
            ([1, 2], 'ab', (3, 4), [5, 6]),
            [(1, 'a', 3, 5), (2, 'b', 4, 6)]
        ),
        (
            ('xy', range(2), (10, 20)),
            [('x', 0, 10), ('y', 1, 20)]
        ),
        (
            ([10, 20, 30],),
            [(10,), (20,), (30,)]
        ),
        (
            ([], [1, 2, 3]),
            []
        ),
        (
            (),
            []
        ),
    ]
    
    for args, expected in test_cases:
        result = myzip(*args)
        assert result == expected, (
            f"Input: {args}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )

    print(f'Test [myzip]: done.')


    
def run_tests():
    even_odd_test()
    plus_minus_test()
    myzip_test()


if __name__ == '__main__':
    run_tests()
