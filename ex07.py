### Ubbi Dubbi

# For this exercise, you’ll write a function (called ubbi_dubbi) that takes a
# single word (string) as an argument. It returns a string, the word’s translation
# into Ubbi Dubbi. So if the function is called with octopus, the function will
# return the string uboctubopubus. And if the user passes the argument elephant,
# you’ll output ubelubephubant.


import re
import functools as ft
from common import isvowel#, ispunct, transpose


def ubbi_dubbi(word: str, capitalized=False):

    """The task here is to ask the user for a word, and then to translate that word into
    Ubbi Dubbi. This is a slightly different task than we had with Pig Latin,
    because we need to operate on a letter-by-letter basis. We can’t simply
    analyze the word and produce output based on the entire word. Moreover, we
    have to avoid getting ourselves into an infinite loop, in which we try to add
    ub before the u in ub.
    *  Handle capitalized words — If a word is capitalized (i.e., the first letter
    is capitalized, but the rest of the word isn’t), then the Ubbi Dubbi translation
    should be similarly capitalized."""


    output = []
    
    if word == '' or word[0].isupper():
        capitalize = True

    for char in word:
        if isvowel(char):
            output.append(f'ub{char}')
        else:
            output.append(char)

    if capitalized:
        output[0] = output[0][0].upper() + output[0][1:]
    return ''.join(output)


def remove_authors(text: str, authors: list[str]) -> str:

    """Replace author names with underscores, preserving text length.
    Remove author names — In academia, it’s common to remove the authors’
    names from a paper submitted for peer review. Given a string containing an
    article and a separate list of strings containing authors’ names, replace
    all names in the article with _ characters."""
    
    # new_str = text

    # for author in authors:
    #     new_value = '_' * len(author)
    #     new_str = new_str.replace(author, new_value)
    # return new_str

    names = sorted(
        {author for author in authors if author},
        key=len,
        reverse=True
    )

    if not names:
        return text

    pattern = re.compile('|'.join(re.escape(name) for name in names))

    return pattern.sub(
        lambda match: '_' * len(match.group()),
        text
    )


def url_encode(url_str: str) -> str:

    """URL-encode characters — In URLs, we often replace special and
    nonprintable characters with a % followed by the character’s ASCII value in
    hexadecimal. For example, if a URL is to include a space character (ASCII
    32, aka 0x20), we replace it with %20. Given a string, URL-encode any
    character that isn’t a letter or number. For the purposes of this exercise,
    we’ll assume that all characters are indeed in ASCII (i.e., one byte long),
    and not multibyte UTF-8 characters."""
    
    encoded = []

    for char in url_str:
        if char.isalnum():
            encoded.append(char)
        else:
            encoded.append(f'%{ord(char):02X}')
            
    return ''.join(encoded)


def run_tests():
    left_word, ubi_dubi_word = 'Python', 'Pythubon'
    remove_authors_inputs = [
        ("The paper was written by Ada Lovelace.", ["Ada Lovelace"]),
        ("Alice met Bob. Alice thanked Bob.", ["Alice", "Bob"]),
        ("Annabelle cited Ann.", ["Ann"]),
        ("Anna met Ann.", ["Ann", "Anna"]),
        ("Anna met Ann.", ["Anna", "Ann"]),
        ("No authors here.", []),
        ("", ["Ada"]),
    ]
    remove_authors_expected = [
        "The paper was written by ____________.",
        "_____ met ___. _____ thanked ___.",
        "___abelle cited ___.",
        "____ met ___.",
        "____ met ___.",
        "No authors here.",
        "",
    ]

    url_encode_inputs = [
        "abcXYZ123",
        "hello world!",
        "https://example.com/a?x=1&y=2",
        "AZaz09-_.~",
        "100% ready!",
        "\n\t",
        "",
    ]
    url_encode_expected = [
        "abcXYZ123",
        "hello%20world%21",
        "https%3A%2F%2Fexample%2Ecom%2Fa%3Fx%3D1%26y%3D2",
        "AZaz09%2D%5F%2E%7E",
        "100%25%20ready%21",
        "%0A%09",
        "",
    ]

    print('\n\tStarting tests:')

    if ubbi_dubbi(left_word) == ubi_dubi_word:
        print('Test [ubbi_dubbi]: done')
    else:
        print('Test [ubbi_dubbi]: fails')
        print(f'Result ubbi_dubbi: {ubbi_dubbi(left_word)}')

    tmp = map(lambda a: remove_authors(*a), remove_authors_inputs)
    a = [True]
    a.extend(list(zip(tmp, remove_authors_expected)))
    

    if ft.reduce(lambda a, b: a and (b[0] == b[1]), a):
        print('Test [remove_authors]: done')
    else:
        print('Test [remove_authors]: fails')
        print(f'Result [remove_authors]: {a[1:]}')
        
    if list(map(url_encode, url_encode_inputs)) == url_encode_expected:
        print('Test [url_encode]: done')
    else:
        print('Test [url_encode]: fails')
        print(f'Result [url_encode]: {list(map(url_encode, url_encode_inputs))}')


if __name__ == "__main__":
    run_tests()
