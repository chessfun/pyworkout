# You’ve seen how you can write a function that takes a number of different
# types. You’ve also seen how you can write a function that returns different
# types, using the argument that the function received.


def mysum(*items):
    if not items:
        return items

    output = items[0]
    
    for item in items[1:]:
        output += item
        
    return output
