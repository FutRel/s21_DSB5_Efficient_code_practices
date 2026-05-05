#!/usr/bin/env python3

import sys
import timeit

def loop_method():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
          'anna@live.com', 'philipp@gmail.com'] * 5
    result = []
    for email in emails:
        if '@gmail.com' in email:
            result.append(email)

def comprehension_method():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
          'anna@live.com', 'philipp@gmail.com'] * 5
    [email for email in emails if '@gmail.com' in email]
    
def map_method():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
          'anna@live.com', 'philipp@gmail.com'] * 5
    map(lambda l: l if '@gmail.com' in l else None, emails)

def filter_method():
    emails = ['john@gmail.com', 'james@gmail.com', 'alice@yahoo.com', 
          'anna@live.com', 'philipp@gmail.com'] * 5
    filter(lambda l: l if '@gmail.com' in l else None, emails)

def main():
    if len(sys.argv) != 3:
        sys.exit(0)
    type_of_benchmark = sys.argv[1]
    loops = (int)(sys.argv[2])
    
    start = {
        "loop": "loop_method()",
        "list_comprehension": "comprehension_method()",
        "map": "map_method()",
        "filter": "filter_method()"
    }
    
    if type_of_benchmark not in start or loops <= 0:
        sys.exit(0)
    
    time = timeit.timeit(start[type_of_benchmark], globals=globals(), number=loops)
    print(time)

if __name__ == '__main__':
    main()
