import requests
import numpy as np
from collections import Counter

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2017/Inputs/aoc_2017_21_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.splitlines()

# Part 1

def new_coords(before, n, row, col, flip, rev_row, rev_col):
    if rev_row:
        row = n - 1 - row
    if rev_col:
        col = n - 1 - col
    if flip:
        row, col = col, row
    return before[row][col]

def from_block(r,c):
    r0, r1 = int(r/(block_size+1)), int(r%(block_size+1))
    c0, c1 = int(c/(block_size+1)), int(c%(block_size+1))
    return new_blocks[r0][c0][r1][c1]


steps = 5
start = [list('.#.'), list('..#'), list('###')]


rules = {}
for line in input_text:
    before, after = line.split(' => ')
    before = tuple([tuple(s) for s in before.strip().split('/')])
    after = tuple([tuple(s) for s in after.strip().split('/')])

    size = len(before)

    for flip in [True, False]:
        for rev_row in [True, False]:
            for rev_col in [True, False]:
                before_iter = tuple([tuple(new_coords(before, size, row, col, flip, rev_row, rev_col) for col in range(size)) for row in range(size)])
                rules[before_iter] = after

count = 0

for iter in range(steps + 1):
    size = int(len(start))

    count = 0

    for row in range(size):
        for col in range(size):
            if start[row][col] == '#':
                count += 1

    if size % 2 == 0:
        block_size = 2
    else:
        block_size = 3

    assert size % block_size == 0

    new_blocks = []
    divs = int(size / block_size)
    for row in range(divs):
        block_row = []
        for col in range(divs):
            block_in = tuple([tuple([start[row*block_size+rr][col*block_size+cc] for cc in range(block_size)]) for rr in range(block_size)])
            block_row.append(rules[block_in])
        new_blocks.append(block_row)
    new_size = int(size / block_size*(block_size + 1))

    new_pattern = [[from_block(row, col) for col in range(new_size)] for row in range(new_size)]
    start = new_pattern

print('Part 1 Answer:', count)

# Part 2

steps = 18
start = [list('.#.'), list('..#'), list('###')]


rules = {}
for line in input_text:
    before, after = line.split(' => ')
    before = tuple([tuple(s) for s in before.strip().split('/')])
    after = tuple([tuple(s) for s in after.strip().split('/')])

    size = len(before)

    for flip in [True, False]:
        for rev_row in [True, False]:
            for rev_col in [True, False]:
                before_iter = tuple([tuple(new_coords(before, size, row, col, flip, rev_row, rev_col) for col in range(size)) for row in range(size)])
                rules[before_iter] = after

count = 0

for iter in range(steps + 1):
    size = int(len(start))

    count = 0

    for row in range(size):
        for col in range(size):
            if start[row][col] == '#':
                count += 1

    if size % 2 == 0:
        block_size = 2
    else:
        block_size = 3

    assert size % block_size == 0

    new_blocks = []
    divs = int(size / block_size)
    for row in range(divs):
        block_row = []
        for col in range(divs):
            block_in = tuple([tuple([start[row*block_size+rr][col*block_size+cc] for cc in range(block_size)]) for rr in range(block_size)])
            block_row.append(rules[block_in])
        new_blocks.append(block_row)
    new_size = int(size / block_size*(block_size + 1))

    new_pattern = [[from_block(row, col) for col in range(new_size)] for row in range(new_size)]
    start = new_pattern

print('Part 2 Answer:', count)