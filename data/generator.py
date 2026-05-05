import random
import string

def random_list(size):
    return [random.randint(0, 100000) for _ in range(size)]

def sorted_list(size):
    return list(range(size))

def reverse_sorted_list(size):
    return list(range(size, 0, -1))

def almost_sorted_list(size):
    lst = list(range(size))
    swaps = max(1, size // 50)
    for _ in range(swaps):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        lst[i], lst[j] = lst[j], lst[i]
    return lst

def half_sorted_list(size):
    half = list(range(size // 2))
    rest = [random.randint(0, 100000) for _ in range(size - size // 2)]
    return half + rest

def flat_list(size):
    return [random.randint(0, 10) for _ in range(size)]

def random_float_list(size):
    return [random.uniform(0, 100000) for _ in range(size)]

def random_string_list(size):
    return [''.join(random.choices(string.ascii_lowercase, k=5)) for _ in range(size)]