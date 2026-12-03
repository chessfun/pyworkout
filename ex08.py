# In this exercise, you’ll explore this idea by writing a function, strsort, that
# takes a single string as its input and returns a string. The returned string
# should contain the same characters as the input, except that its characters
# should be sorted in order, from the lowest Unicode value to the highest
# Unicode value. For example, the result of invoking strsort('cba') will be
# the string abc.

import functools as ft
from common import isempty, flatten


filepath = './workdata/ex06.txt'


def strsort(input_string: str) -> str:
    
    """result of invoking strsort('cba') will be the string 'abc'."""
    
    return ''.join(sorted(input_string))


def magic_strsort(input_string: str) -> str:
    
    """Given the string 'Tom Dick Harry', break it into individual words, and
    then sort those words alphabetically. Once they’re sorted, print them
    with commas (,) between the names."""

    words = input_string.split()
    words.sort()
    
    return ','.join(words)


def last_word(filepath: str) -> str:

    """Return last word, alphabetically, in a text file"""

    with open(filepath, encoding='utf-8') as f:
        return max(
            (word for line in f for word in line.split()),
            key=str.casefold,
            default=''
        )


# def longest_word(filepath: str) -> str:

#     """Return the longest word in a text file"""

#     longest_word = ''

#     with open(filepath) as f:
#         lines = flatten(map(str.split, f.readlines()))
#         longest_word = ft.reduce(
#             lambda a,b: b if len(a) <= len(b) else a,
#             [''] + lines
#         )
#     return longest_word

def longest_word(filepath: str) -> str:
    """Return the longest word in a text file"""

    with open(filepath, encoding='utf-8') as f:
        return max(
            (word for line in f for word in line.split()),
            key=len,
            default=''
        )


def magic_sort_test():
    test_input = [
        "Tom Dick Harry",
        "apple banana cherry",
        "zebra ant monkey",
        "Python programming language",
        "one",
        "",
        "hello hello world",
        "  pear   apple   banana  ",
        "A C B",
        "123 abc 456",
        "red blue green yellow",
        "Dick Tom Dick Harry Tom"
    ]
    test_output = [
        "Dick,Harry,Tom",
        "apple,banana,cherry",
        "ant,monkey,zebra",
        "Python,language,programming",
        "one",
        "",
        "hello,hello,world",
        "apple,banana,pear",
        "A,B,C",
        "123,456,abc",
        "blue,green,red,yellow",
        "Dick,Dick,Harry,Tom,Tom"
    ]

    for input_string, expected in zip(test_input, test_output):
        result = magic_strsort(input_string)

        assert result == expected, (
            f"Input: {input_string!r}\n"
            f"Expected: {expected!r}\n"
            f"Got: {result!r}"
        )

    print("Test [magic_sort]: done")


def run_tests():
    ssort_left, ssort_right = 'feabcd', 'abcdef'

    if strsort(ssort_left) == ssort_right:
        print('Test [strsort]: done')
    else:
        print('Test [strsort]: fails')
        print(f'Result [strsort]: {strsort(ssort_left)}')

    result = last_word(filepath)

    if result == 'words':
        print('Test [last_word]: done')
    else:
        print('Test [last_word]: fails')
        print(f'Result of [last_word] are: {result}')

    result = longest_word(filepath)

    if result == 'documentation':
        print('Test [longest_word]: done')
    else:
        print('Test [longest_word]: fails')
        print(f'Result of [longest_word] are: {result}')
    magic_sort_test()
    


if __name__ == '__main__':
    run_tests()
