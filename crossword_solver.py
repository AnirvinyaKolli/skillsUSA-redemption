from turtledemo.penrose import start

import numpy as np

#grid = np.array(10,10)

file_path = "input.txt"
class Word:
    def __init__(self):
        self.letters = {}
        self.possible_words = []
        self.final_word_choice = []

    def __repr__(self):
        return str(self.letters)
    def decide_word(self):
        self.final_word_choice = self.possible_words.copy()
        if len(self.final_word_choice) == 1:
            for i in range(0,len(self.letters)):
                self.letters[i].possible_letters = self.final_word_choice[0][i]
            return
        for i in range(0,len(self.letters)):
            letter = self.letters[i]
            if len(self.final_word_choice) == 1:
                for i in range(0, len(self.letters)):
                    self.letters[i].possible_letters = self.final_word_choice[0][i]
                return
            for word in self.possible_words:
                if word[i] in list(letter.possible_letters):
                   pass
                else:
                    if len(self.final_word_choice) <= 0:
                        print("invalid puzzle")
                        return
                    self.final_word_choice.remove(word)


class Letter:
    def __init__(self, position):
        self.position = position
        self.possible_letters = []

    def __repr__(self):
        return f"{self.possible_letters}"

try:
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
except FileNotFoundError:
    print(f"Error: The file '{file_path}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")

content_grid = content.split('\n')

for i in range(0, len(content_grid)-1):
    content_grid[i] = list(content_grid[i])

words = content_grid.pop().split(';')

for i in range(0, len(words)):
    words[i] = list(words[i])

final_words = []

count = 0
for j in range(0, len(content_grid)):
    for i in range(0, len(content_grid[j])):
        cr = content_grid[j]
        count = 0
        initial_i = 0
        viable_words = []
        if cr[i] == "-":
            initial_i = i
            while  i < len(cr) and (cr[i] != '+' and type(cr[i]) != Letter ):
                i = i + 1
                count = count + 1
            if count > 1:
                for item in words:
                    if len(item) == count:
                        viable_words.append(item)

                letter_number = 0
                new_word = Word()
                new_word.possible_words = viable_words
                for k in range(initial_i, initial_i + count):
                    if type(cr[k]) != Letter:
                        cr[k] = Letter([k,j])
                    if len(cr[k].possible_letters) == 0:
                        for item in viable_words:
                            cr[k].possible_letters.append(item[letter_number])
                    else:
                        compare_list = []
                        for item in viable_words:
                            compare_list.append(item[letter_number])
                        cr[k].possible_letters = list(set(compare_list) & set(cr[k].possible_letters))
                    new_word.letters[letter_number] = cr[k]
                    letter_number = letter_number + 1
                final_words.append(new_word)
count = 0

for j in range(0, len(content_grid[0])):
    i = 0
    while i  < len(content_grid):
        cg = content_grid
        count = 0
        initial_i = 0
        viable_words = []
        if cg[i][j] == "-" or type(cg[i][j]) == Letter:
            initial_i = i
            while i < len(cg) and cg[i][j] != '+':
                i = i + 1
                count = count + 1
            if count > 1:
                for item in words:
                    if len(item) == count:
                        viable_words.append(item.copy())
                letter_number = 0
                new_word = Word()
                new_word.possible_words = viable_words
                for k in range(initial_i, initial_i + count):
                    if type(cg[k][j]) != Letter:
                        cg[k][j] = Letter([j,k])
                    if len(cg[k][j].possible_letters) == 0:
                        for item in viable_words:
                            cg[k][j].possible_letters.append(item[letter_number])
                    else:
                        compare_list = []
                        for item in viable_words:
                            compare_list.append(item[letter_number])
                        cg[k][j].possible_letters = list(set(compare_list) & set(cg[k][j].possible_letters))
                    new_word.letters[letter_number] = (cg[k][j])
                    letter_number = letter_number + 1
                final_words.append(new_word)
        i = i + 1
count = 0

for final_word in final_words:
    final_word.decide_word()


for item in content_grid:
    print(item)
