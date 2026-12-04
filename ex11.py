# Let’s assume that we have data about the G7 countries as a list of dicts. Each
# dict contains the country’s name, its population, and its size (in square km):
COUNTRIES = [
    {'name': 'Canada', 'size': 9984670, 'population': 38250000},
    {'name': 'Italy', 'size': 301340, 'population': 59110000},
    {'name': 'United Kingdom', 'size': 242495, 'population': 67220000},
    {'name': 'France', 'size': 551695, 'population': 67390000},
    {'name': 'Germany', 'size': 357022, 'population': 83200000},
    {'name': 'Japan', 'size': 377975, 'population': 125700000},
    {'name': 'United States', 'size': 9833517, 'population': 331900000}
]
# As you can see, the list is currently sorted by population in ascending order. I
# want you to write a function, alphabetize_countries, that sorts this list by
# country name. The function should return the list of dicts, but sorted by
# country name.


from collections.abc import Sequence
from operator import itemgetter
from common import isvowel


def alphabetize_countries(countries: list[dict]) -> list[dict]:
    # countries.sort(key=itemgetter("name"))
   return sorted(countries, key=operator.itemgetter('name'))


def alphabetize_countries_test():
    test_cases = [
        (
            COUNTRIES,
            [
                {'name': 'Canada', 'size': 9984670, 'population': 38250000},
                {'name': 'France', 'size': 551695, 'population': 67390000},
                {'name': 'Germany', 'size': 357022, 'population': 83200000},
                {'name': 'Italy', 'size': 301340, 'population': 59110000},
                {'name': 'Japan', 'size': 377975, 'population': 125700000},
                {'name': 'United Kingdom', 'size': 242495, 'population': 67220000},
                {'name': 'United States', 'size': 9833517, 'population': 331900000},
            ],
        ),
        (
            [],
            [],
        ),
        (
            [
                {'name': 'Japan', 'size': 377975, 'population': 125700000},
                {'name': 'Canada', 'size': 9984670, 'population': 38250000},
            ],
            [
                {'name': 'Canada', 'size': 9984670, 'population': 38250000},
                {'name': 'Japan', 'size': 377975, 'population': 125700000},
            ],
        ),
    ]

    for input_data, expected in test_cases:
        actual = input_data.copy()
        actual = alphabetize_countries(actual)
        assert actual == expected, (
            f'\nExpected: {expected}\nActual: {actual}'
        )

    print('All tests [alphabetize_countries] passed!')


def absolute_sort(numbers: Sequence[int | float]) -> list[int | float]:

    """Given a sequence of positive and negative numbers, sort them by
    absolute value."""
    
    return sorted(numbers, key=abs)

def absolute_sort_test() -> None:
    inputs = [
        [],
        [1],
        [-7, 3, -2, 5, -1, 4],
        [5, -5, 3, -3, 1, -1],
        [0, -10, 10, 2, -2],
        [1.5, -0.5, 2.5, -1.5],
        [-1, -2, -3, -4],
        [4, 3, 2, 1],
    ]

    expected = [
        [],
        [1],
        [-1, -2, 3, 4, 5, -7],
        [1, -1, 3, -3, 5, -5],
        [0, 2, -2, -10, 10],
        [-0.5, 1.5, -1.5, 2.5],
        [-1, -2, -3, -4],
        [1, 2, 3, 4],
    ]

    for source, result in zip(inputs, expected):
        actual = absolute_sort(source)
        assert actual == result, (
            f'Input: {source}, '
            f'Expected: {result}, '
            f'Got: {actual}'
        )

    print('All tests [absolute_sort] passed!')


def count_vowels(word: str) -> int:
    
    """Return the number of vowels in a string."""

    total = 0
    for char in word:
        if isvowel(char):
            total += 1
    # return sum(char in VOWELS for char in word.casefold())

    return total


def sort_by_vowel_count(words: list[str]) -> list[str]:
    """Sort strings by the number of vowels they contain."""
    return sorted(words, key=count_vowels)


def sort_by_vowel_count_test() -> None:
    test_cases = [
        (
            ['python', 'scheme', 'algorithm', 'list', 'queue'],
            ['python', 'list', 'scheme', 'algorithm', 'queue']
        ),
        (
            ['apple', 'sky', 'orange', 'rhythm', 'banana'],
            ['sky', 'rhythm', 'apple', 'orange', 'banana']
        ),
        (
            ['HELLO', 'world', 'PYTHON', 'SCHEME'],
            ['world', 'PYTHON', 'HELLO', 'SCHEME']
        ),
        (
            ['aaa', 'bbb', 'ccc'],
            ['bbb', 'ccc', 'aaa']
        ),
        (
            [],
            []
        ),
        (
            ['a', 'A', 'e', 'E', 'i'],
            ['a', 'A', 'e', 'E', 'i']
        ),
        (
            ['rhythm', 'crypt', 'sky', 'apple'],
            ['rhythm', 'crypt', 'sky', 'apple']
        )
    ]

    for words, expected in test_cases:
        result = sort_by_vowel_count(words)
        assert result == expected, (
            f'Input: {words}\n'
            f'Expected: {expected}\n'
            f'Got: {result}'
        )
    print('All tests [sort_by_vowel_count_test] passed!')



def sort_by_sum(lists: list[list[int | float]]) -> list[list[int | float]]:
    """Given a list of lists, with each list containing zero or more numbers,
    sort by the sum of each inner list’s numbers."""
    return sorted(lists, key=sum)


def sort_by_sum_test():
    test_cases = [
        (
            [[1, 2, 3], [10, 20], [], [5, 5, 5], [1]],
            [[], [1], [1, 2, 3], [5, 5, 5], [10, 20]]
        ),
        (
            [[3, 3], [1], [2, 2, 2], []],
            [[], [1], [3, 3], [2, 2, 2]]
        ),
        (
            [[], [], []],
            [[], [], []]
        ),
        (
            [[-5, 2], [1, 1], [-10], [0]],
            [[-10], [-5, 2], [0], [1, 1]]
        ),
        (
            [[1.5, 2.5], [1], [2.5]],
            [[1], [2.5], [1.5, 2.5]]
        ),
        (
            [],
            []
        )
    ]

    for source, expected in test_cases:
        result = sort_by_sum(source)
        assert result == expected, (
            f'Input: {source}\n'
            f'Expected: {expected}\n'
            f'Got: {result}'
        )

    print(f'All tests [sort_by_sum_test] passed!')


def run_tests():
    alphabetize_countries_test()
    absolute_sort_test()
    sort_by_vowel_count_test()
    sort_by_sum_test()


if __name__ == '__main__':
    print('\nRun tests:\n')
    run_tests()
