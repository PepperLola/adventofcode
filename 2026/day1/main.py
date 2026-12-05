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
counter = None
most_common = []

# part 1, takes in lines of file
def p1(file, content, lines):
    global counter, most_common
    counter = Counter(filter(lambda x: len(x) > 0, lines))
    most_common = counter.most_common()
    return int(np.prod(list(map(lambda x: int(x[0]), most_common[:3]))))

# part 2, takes in lines of file
def p2(file, content, lines):
    global counter
    least_common = most_common[-1:-4:-1]
    return int(np.prod(list(map(lambda x: int(x[0]), least_common))))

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
