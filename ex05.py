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


def magic_pig_latin(word):

    """Consider an alternative version of Pig Latin — We don’t check to see if
    the first letter is a vowel, but, rather, we check to see if the word
    contains two different vowels. If it does, we don’t move the first letter to
    the end. Because the word “wine” contains two different vowels (“i” and
    “e”), we’ll add “way” to the end of it, giving us “wineway.” By contrast,
    the word “wind” contains only one vowel, so we would move the first
    letter to the end and add “ay,” rendering it “indway.” How would you
    check for two different vowels in the word? (Hint: sets can come in
    handy here.)"""
    
    vowels = get_vowels(word)
    new_word = ''

    if len(vowels) == 2:
        new_word = f'{word}way'
    else:
        new_word = f'{word[1:]}{word[0]}ay'
        
    return new_word


def alternate_pig_latin(word):

    """Handle capitalized words — If a word is capitalized (i.e., the first
    letter is capitalized, but the rest of the word isn’t), then the Pig Latin
    translation should be similarly capitalized. Handle punctuation — If a word
    ends with punctuation, then that punctuation should be shifted to the end
    of the translated word."""
    
    capitalized = word[0].isupper()
    has_punct = ispunct(word[-1])

    new_word, puncts = word.lower() if capitalized else word, ''

    if has_punct:
        (new_word, puncts) = magic_split(word)

    new_word = pig_latin(new_word.lower())

    if capitalized:
        new_word = new_word[0].upper() + new_word[1:]

    return new_word + puncts


## simple tests
# inwords = [
#     'apple',
#     'Apple',
#     'apple,',
#     'Apple:',
#     'bool',
#     'Bool',
#     'bool:',
#     'Bool:',    
# ]


# outwords = [
#     'appleway',
#     'Appleway',
#     'appleway,',
#     'Appleway:',
#     'oolbay',
#     'Oolbay',
#     'oolbay:',
#     'Oolbay:'
# ]


# if __name__ == "__main__":
#     if list(map(alternate_pig_latin, inwords)) == outwords:
#         print('Tests done')
#     else:
#         print('Test failed')
