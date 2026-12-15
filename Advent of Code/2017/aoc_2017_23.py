import requests
import math
from operator import itemgetter
import numpy as np
from collections import Counter

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2017/Inputs/aoc_2017_23_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.splitlines()

# Part 1

def is_number(val):

    try:
        float(val)
        return True
    except:
        return False

def subtract(x, y):
    value = var_dict[x] - y
    set_val(x, value)

def mult_var(x, y, count):
    count += 1
    value = var_dict[x] * y
    set_val(x, value)
    return count

def jumps(x, y, i):
    if (is_number(x) and x != 0) or (not is_number(x) and var_dict[x] != 0):
        i = (i + y) - 1
    return i

def set_val(x, y):
    var_dict.update({x: y})


def parse(line):
    line = line.split(' ')
    if line[0] == 'set':
        return 'set', line[1], line[2]
    elif line[0] == 'sub':
        return 'sub', line[1], line[2]
    elif line[0] == 'mul':
        return 'mul', line[1], line[2]
    elif line[0] == 'jnz':
        return 'jnz', line[1], line[2]


a, b, c, d, e, f, g, h = 0, 0, 0, 0, 0, 0, 0, 0
var_dict = {'a': a, 'b': b, 'c': c, 'd': d, 'e': e, 'f': f, 'g': g, 'h': h}
i = 0
count = 0
program_length = len(input_text)

while i < program_length:
    line = input_text[i]
    func, x, y = parse(line)

    if is_number(y):
        y = int(y)
    else:
        y = var_dict[y]

    if func == 'set':
        set_val(x, y)
    elif func == 'sub':
        subtract(x, y)
    elif func == 'mul':
        count = mult_var(x, y, count)
    else:
        i = jumps(x, y, i)

    i += 1

print('Part 1 Answer:', count)

# Part 2

count = 0
for num in range(106700,123700 + 1, 17):
  for i in range(2,num):
    if (num % i) == 0:
      count += 1
      break

print('Part 2 Answer:', count)