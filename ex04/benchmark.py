#!/usr/bin/env python3

import timeit
import random
from collections import Counter
    
def dict_create(new_list):
    dictionary = {}
    for i in new_list:
        if i in dictionary:
            dictionary[i] += 1
        else :
            dictionary[i] = 1
    return dictionary

def dict_find(new_list):
    dictionary = {}
    for i in new_list:
        if i in dictionary:
            dictionary[i] += 1
        else :
            dictionary[i] = 1
    res = dict(sorted(dictionary.items(), key=lambda item: item[1], reverse=True))
    return dict(list(res.items())[:10])

def main():
    new_list = [random.randint(0, 100) for i in range(1000000)]
    
    my_dict_time = timeit.timeit(lambda: dict_create(new_list), number=1)
    counter_dict_time = timeit.timeit(lambda: Counter(new_list), number=1)
    my_top_time = timeit.timeit(lambda: dict_find(new_list), number=1)
    counter_top_time = timeit.timeit(lambda: dict(Counter(new_list).most_common(10)), number=1)
    
    print(f"my function: {my_dict_time}")
    print(f"Counter: {counter_dict_time}")
    print(f"my top: {my_top_time}")
    print(f"Counter's top: {counter_top_time}")

if __name__ == '__main__':
    main()
