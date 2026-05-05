#!/usr/bin/env python3

import sys
import time
import os
import psutil

def read_file_generator(filename):
    with open(filename, 'r') as file:
        for line in file:
            yield line

def get_memory_usage():
    try:
        process = psutil.Process(os.getpid())
        memory_bytes = process.memory_info().peak_wset if hasattr(process.memory_info(), 'peak_wset') else process.memory_info().rss
        return memory_bytes / (1024 ** 3)
    except (ImportError, AttributeError):
        return 0.0

def main():
    if len(sys.argv) != 2:
        sys.exit(1)
    
    filename = sys.argv[1]
    
    start_time = time.time()
    
    lines_gen = read_file_generator(filename)
    
    for _ in lines_gen:
        pass
    
    end_time = time.time()
    
    memory_usage = get_memory_usage()
    
    print(f"Peak Memory Usage = {memory_usage:.3f} GB")
    print(f"User Mode Time + System Mode Time = {end_time - start_time:.2f}s")

if __name__ == '__main__':
    main()