from utils.file_utils import read_file_as_lines
from utils.number_utils import replace_words_with_digits

# Advent of Code 2023 - Day 1
# Part 1

file = read_file_as_lines("Inputs/Day1.txt")
#file = read_file_as_lines("Inputs/Day1Test_pt1.txt")

sum = 0

for line in file:
    digits_only = ''.join(filter(str.isdigit, line))
    num = int(digits_only[0]+digits_only[-1])
    sum += num

print(f"Part1: {sum}")

# Part 2

#file = read_file_as_lines("Inputs/Day1Test_pt2.txt")

sum = 0

for line in file:
    line_digits = replace_words_with_digits(line)
    digits_only = ''.join(filter(str.isdigit, line_digits))
    num = int(digits_only[0] + digits_only[-1])
    sum += num

print(f"Part2: {sum}")
