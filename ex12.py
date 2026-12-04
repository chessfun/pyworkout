# Write a function, most_repeating_word, that takes a sequence of strings as
# input. The function should return the string that contains the greatest number
# of repeated letters. In other words
# * For each word, find the letter that appears the most times.
# * Find the word whose most-repeated letter appears more than any other.
# That is, if words is set to words = ['this', 'is', 'an', 'elementary', 'test',
# 'example'] then your function should return elementary.


from common import isvowel, isempty
from pathlib import Path
from collections import Counter, defaultdict
from collections.abc import Iterable


def most_repeating_letter_count(word: str) -> int:
    """return the number of times the most frequently appearing letter is in the
    word"""
    result = Counter(word).most_common(1)
    
    return 0 if isempty(result) else result[0][1]


def most_repeating_word(words: list[str]) -> str:
    """return the string that contains the greatest number of repeated letters"""
    return max(words, key=most_repeating_letter_count)


# def most_repeating_vowel_count(word: str) -> int:
#     """return the number of times the most frequently appearing vowel is in the
#     word"""    
#     result = Counter(filter(isvowel, word)).most_common(1)
    
#     return 0 if isempty(result) else: result[0][1]
    

def most_repeating_vowel_count(word: str) -> int:    
    """Return the maximum number of occurrences of any vowel in a word."""
    counts = Counter(char for char in word.lower() if isvowel(char))
    
    return max(counts.values(), default=0)


def most_repeating_vowel_word(words: Iterable[str]) -> str | None:
    """Return the word with the most frequently repeated vowel. Return None if
    the iterable is empty."""
    return max(words, key=most_repeating_vowel_count, default=None)



def test_most_repeating_vowel():
    count_cases = [
        ('hello', 1),
        ('banana', 3),
        ('mississippi', 4),
        ('cooperation', 3),
        ('AEIOU', 1),
        ('QUEUE', 2),
        ('rhythm', 0),
        ('', 0),
    ]

    word_cases = [
        (['hello', 'banana', 'mississippi'], 'mississippi'),
        (['cat', 'dog', 'book'], 'book'),
        (['sky', 'rhythm'], 'sky'),
        (['apple', 'orange', 'banana'], 'banana'),
        (['AEIOU', 'queue'], 'queue'),
        ([], None),
    ]

    for word, expected in count_cases:
        result = most_repeating_vowel_count(word)
        assert result == expected, (
            f'{word!r}: expected {expected}, got {result}'
        )

    for words, expected in word_cases:
        result = most_repeating_vowel_word(words)
        assert result == expected, (
            f'{words!r}: expected {expected}, got {result}'
        )

    print('All tests [most_repeating_vowel_word] passed!')


def count_shells(passwd_text: str) -> list[tuple[str, int]]:
    """Return shells sorted by descending popularity."""

    shells = []

    for line in passwd_text.splitlines():
        if not line or line.startswith('#'):
            continue

        fields = line.split(":")

        # A valid passwd entry must contain seven fields.
        if len(fields) < 7 or not fields[0] or not fields[-1]:
            continue

        shells.append(fields[-1])

    return sorted(
        Counter(shells).items(),
        key=lambda item: (-item[1], item[0])
    )


def get_shell_popularity(
        passwd_path: str = '/etc/passwd'
) -> list[tuple[str, int]]:
    """Read passwd file and return shell popularity statistics."""

    passwd_text = Path(passwd_path).read_text(encoding='utf-8')
    return count_shells(passwd_text)


def count_shells_test() -> None:
    test_cases = [
        (
            """
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
user1:x:1000:1000:User:/home/user1:/bin/bash
user2:x:1001:1001:User:/home/user2:/bin/zsh
user3:x:1002:1002:User:/home/user3:/bin/bash
""",
            [
                ('/bin/bash', 3),
                ('/bin/zsh', 1),
                ('/usr/sbin/nologin', 1),
            ],
        ),
        (
            """
# This is a comment
root:x:0:0:root:/root:/bin/sh
user1:x:1000:1000:User:/home/user1:/bin/zsh
user2:x:1001:1001:User:/home/user2:/bin/sh
user3:x:1002:1002:User:/home/user3:/bin/zsh
""",
            [
                ('/bin/sh', 2),
                ('/bin/zsh', 2),
            ],
        ),
        (
            """
root:x:0:0:root:/root:/bin/bash
# Another comment
invalid:record
user1:x:1000:1000:User:/home/user1:/bin/bash
""",
            [
                ('/bin/bash', 2),
            ],
        ),
        (
            '',
            [],
        ),
    ]

    for index, (input_data, expected) in enumerate(test_cases, 1):
        result = count_shells(input_data)

        assert result == expected, (
            f'Test {index} failed:\n'
            f'Expected: {expected}\n'
            f'Got:      {result}'
        )

    print(f'All tests [get_shell_popularity] passed!')


def rank_shells(lines: Iterable[str]) -> list[tuple[str, list[str]]]:
    """Group users by shell and sort groups by popularity."""

    shells: dict[str, list[str]] = defaultdict(list)

    for line in lines:
        if not line.strip() or line.lstrip().startswith('#'):
            continue

        fields = line.rstrip('\r\n').split(':')

        if len(fields) < 7:
            continue

        username = fields[0]
        shell = fields[-1]

        shells[shell].append(username)

    return sorted(
        (
            (shell, sorted(users))
            for shell, users in shells.items()
        ),
        key=lambda item: (-len(item[1]), item[0])
    )


def rank_shells_test() -> None:
    test_cases = [
        (
            [
                'root:x:0:0:root:/root:/bin/bash',
                'alice:x:1000:1000:Alice:/home/alice:/bin/zsh',
                'bob:x:1001:1001:Bob:/home/bob:/bin/bash',
                'charlie:x:1002:1002:Charlie:/home/charlie:/bin/zsh',
            ],
            [
                ('/bin/bash', ['bob', 'root']),
                ('/bin/zsh', ['alice', 'charlie']),
            ]
        ),
        (
            [
                '# This is a comment',
                'zack:x:1000:1000::/home/zack:/bin/bash',
                'anna:x:1001:1001::/home/anna:/bin/bash',
                'bob:x:1002:1002::/home/bob:/bin/sh',
                '',
                'invalid:record',
            ],
            [
                ('/bin/bash', ['anna', 'zack']),
                ('/bin/sh', ['bob']),
            ]
        ),
        (
            [
                'user1:x:1000:1000::/home/user1:/bin/zsh',
                'user2:x:1001:1001::/home/user2:/bin/bash',
                'user3:x:1002:1002::/home/user3:/bin/sh',
            ],
            [
                ('/bin/bash', ['user2']),
                ('/bin/sh', ['user3']),
                ('/bin/zsh', ['user1']),
            ]
        ),
        (
            [],
            []
        ),
    ]

    for index, (input_data, expected) in enumerate(test_cases, 1):
        result = rank_shells(input_data)

        assert result == expected, (
            f'Test {index} failed:\n'
            f'Expected: {expected}\n'
            f'Got:      {result}'
        )

    print(f'All tests [rank_shells] passed!')


def main() -> None:
    with open('/etc/passwd', encoding='utf-8') as passwd:
        ranking = rank_shells(passwd)

    for shell, users in ranking:
        print(f'{shell} ({len(users)})')

        for username in users:
            print(f'  {username}')

        print()

    
def run_tests():
    test_most_repeating_vowel()
    count_shells_test()
    rank_shells_test()

if __name__ == '__main__':
    print('\nRun tests:\n')
    run_tests()
    print('\n')
    main()
