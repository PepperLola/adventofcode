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
buttons = []

def apply(btn, v):
    if btn == "bksp":
        return v // 10
    elif len(btn) == 2:
        # op
        if btn[0] == "*":
            return v*int(btn[1:])
        elif btn[0] == "/":
            return v//int(btn[1:])
    elif btn == "oct":
        return int(oct(v)[2:], 10)
    elif "->" in btn:
        f, t = btn.split("->")
        return int(str(v).replace(f, t))
    return int(str(v) + btn)

# part 1, takes in lines of file
def p1(file, content, lines):
    global buttons
    s = lines[0].split(" ")
    for btn in s:
        btn = btn[1:len(btn)-1]
        buttons.append(btn)
    res = set()
    for l in [itertools.product(buttons, repeat=1), itertools.product(buttons, repeat=2),itertools.product(buttons, repeat=3)]:
        for btns in l:
            result = 0
            bad = False
            for btn in btns:
                result = apply(btn, result)
            res.add(result)
    return sum(list(map(lambda x: int(x), res)))

# part 2, takes in lines of file
def p2(file, content, lines):
    global buttons
    res = set()
    q = deque([0])
    while q:
        v = q.popleft()
        for b in buttons:
            nv = apply(b, v)
            if nv > 9999:
                nv = 9999
            if nv in res:
                continue
            res.add(nv)
            q.append(nv)
    return sum(res)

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
