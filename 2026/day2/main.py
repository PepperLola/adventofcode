import sys
import time
import re
import itertools
from collections import defaultdict, deque, Counter
import math
import copy
import numpy as np
import networkx as nx
from util import format_time, number_grid

double = "roygbvroygbv"

# shared variables here
def dist(f, t):
    i1 = double.find(f)
    i2 = double.find(t, i1+1)
    return i2-i1

# part 1, takes in lines of file
def p1(file, content, lines):
    line = "r" + lines[0]
    total = 0
    for i in range(len(line)-1):
        total += dist(line[i], line[i+1])
    return total

# part 2, takes in lines of file
def p2(file, content, lines):
    line = lines[0]
    counter = Counter(line)

    start = "r"
    total = 0
    while counter:
        d, n = max((dist(start, ch), ch) for ch in counter)

        if counter[n] == 1:
            del counter[n]
        else:
            counter[n] -= 1

        total += d
        start = n
    return total

filename = "input.txt"

if "test" in sys.argv:
    filename = "test.txt"

with open(filename, "r") as f:
    content = f.read()
    lines = content.splitlines()
    t = time.perf_counter_ns()
    a = p1(f, content, lines)
    dur = time.perf_counter_ns() - t

    print("\033[0;33m├ Part 1:\033[22m\033[49m \033[1;93m%s\033[0m \033[3mtook\033[23m \033[3;92m%s\033[0m" % (a, format_time(dur)))

    t = time.perf_counter_ns()
    a = p2(f, content, lines)
    dur = time.perf_counter_ns() - t
    print("\033[0;33m└ Part 2:\033[22m\033[49m \033[1;93m%s\033[0m \033[3mtook\033[23m \033[3;92m%s\033[0m" % (a, format_time(dur)))
