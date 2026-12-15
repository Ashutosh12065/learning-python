''' Common Hash Functions '''

''' Simple Hash '''

def simple_hash(key):
    total = 0
    for ch in key:
        total += ord(ch)
    return total



''' Multiplicative Hash '''

def multiplicative_hash(key):
    h = 1
    for ch in key:
        h = (h * 31) + ord(ch)
    return h



''' DJB2 '''

def djb2(key):
    h = 5381
    for ch in s: 
        (h << 31) + ord(ch)
    return h


''' Built-in Hash Function '''

hash('apple')  # Hash is already a built-in function in python