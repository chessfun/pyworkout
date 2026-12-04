# You’ve seen how you can write a function that takes a number of different
# types. You’ve also seen how you can write a function that returns different
# types, using the argument that the function received.


from typing import Any, TypeVar

# from typing import Protocol, Self, TypeVar


# class SupportsAddAndCompare(Protocol):
#     def __add__(self, other: Self, /) -> Self: ...
#     def __gt__(self, other: Self, /) -> bool: ...
# T = TypeVar("T", bound=SupportsAddAndCompare)


K = TypeVar("K")
V = TypeVar("V")


def mysum(*items):
    if not items:
        return items

    output = items[0]
    
    for item in items[1:]:
        output += item
        
    return output



# def mysum_bigger_than(threshold: T, *items: T) -> T | None:
def mysum_bigger_than(threshold, *items):

    """Write a function, mysum_bigger_than, that works the same as mysum, except
    that it takes a first argument that precedes *items. That argument indicates
    the threshold for including an argument in the sum. Thus, calling
    mysum_bigger_than(10, 5, 20, 30, 6) would return 50 — because 5 and 6 aren’t
    greater than 10. This function should similarly work with any type and
    assumes that all of the arguments are of the same type. Note that > and <
    work on  any different types in Python, not just on numbers; with strings,
    lists, and tuples, it refers to their sort order."""
    
    total = None

    for item in items:
        
        if item > threshold:

            match total:
                case None: total = item
                case _: total += item
                
            # if total is None:
            #     total = item
            # else:
            #     total += item

    return total


def mysum_bigger_than_test():
    tests = [
        # Integers
        ((10, 5, 20, 30, 6), 50),
        ((10, 11, 12, 13), 36),
        ((10, 1, 2, 3), None),
        ((10,), None),
        ((10, 10, 10), None),

        # Strings
        (('m', 'a', 'z', 'b'), 'z'),
        (('m', 'n', 'o', 'p'), 'nop'),

        # Lists
        (([2], [1], [3], [4]), [3, 4]),

        # Tuples
        (((2,), (1,), (3,), (4,)), (3, 4)),
    ]

    for args, expected in tests:
        result = mysum_bigger_than(*args)
        assert result == expected, (
            f'{args}: expected {expected!r}, got {result!r}'
        )

    print(f'All tests [mysum_bigger_than] passed!')
    

def sum_numeric(*args: Any) -> int:

    """Write a function, sum_numeric, that takes any number of arguments. If
    the argument is or can be turned into an integer, then it should be added to
    the total. Arguments that can’t be handled as integers should be ignored.
    The result is the sum of the numbers. Thus, sum_numeric(10, 20, 'a', '30',
    'bcd') would return 60. Notice that even if the string 30 is an element in
    the list, it’s converted into an integer and added to the total."""
    
    total = 0

    for arg in args:
        
        try:
            total += int(arg)
        except (TypeError, ValueError, OverflowError):
            continue

    return total


def sum_numeric_test():
    tests = [
        ((10, 20, 'a', '30', 'bcd'), 60),
        ((), 0),
        ((1, 2, 3, 4, 5), 15),
        (('10', '20', '30'), 60),
        ((10.9, 20.5, -3.7), 27),
        ((None, 'hello', [], {}), 0),
        ((True, False, 10), 11),
        ((b'123', '456'), 579),
    ]

    for args, expected in tests:
        result = sum_numeric(*args)
        assert result == expected, (
            f'{args}: expected {expected}, got {result}'
        )

    print('All tests [sum_numeric] passed!')
    

def combine_dicts(dicts: list[dict[K, V]]) -> dict[K, V | list[V]]:

    """Write a function that takes a list of dicts and returns a single dict
    that combines all of the keys and values. If a key appears in more than one
    argument, the value should be a list containing all of the values from the
    arguments."""
    
    result: dict[K, V | list[V]] = {}
    duplicates: set[K] = set()

    for dictionary in dicts:
        
        for key, value in dictionary.items():
            
            if key not in result:
                result[key] = value
                
            elif key in duplicates:
                result[key].append(value)
                
            else:
                result[key] = [result[key], value]
                duplicates.add(key)

    return result


def combine_dicts_test():
    test_cases = [
        # Пустой список
        ([], {}),

        # Один словарь
        (
            [{'a': 1, 'b': 2}],
            {'a': 1, 'b': 2}
        ),

        # Разные ключи
        (
            [{'a': 1}, {'b': 2}, {'c': 3}],
            {'a': 1, 'b': 2, 'c': 3}
        ),

        # Два одинаковых ключа
        (
            [{'a': 1}, {'a': 2}],
            {'a': [1, 2]}
        ),

        # Несколько повторяющихся ключей
        (
            [
                {'a': 1, 'b': 2},
                {'a': 3, 'b': 4},
                {'a': 5}
            ],
            {'a': [1, 3, 5], 'b': [2, 4]}
        ),

        # Пустые словари между непустыми
        (
            [{'a': 1}, {}, {'a': 2}, {}],
            {'a': [1, 2]}
        ),

        # Значения разных типов
        (
            [{'a': 1}, {'a': 'hello'}],
            {'a': [1, 'hello']}
        ),
    ]

    for input_data, expected in test_cases:
        actual = combine_dicts(input_data)
        assert actual == expected, (
            f'\nInput: {input_data}'
            f'\nExpected: {expected}'
            f'\nActual: {actual}'
        )

    print(f'All tests [combine_dicts_test] passed!')


def run_test():
    sum_numeric_test()
    combine_dicts_test()
    mysum_bigger_than_test()


if __name__ == '__main__':
    run_test()
