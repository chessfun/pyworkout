################################################################################
## TODO:
## 1. design and implement deubg_print function
################################################################################


import collections


def isvowel(ch: str) -> bool:
    """return True if one letter str is vowel"""
    return (len(ch) == 1) and (ch.lower() in 'euioa')


def ispunct(ch: str) -> bool:
    return ch in ',.?;:!'


def transpose(matrix: [list[list]]) -> [list[list]]:
    """This function transpose matrix, which represent as 2d list NxN rank
    NOTE! if rows != comlumns: result will lost some items
    """
    return list(map (list, (zip(*matrix))))


def isempty(seq) -> bool:
    
    """Return true if this is sequence and is empty"""
    
    return isinstance(seq, collections.abc.Sequence) and len(seq) == 0


def flatten(seq) -> [list]:

    """Rerurn flat sequence as list. Example: [1,[2,[3]]] -> [1,2,3]"""

    acc = []

    for s in seq:
        if isinstance(s, collections.abc.Sequence) and not (type(s) is str):
            acc.extend(flatten(s))
        else:
            acc.append(s)
    return acc
