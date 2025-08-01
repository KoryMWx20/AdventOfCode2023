import re

words_to_digits = {
        "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
        "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9"
    }

def replace_words_with_digits(s):
    pattern = re.compile('|'.join(words_to_digits.keys()))
    i = 0
    result = ""
    while i < len(s):
        match = None
        for word in words_to_digits:
            if s.startswith(word, i):
                match = word
                break
        if match:
            result += words_to_digits[match]
            i += len(match)
        else:
            result += s[i]
            i += 1
    return result