import requests
import math
from operator import itemgetter
import numpy as np
from collections import Counter

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2017/Inputs/aoc_2017_22_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.splitlines()

# Part 1

def flip(coord, map, count):
    if map[coord] == '#':
        map.update({coord: '.'})
    else:
        map.update({coord: '#'})
        count += 1
    return count

def turn(coord, map, direct):
    if map[coord] == '#':
        direct = rotate_r(direct)
    else:
        direct = rotate_l(direct)
    return direct

def rotate_r(direct):
    if direct == 'N':
        return 'E'
    elif direct == 'E':
        return 'S'
    elif direct == 'S':
        return 'W'
    else:
        return 'N'

def rotate_l(direct):
    if direct == 'N':
        return 'W'
    elif direct == 'W':
        return 'S'
    elif direct == 'S':
        return 'E'
    else:
        return 'N'

def forward_step(x_coord, y_coord, direct, map):
    if direct == 'N':
        y_coord += 1
    elif direct == 'W':
        x_coord -= 1
    elif direct == 'S':
        y_coord -= 1
    else:
        x_coord += 1

    if (x_coord, y_coord) not in map:
        map.update({(x_coord, y_coord): '.'})

    return x_coord, y_coord

def pretty_print(map):
    rows = {}
    x_min = math.inf
    y_min = math.inf
    x_max = -1 * math.inf
    y_max = -1 * math.inf
    for coord in map:
        char = map[coord]
        x = coord[0]
        y = coord[1]

        if x > x_max:
            x_max = x
        if x < x_min:
            x_min = x

        if y > y_max:
            y_max = y
        if y < y_min:
            y_min = y

        if y not in rows:
            rows.update({y: [{x: char}]})
        else:
            x_list = rows[y]
            x_list.append({x: char})
            rows.update({y: x_list})

    for y in range(y_max, y_min - 1, -1):
        # print(y)
        for x in range(x_min, x_max + 1):
            if (x, y) in map:
                print(map[(x, y)], end='')
            else:
                print('.', end='')
        print('\n', end='')

    print('\n')


# input_text = ['..#', '#..', '...']

height = len(input_text)
length = len(input_text[0])

height_offset, length_offset = (math.ceil(height / 2), math.ceil(length / 2))

height_offset -= 1
length_offset -= 1

map = {}

for i in range(length):
    for j in range(height):
        char = input_text[j][i]

        x = i - length_offset
        y = (-1 * j) + height_offset
        map.update({(x, y): char})

start_coord =  (0, 0)
start_dir = 'N'
iters = 10000
count = 0

coord = start_coord
direct = start_dir

for step in range(iters):
    direct = turn(coord, map, direct)
    count = flip(coord, map, count)
    coord = forward_step(coord[0], coord[1], direct, map)

print('Part 1 Answer:', count)

# Part 2

def flip2(coord, map, count):
    if map[coord] == '.':
        map.update({coord: 'W'})
    elif map[coord] == 'W':
        map.update({coord: '#'})
        count += 1
    elif map[coord] == '#':
        map.update({coord: 'F'})
    else:
        map.update({coord: '.'})
    return count

def turn2(coord, map, direct):
    if map[coord] == '.':
        direct = rotate_l(direct)
    elif map[coord] == 'W':
        direct = direct
    elif map[coord] == '#':
        direct = rotate_r(direct)
    else:
        direct = rotate_r(rotate_r(direct))
    return direct

map = {}

for i in range(length):
    for j in range(height):
        char = input_text[j][i]

        x = i - length_offset
        y = (-1 * j) + height_offset
        map.update({(x, y): char})

start_coord =  (0, 0)
start_dir = 'N'
iters = 10000000
count = 0

coord = start_coord
direct = start_dir

for step in range(iters):
    direct = turn2(coord, map, direct)
    count = flip2(coord, map, count)
    coord = forward_step(coord[0], coord[1], direct, map)

# pretty_print(map)

print('Part 2 Answer:', count)