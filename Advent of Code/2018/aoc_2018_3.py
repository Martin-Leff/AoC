import requests

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2018/Inputs/aoc_2018_3_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.split('\n')

# Part 1

two_count = 0
three_count = 0

for id in input_text:
    two_chars = False
    three_chars = False

    for char in id:
        count = id.count(char)
        if count == 2:
            two_chars = True
        if count == 3:
            three_chars = True

    if two_chars:
        two_count += 1
    if three_chars:
        three_count += 1

total = two_count * three_count

print('Part 1 Answer:', total)

# Part 2

potential_string = ''

for id_1 in input_text:
    for id_2 in input_text:

        one_miss = False
        two_miss = False
        split_point = ''

        for i in range(len(id_1)):
            char_1 = id_1[i]
            char_2 = id_2[i]
            if char_1 != char_2 and not one_miss:
                split_point = i
                one_miss = True

            elif char_1 != char_2 and one_miss:
                two_miss = True

        if one_miss and not two_miss:
            potential_string = id_1[:split_point] + id_1[split_point + 1:]
            break

print('Part 2 Answer:', potential_string)