### Pig latin sentence


from common import isvowel, ispunct, transpose


filename = "./workdata/ex06.txt"


def pig_latin(word):
    """"primitive variant described above"""
    return f'{word}way' if isvowel(word[0]) else f'{word[1:]}{word[0]}ay'


def pl_sentense(sentence):
    """Now that you’ve successfully written a translator for a single English
    word, let’s make things more difficult: translate a series of English words
    into Pig Latin. Write a function called pl_sentence that takes a string
    containing several words, separated by spaces. (To make things easier, we
    won’t actually ask for a real sentence. More specifically, there will be no
    capital letters or punctuation.)"""

    return ' '.join(list(map(pig_latin, sentence.split(' '))))


def make_nonsence():

    """Take a text file, creating (and printing) a nonsensical sentence from the
    nth word on each of the first 10 lines, where n is the line number."""
    filename = "./workdata/ex06.txt"
    file = open(filename, "r")
    lines_list = file.readlines()

    f = lambda char: not ispunct(char)
    g = lambda line: ''.join(filter(f, line)).lower().split()
    new_words = []

    for key, value in enumerate(map(g, lines_list)):
        try:
            new_words.append(value[key])
        except:
            continue

    file.close()

    return ' '.join(new_words)


def magic_zip(in_data):

    """Write a function that transposes a list of strings, in which each string
    contains multiple words separated by whitespace. Specifically, it should
    perform in such a way that if you were to pass the list ['abc def ghi',
    'jkl mno pqr', 'stu vwx yz'] to the function, it would return ['abc
    jkl stu', 'def mno vwx', 'ghi pqr yz']."""

    # """
    # [                   [
    # 'abc def ghi',       'abc jkl stu',
    # 'jkl mno pqr', ==>   'def mno vwx',
    # 'stu vwx yz'         'ghi pqr yz'
    # ]                   ]
    # """
    # """
    # Step 1: make n-rank matrix spliting all items.
    # [                   [
    # 'abc def ghi',       ['abc', 'def', 'ghi'],
    # 'jkl mno pqr', ==>   ['jkl', 'mno', 'pqr'],
    # 'stu vwx yz'         ['stu', 'vwx',  'yz']
    # ]                   ]
    # Step 2: transpose matrix.
    # [                             [
    #  ['abc', 'def', 'ghi'],        ['abc', 'jkl', 'stu'],
    #  ['jkl', 'mno', 'pqr'],  ==>   ['def', 'mno', 'vwx'],
    #  ['stu', 'vwx',  'yz']         ['ghi', 'pqr',  'yu']
    # ]                             ]
    # Step 3: join matrix rows into string.
    # [                             [
    #  ['abc', 'jkl', 'stu'],        'abc jkl stu',
    #  ['def', 'mno', 'vwx'],  ==>   'def mno vwx',
    #  ['ghi', 'pqr',  'yu']         'ghi pqr yz'
    # ]                             ]
    # """

    # Instead this:
    # list(map(lambda a: ' '.join(a), transpose(list(map(str.split, in_data)))))
    # use more readable flow
    
    tmp = list(map(str.split, in_data))          # Step 1
    tmp = transpose(tmp)                         # Step 2
    tmp = list(map(lambda a: ' '.join(a), tmp))  # Step 3

    return tmp


def get_ip_from_apache_log(pathname):
    
    """Read through an Apache logfile. If there is a 404 error—you can just
    search for ' 404 ', if you want—display the IP address, which should be the
    first element."""

    # Input string format:
    # 66.249.65.12 - - [30/Jan/2010:03:13:34 +0200] "GET /robots.txt HTTP/1.1" 200 99 "-" "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
    # Step 1: open file and read it line per line with loop
    # Step 2: if line has ' 404 ' substr, then:
    # Step 2.1: s = str.split('.')
    # Step 2.2: s = '.'join(s[:4])
    # Step 2.3: Done.
    # Step 3: else: continue while readline != eof
    
    ip = ''

    try:
        with open(pathname) as file:
            for line in file:
                if line.find(' 404 ') != -1:
                    l = line.strip().split(' ')
                    # DEBUG
                    # print(l)
                    ip = l[0]
                    break
    except FileNotFoundError:
        print("Error: file not found.")
    return ip
    

def tests():
    s = 'the is are solving practice indeed'
    right = ['abc def ghi', 'jkl mno pqr', 'stu vwx yz']
    left = ['abc jkl stu', 'def mno vwx', 'ghi pqr yz']
    filepath = './workdata/mini-access-log.txt'
    ip_404 = '98.242.170.241'

    print('\n\tStarting tests:')
 
    if make_nonsence() == s:
        print('Test [make_nonsence]: done')
    else:
        print('Test [make_nonsence]: fails')
        print(f'Result make_nonsence: {make_nonsence()}')

    if magic_zip(right) == left:
        print('Test [magic_zip]: done')
    else:
        print('Test [magic_zip]: fails')
        print(f'Result make_nonsence: {magic_zip(right)}')

    if get_ip_from_apache_log(filepath) == ip_404:
        print('Test [get_ip_from_apache_log]: done')
    else:
        print('Test [get_ip_from_apache_log]: fails')
        print(f'Result get_ip_from_apache_log: {make_nonsence()}') 

tests()
