from collections import defaultdict

import requests
from itertools import combinations, chain

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2017/Inputs/aoc_2017_24_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.splitlines()

# Part 1

def gen_bridges(bridge, components):
    bridge = bridge or [(0, 0)]
    cur = bridge[-1][1]
    for b in components[cur]:
        if not ((cur, b) in bridge or (b, cur) in bridge):
            new = bridge+[(cur, b)]
            yield new
            yield from gen_bridges(new, components)

def solve(components):
    mx = []
    for bridge in gen_bridges(None, components):
        mx.append((len(bridge), sum(a+b for a, b in bridge)))
    return mx


components = defaultdict(set)
for line in input_text:
    a, b = [int(x) for x in line.split('/')]
    components[a].add(b)
    components[b].add(a)


solution = solve(components)

max_strength = sorted(solution, key=lambda x: x[1])[-1][1]

print('Part 1 Answer:', max_strength)

# Part 2

max_length = sorted(solution)[-1][1]

print('Part 1 Answer:', max_length)
