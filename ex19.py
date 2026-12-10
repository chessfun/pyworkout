# In this exercise, write a function, passwd_to_dict, that reads from a Unix-
# style “password file,” commonly stored as /etc/passwd, and returns a dict
# based on it.

import math
from collections import defaultdict


def passwd_to_dict(filename: str = '/etc/passwd'):

    """The function passwd_to_dict should return a dict based on /etc/passwd in
    which the dict’s keys are usernames and the values are the users’ IDs."""
    
    users = {}

    with open(filename) as passwd:
        for line in passwd:
            if not line.startswith(('#', '\n')):
                user_info = line.split(':')
                users[user_info[0]] = int(user_info[2])

    return users


def get_users_by_shell(file_path: str = '/etc/passwd') -> defaultdict[str, list[str]]:

    """Read through /etc/passwd, creating a dict in which user login shells
    (the final field on each line) are the keys. Each value will be a list of the
    users for whom that shell is defined as their login shell."""
    
    users_by_shell: defaultdict[str, list[str]] = defaultdict(list)
    
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            fields: list[str] = line.rstrip('\n').split(':')
            if len(fields) < 7:
                continue
            users_by_shell[fields[-1]].append(fields[0])
            
    return users_by_shell


def main_promt():

    """Ask the user to enter integers, separated by spaces. From this input,
    create a dict whose keys are the factors for each number, and the values
    are lists containing those of the users’ integers that are multiples of those
    factors."""

    def parse_integers(text: str) -> list[int]:
        numbers: list[int] = [int(token) for token in text.split()]
        if any(number <= 0 for number in numbers):
            raise ValueError('All integers must be positive.')
        return numbers

    def get_factor_map(numbers: list[int]) -> dict[int, list[int]]:
        factors: set[int] = set()
        for number in numbers:
            for candidate in range(1, math.isqrt(number) + 1):
                if number % candidate == 0:
                    factors.add(candidate)
                    factors.add(number // candidate)
        return {
            factor: [number for number in numbers if number % factor == 0]
            for factor in sorted(factors)
        }
    user_input = input('Enter integers separated by spaces: ')
    numbers: list[int] = parse_integers(user_input)
    
    for factor, multiples in get_factor_map(numbers).items():
        print(f'{factor}: {multiples}')


def get_users_info(file_path: str = '/etc/passwd') -> dict[str, dict[str, str | int]]:
    users: dict[str, dict[str, str | int]] = {}
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            fields: list[str] = line.rstrip('\n').split(':')
            if len(fields) < 7:
                continue
            users[fields[0]] = {
                'user_id': int(fields[2]),
                'home_directory': fields[5],
                'shell': fields[6],
            }
    return users
