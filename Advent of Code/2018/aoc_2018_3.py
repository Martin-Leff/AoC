import requests
from numpy import character

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2018/Inputs/aoc_2018_3_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.split('\n')

# Part 1

# input_text = ['#1 @ 1,3: 4x4',
# '#2 @ 3,1: 4x4',
# '#3 @ 5,5: 2x2']

instructions = []
i = 0

for line in input_text:
    i += 1

    test = line.split(' ')

    start_coord = line.split(' ')[2].strip(':')

    x = int(start_coord.split(',')[0])
    y = int(start_coord.split(',')[1])

    dimensions = line.split(' ')[3]

    width = int(dimensions.split('x')[0])
    height = int(dimensions.split('x')[1])

    instructions.append((x,y,width,height, i))

sheet = {}

double = '#'

for instruction in instructions:
    char = instruction[4]
    for x in range(instruction[2]):
        for y in range(instruction[3]):

            start_x = instruction[0]
            start_y = instruction[1]

            if (start_x + x, 1000 - (start_y + y)) not in sheet:
                sheet.update({(start_x + x, 1000 - (start_y + y)): char})
            else:
                sheet.update({(start_x + x, 1000 - (start_y + y)): double})

count = sum(1 for v in sheet.values() if v == double)

print('Part 1 Answer:', count)

# Part 2

safe_id = ''

for instruction in instructions:

    overlap = False

    for x in range(instruction[2]):
        for y in range(instruction[3]):

            start_x = instruction[0]
            start_y = instruction[1]

            if sheet[(start_x + x, 1000 - (start_y + y))] == double:
                overlap = True

    if not overlap:
        safe_id = instruction[4]

print('Part 2 Answer:', safe_id)