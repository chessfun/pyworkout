# Write a function, dictdiff, that takes two dicts as arguments. The function
# returns a new dict that expresses the difference between the two dicts.
# If there are no differences between the dicts, dictdiff returns an empty dict.
# For each key-value pair that differs, the return value of dictdiff will have a
# key-value pair in which the value is a list containing the values from the two
# different dicts. If one of the dicts doesn’t contain that key, it should contain
# None.


from typing import Any, Callable


def dictdiff(first, second):
    output = {}

    all_keys = first.keys() | second.keys()

    for key in all_keys:
        if first.get(key) != second.get(key):
            output[key] = [first.get(key),
                           second.get(key)]
    return output


def merge_dicts(*dicts: dict) -> dict:

    """The dict.update method merges two dicts. Write a function that takes
    any number of dicts and returns a dict that reflects the combination of all
    of them. If the same key appears in more than one dict, then the most
    recently merged dict’s value should appear in the output. The | operator
    achieves the same goal, but returns a new dict rather than modifying the
    one on which the method is invoked."""
    
    merged: dict = {}
    for current_dict in dicts:
        for key, value in current_dict.items():
            merged[key] = value
    return merged


def build_dict(*args: Any) -> dict[Any, Any]:

    """Write a function that takes any even number of arguments and returns a
    dict based on them. The even-indexed arguments become the dict keys, while
    the odd-numbered arguments become the dict values. Thus, calling the
    function with the arguments ('a', 1, 'b', 2) will result in the dict
    {'a':1, 'b':2} being returned. """
    
    if len(args) % 2 != 0:
        raise ValueError('Number of arguments must be even')
    return dict(zip(args[::2], args[1::2]))


def dict_partition(
        d: dict[Any, Any],
        f: Callable[[Any, Any], bool],
) -> tuple[dict[Any, Any], dict[Any, Any]]:

    """Write a function , dict_partition, that takes one dict (d) and a function
    (f) as arguments. dict_partition will return two dicts, each containing
    key-value pairs from d. The decision regarding where to put each of the
    key-value pairs will be made according to the output from f, which will
    be run on each key-value pair in d. If f returns True, then the key-value
    pair will be put in the first output dict. If f returns False, then the key-
    value pair will be put in the second output dict."""
    
    true_dict: dict[Any, Any] = {}
    false_dict: dict[Any, Any] = {}

    for key, value in d.items():
        if f(key, value):
            true_dict[key] = value
        else:
            false_dict[key] = value

    return true_dict, false_dict
