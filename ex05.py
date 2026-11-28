### Pig Latin


# Pig Latin is a common children’s “secret” language in
# English-speaking countries. (It’s normally secret among children who forget
# that their parents were once children themselves.) The rules for translating
# words from English into Pig Latin are quite simple:
# * If the word begins with a vowel (a, e, i, o, or u), add “way” to the end of
# the word. So “air” becomes “airway” and “eat” becomes “eatway.”
# * If the word begins with any other letter, then we take the first letter, put
# it on the end of the word, and then add “ay.” Thus, “python” becomes
# “ythonpay” and “computer” becomes “omputercay.”


"""For this exercise, write a Python function (pig_latin) that takes a string as
input, assumed to be an English word. The function should return the
translation of this word into Pig Latin. You may assume that the word
contains no capital letters or punctuation."""


def isvowel(ch):
    """return True if one letter str is vowel"""
    return (len(ch) == 1) and (ch.lower() in 'euioa')


def ispunct(ch):
    return ch in ',.?;:!'


def get_vowels(word):
    """return set of vowels in the word"""
    return set([ch for ch in word if isvowel(ch)])
    

def pig_latin(word):
    """"primitive variant described above"""
    return f'{word}way' if isvowel(word[0]) else f'{word[1:]}{word[0]}ay'


def magic_split(s):
    index = 0

    while not ispunct(s[index]):
        index += 1

    return (s[:index], s[index:])
    


def alternate_pig_latin(word):
    capitalized = word[0].isupper()
    has_punct = ispunct(word[-1])

    new_word, puncts = word.lower() if capitalized else word, ''

    if has_punct:
        (new_word, puncts) = magic_split(word)

    new_word = pig_latin(new_word.lower())

    if capitalized:
        new_word = new_word[0].upper() + new_word[1:]

    return new_word + puncts


words = [
    'apple',
    'Apple',
    'apple,',
    'Apple:',
    'bool',
    'Bool',
    'bool:',
    'Bool:',    
]

list(map(alternate_pig_latin, words))
