import requests

url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2018/Inputs/aoc_2018_2_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.split('\n')

# Part 1

print('Part 2 Answer:', input_text)