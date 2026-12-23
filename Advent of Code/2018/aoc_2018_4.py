import requests
import re
import math
from datetime import datetime


url = 'https://raw.githubusercontent.com/Martin-Leff/AoC/refs/heads/main/Advent%20of%20Code/2018/Inputs/aoc_2018_4_input.txt'
resp = requests.get(url)
input_text = resp.text
input_text = input_text.split('\n')

# Part 1

# input_text = [
# '[1518-11-01 00:00] Guard #10 begins shift',
# '[1518-11-01 00:05] falls asleep',
# '[1518-11-01 00:25] wakes up',
# '[1518-11-01 00:30] falls asleep',
# '[1518-11-01 00:55] wakes up',
# '[1518-11-01 23:58] Guard #99 begins shift',
# '[1518-11-02 00:40] falls asleep',
# '[1518-11-02 00:50] wakes up',
# '[1518-11-03 00:05] Guard #10 begins shift',
# '[1518-11-03 00:24] falls asleep',
# '[1518-11-03 00:29] wakes up',
# '[1518-11-04 00:02] Guard #99 begins shift',
# '[1518-11-04 00:36] falls asleep',
# '[1518-11-04 00:46] wakes up',
# '[1518-11-05 00:03] Guard #99 begins shift',
# '[1518-11-05 00:45] falls asleep',
# '[1518-11-05 00:55] wakes up'
# ]

def extract_time(log_entry):
    match = re.search(r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}', log_entry)
    return datetime.strptime(match.group(), "%Y-%m-%d %H:%M")

sorted_logs = sorted(input_text, key=extract_time)

guard_list = []

for log in input_text:
    if 'Guard' in log:
        guard_number = int(log.split(' ')[3].strip('#'))
        if guard_number not in guard_list:
            guard_list.append(guard_number)


tracking = False
asleep = False

guard_total = {}

for guard in guard_list:
    start_asleep = ''
    for log in sorted_logs:
        if '#' + str(guard) in log:
            tracking = True
        elif '#'in log:
            tracking = False
        if tracking and ('asleep' in log):
            start_asleep = extract_time(log)
        elif tracking and ('wakes' in log):
            stop_asleep = extract_time(log)
            sleep_time = int((stop_asleep - start_asleep).total_seconds() / 60)
            if guard in guard_total:
                guard_total.update({guard: (sleep_time + guard_total[guard])})
            else:
                guard_total.update({guard: sleep_time})


sleepiest = max(guard_total, key=lambda x: guard_total[x])

minute_count = {}

start_asleep = ''
stop_asleep = ''

for log in sorted_logs:
    if '#' + str(sleepiest) in log:
        tracking = True
    elif '#' in log:
        tracking = False
    if tracking and ('asleep' in log):
        start_asleep = extract_time(log)
    elif tracking and ('wakes' in log):
        stop_asleep = extract_time(log)
        for minute in range(int((stop_asleep - start_asleep).total_seconds() / 60)):
            sleep_minute = start_asleep.minute
            iter = sleep_minute + minute
            if iter in minute_count:
                minute_count[iter] += 1
            else:
                minute_count[iter] = 1

sleepiest_min = max(minute_count, key=lambda x: minute_count[x])

total = sleepiest * sleepiest_min

print('Part 1 Answer:', total)


# Part 2

all_minute_count = {}

for guard in guard_list:
    minute_count = {}
    for log in sorted_logs:
        if '#' + str(guard) in log:
            tracking = True
        elif '#' in log:
            tracking = False
        if tracking and ('asleep' in log):
            start_asleep = extract_time(log)
        elif tracking and ('wakes' in log):
            stop_asleep = extract_time(log)
            for minute in range(int((stop_asleep - start_asleep).total_seconds() / 60)):
                sleep_minute = start_asleep.minute
                iter = sleep_minute + minute
                if iter in minute_count:
                    minute_count[iter] += 1
                else:
                    minute_count[iter] = 1
    all_minute_count.update({guard: minute_count})

max_guard = 0
max_min = 0
most_sleepiest_min = ''

for guard in guard_list:
    minute_count = all_minute_count[guard]

    if minute_count:
        sleepiest_min = max(minute_count, key=lambda x: minute_count[x])
        if minute_count[sleepiest_min] > max_min:
            max_min = minute_count[sleepiest_min]
            most_sleepiest_min = sleepiest_min
            max_guard = guard


total = most_sleepiest_min * max_guard

print('Part 2 Answer:', total)