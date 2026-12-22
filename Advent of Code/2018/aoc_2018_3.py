import requests

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2018/Inputs/aoc_2018_3_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.split('\n')

# Part 1

instructions = []

for line in input_text:

    test = line.split(' ')

    print(test)

    start_coord = line.split(' ')[2]

    x = int(start_coord.split(',')[0])
    y = int(start_coord.split(',')[1])

    dimensions = line.split(' ')[3]

    width = int(dimensions.split('x')[0])
    height = int(dimensions.split('x')[1])



print('Part 2 Answer:', input_text)