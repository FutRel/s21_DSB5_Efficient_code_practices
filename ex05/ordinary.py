#!/usr/bin/env python3

import sys
import time
import resource

def read_file_to_list(filename):
    with open(filename, 'r') as file:
        return file.readlines()

def main():
    if len(sys.argv) != 2:
        sys.exit(1)
    
    filename = sys.argv[1]
    
    start_time = time.time()
    
    lines = read_file_to_list(filename)
    
    for _ in lines:
        pass
    
    end_time = time.time()
    
    memory_usage = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    
    print(f"Peak Memory Usage = {memory_usage / 1024 / 1024:.3f} GB")
    print(f"User Mode Time + System Mode Time = {end_time - start_time:.2f}s")

if __name__ == '__main__':
    main()