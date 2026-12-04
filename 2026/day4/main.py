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

# shared variables here
def test_sub(sub_len, line):
    sub = list(line[:sub_len])
    for i, c in enumerate(line):
        if sub[i % len(sub)] == "?":
            sub[i % len(sub)] = c
        if c != "?" and sub[i % len(sub)] != c:
            return False
    return True

# part 1, takes in lines of file
def p1(file, content, lines):
    total = 0
    for line in lines:
        for i in range(1, len(line)+1):
            if test_sub(i, line):
                total += i
                break
    return total

# part 2, takes in lines of file
def p2(file, content, lines):
    line = "".join(lines)
    for i in range(1, len(line)+1):
        if test_sub(i, line):
            return i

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
