import requests
import math


url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2018/Inputs/aoc_2018_5_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.split('\n')

# Part 1

string = input_text[0]

new_string = string

i = 0

matches = False

while True:

    if i < len(new_string) - 1:
        if (new_string[i] != new_string[i + 1]) and (new_string[i] == new_string[i + 1].upper() or new_string[i] == new_string[i + 1].lower()):
            new_string = new_string[:i] + new_string[i + 2:]
            matches = True

    i += 1

    if i == len(new_string) and matches:
        i = 0
        matches = False
    elif i == len(new_string) and not matches:
        break

polymer = len(new_string)

print('Part 1 Answer:', polymer)

# Part 2

new_string = string

char_list = set(new_string.upper())
min_length = math.inf

for char in char_list:
    to_strip = [char, char.lower()]

    new_string = string


    for char in to_strip:
        new_string = new_string.replace(char, '')

    i = 0
    matches = False

    while True:

        if i < len(new_string) - 1:
            if (new_string[i] != new_string[i + 1]) and (new_string[i] == new_string[i + 1].upper() or new_string[i] == new_string[i + 1].lower()):
                new_string = new_string[:i] + new_string[i + 2:]
                matches = True

        i += 1

        if i >= len(new_string) and matches:
            i = 0
            matches = False
        elif i == len(new_string) and not matches:
            break
    if len(new_string) < min_length:
        min_length = len(new_string)

print('Part 2 Answer:', min_length)