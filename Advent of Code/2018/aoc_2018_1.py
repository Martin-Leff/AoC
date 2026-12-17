import requests

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2018/Inputs/aoc_2018_1_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.split('\n')

# Part 1

frequency = 0

for change in input_text:
    frequency += int(change)

print('Part 1 Answer:', frequency)


# Part 2

unfound = True

i = 0
frequency = 0
final_frequency = 0
frequency_list = [frequency]

while unfound:
    change = int(input_text[i])
    frequency += change

    if frequency not in frequency_list:
        frequency_list.append(frequency)
    else:
        unfound = False
        final_frequency = frequency

    i += 1

    if i >= len(input_text):
        i = 0

    # print(len(frequency_list), i)

print('Part 2 Answer:', final_frequency)