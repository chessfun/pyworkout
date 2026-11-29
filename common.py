################################################################################
## TODO:
## 1. design and implement deubg_print function
################################################################################


def isvowel(ch):
    """return True if one letter str is vowel"""
    return (len(ch) == 1) and (ch.lower() in 'euioa')


def ispunct(ch):
    return ch in ',.?;:!'


def transpose(matrix):
    """This function transpose matrix, which represent as 2d list NxN rank
    NOTE! if rows != comlumns: result will lost some items
    """
    return list(map (list, (zip(*matrix))))
