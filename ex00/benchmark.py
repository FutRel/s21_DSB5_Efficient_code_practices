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

def main():
    loop_time = timeit.timeit('loop_method()', globals=globals(), number=90000000)
    comp_time = timeit.timeit('comprehension_method()', globals=globals(), number=90000000)

    if comp_time <= loop_time:
        print("It is better to use a list comprehension")
    else:
        print("It is better to use a loop")

    print(f"{min(loop_time, comp_time)} vs {max(loop_time, comp_time)}")


if __name__ == '__main__':
    main()
