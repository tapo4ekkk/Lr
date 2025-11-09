import re

class Node:
    def __init__(self, word):
        self.word = word
        self.count = 1
        self.next = None

class WordList:
    def __init__(self):
        self.head = None

    def add_word(self, word):
        if self.head is None:  # Если список пуст
            self.head = Node(word)
            return

        prev, current = None, self.head
        while current and current.word < word:
            prev, current = current, current.next

        if current and current.word == word:  # Увеличиваем счётчик слова
            current.count += 1
        else:
            new_node = Node(word)
            new_node.next = current
            if prev is None:  # Вставка в начало
                self.head = new_node
            else:  # Вставка в середину или конец
                prev.next = new_node

    def display(self):
        current = self.head
        unique_count = 0
        while current:
            print(f"{current.word}: {current.count}")
            unique_count += 1
            current = current.next
        print(f"Количество различных слов: {unique_count}")


def process_file(filename):
    word_list = WordList()
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            words = re.findall(r'\b\w+\b', line.lower())  # Разделение на слова
            for word in words:
                word_list.add_word(word)
    word_list.display()


# Укажите путь к вашему файлу
filename = "input2.txt"
process_file(filename)