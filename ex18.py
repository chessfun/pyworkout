# In this exercise, write a function (get_final_line) that takes a filename as
# an argument. The function should return that file’s final line on the screen.


import os
import re


FILE_PATH = './workdata/passwd.txt'

def get_final_line(file_path: str) -> str:

    """The function should return that file’s final line on the screen."""
    
    with open(file_path, 'rb') as file:
        position = file.seek(0, os.SEEK_END)
        line = b''
        
        while position > 0:            
            position -= 1
            file.seek(position)
            char = file.read(1)
            
            if char == b'\n' and line.strip():
                break
            
            line = char + line
            
    return line.strip().decode('utf-8')


def sum_integer_words(file_path: str) -> int:

    """Iterate over the lines of a text file. Find all of the words (i.e., non-
    whitespace surrounded by whitespace) that contain only integers, and
    sum them."""
    
    with open(file_path, 'r', encoding='utf-8') as file:
        content: str = file.read()

    total: int = 0
    
    #for word in reversed(content.split()):
    for word in re.findall(r'\w+', content):
        if word.isdigit():
            total += int(word)
            
    return total


def sum_of_products(file_path: str) -> float:

    """Create a text file (using an editor, not necessarily Python) containing
    two tab-separated columns, with each column containing a number.
    Then use Python to read through the file you’ve created. For each line,
    multiply each first number by the second, and then sum the results from
    all the lines. Ignore any line that doesn’t contain two numeric columns."""
    
    total: int = 0
    
    with open(file_path, 'r', encoding='utf-8') as file:
        
        for line in file:
            columns: list[str] = line.rstrip('\n').split('\t')
            
            if len(columns) != 2:
                continue
            try:
                total += float(columns[0]) * float(columns[1])
            except ValueError:
                continue
            
    return total


def print_vowel_table(file_path: str) -> None:

    """Read through a text file, line by line. Use a dict to keep track of how
    many times each vowel (a, e, i, o, and u) appears in the file. Print the
    resulting tabulatio.n"""

    def count_vowels(file_path: str) -> dict[str, int]:
        vowels: str = 'aeiou'
        counts: dict[str, int] = {vowel: 0 for vowel in vowels}
        
        with open(file_path, 'r', encoding='utf-8') as file:
            
            for line in file:
                for char in line.lower():
                    if char in counts:
                        counts[char] += 1
        return counts
    
    print('Vowel\tCount')
    for vowel, count in count_vowels(file_path).items():
        print(f'{vowel}\t{count}')
