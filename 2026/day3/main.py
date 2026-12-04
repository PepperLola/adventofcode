import copy
import itertools
import math
import re
import sys
import time
from collections import Counter, defaultdict, deque

import networkx as nx
import numpy as np
from shapely.geometry import MultiPoint, Point, Polygon
from shapely.strtree import STRtree

from util import format_time, letter_grid, number_grid

# shared variables here
points = {}

# part 1, takes in lines of file
def p1(file, content, lines):
    global points
    grid = letter_grid(lines)
    points = set()
    rows = []

    for i, row in enumerate(grid):
        r = [j for j, c in enumerate(row) if c == '#']
        rows.append(r)
        points.update((x, i) for x in r)

    total = 0

    for row, arr in enumerate(rows):
        for x1, x2 in itertools.combinations(arr, 2):
            dx = x2-x1
            if (x1, row+dx) in points and (x2, row+dx) in points:
                total += 1

    return total

# part 2, takes in lines of file
def p2(file, content, lines):
    global points

    total = 0
    for (x1, y1), (x2, y2) in itertools.combinations(points, 2):
        dx = x2 - x1
        dy = y2 - y1

        if (x2 - dy, y2 + dx) in points and (x1 - dy, y1 + dx) in points:
            total += 1
        if (x2 + dy, y2 - dx) in points and (x1 + dy, y1 - dx) in points:
            total += 1

    return total // 4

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
