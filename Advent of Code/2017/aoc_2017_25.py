from collections import defaultdict

import requests
from itertools import combinations, chain

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2017/Inputs/aoc_2017_25_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.splitlines()

# Part 1

def rules(state, position):
    new_state = state
    if state == 'A':
        if cursor_dict[position] == 0:
            cursor_dict.update({position: 1})
            position += 1
            new_state = 'B'
        elif cursor_dict[position] == 1:
            cursor_dict.update({position: 0})
            position -= 1
            new_state = 'F'
    elif state == 'B':
        if cursor_dict[position] == 0:
            cursor_dict.update({position: 0})
            position += 1
            new_state = 'C'
        elif cursor_dict[position] == 1:
            cursor_dict.update({position: 0})
            position += 1
            new_state = 'D'
    elif state == 'C':
        if cursor_dict[position] == 0:
            cursor_dict.update({position: 1})
            position -= 1
            new_state = 'D'
        elif cursor_dict[position] == 1:
            cursor_dict.update({position: 1})
            position += 1
            new_state = 'E'
    elif state == 'D':
        if cursor_dict[position] == 0:
            cursor_dict.update({position: 0})
            position -= 1
            new_state = 'E'
        elif cursor_dict[position] == 1:
            cursor_dict.update({position: 0})
            position -= 1
            new_state = 'D'
    elif state == 'E':
        if cursor_dict[position] == 0:
            cursor_dict.update({position: 0})
            position += 1
            new_state = 'A'
        elif cursor_dict[position] == 1:
            cursor_dict.update({position: 1})
            position += 1
            new_state = 'C'
    elif state == 'F':
        if cursor_dict[position] == 0:
            cursor_dict.update({position: 1})
            position -= 1
            new_state = 'A'
        elif cursor_dict[position] == 1:
            cursor_dict.update({position: 1})
            position += 1
            new_state = 'A'

    return new_state, position

steps = 12994925
position = 0
state = 'A'
cursor_dict = {0: 0}

new_state, new_position = state, position

for _ in range(steps):

    if new_position not in cursor_dict:
        cursor_dict.update({new_position: 0})

    new_state, new_position = rules(new_state, new_position)

total = sum(cursor_dict.values())

print('Part 1 Answer:', total)
