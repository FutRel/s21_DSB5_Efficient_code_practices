#!/usr/bin/env python3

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

def main():
    loop_time = timeit.timeit('loop_method()', globals=globals(), number=90000000)
    comp_time = timeit.timeit('comprehension_method()', globals=globals(), number=90000000)
    map_time = timeit.timeit('map_method()', globals=globals(), number=90000000)
    
    if comp_time <= loop_time and comp_time <= map_time:
        print("It is better to use a list comprehension")
    elif loop_time <= comp_time and loop_time <= map_time:
        print("It is better to use a loop")
    else:
        print("It is better to use a map")
    time = [loop_time, comp_time, map_time]
    time.sort()
    print(f"{time[0]} vs {time[1]} vs {time[2]}")


if __name__ == '__main__':
    main()
