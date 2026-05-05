#!/usr/bin/env python3

import sys
import timeit
from functools import reduce
    
def loop_method(num):
    sum = 0
    for i in range(num):
        sum += (i + 1) ** 2
    return sum

def reduce_method(num):
    return reduce(lambda x, y: x + y ** 2, [i + 1 for i in range(num)])

def main():
    if len(sys.argv) != 4:
        sys.exit(0)
    type_of_benchmark = sys.argv[1]
    loops = (int)(sys.argv[2])
    num_of_sum = (int)(sys.argv[3])
    
    start = {
        "loop": "loop_method(" + (str)(num_of_sum) + ")",
        "reduce": "reduce_method(" + (str)(num_of_sum) + ")"
    }
    
    if type_of_benchmark not in start or loops <= 0 or num_of_sum <= 0:
        sys.exit(0)
    
    time = timeit.timeit(start[type_of_benchmark], globals=globals(), number=loops)
    print(time)

if __name__ == '__main__':
    main()
