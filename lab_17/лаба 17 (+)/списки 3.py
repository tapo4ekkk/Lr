class Node:
    """Класс для узла односвязного списка"""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Класс для односвязного списка"""

    def __init__(self):
        self.head = None

    def append(self, data):
        """Добавление элемента в конец списка"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def find_min_max(self):
        """Поиск минимального и максимального элементов"""
        if not self.head:
            return None, None  # Пустой список

        min_val = max_val = self.head.data
        current = self.head.next

        while current:
            if current.data < min_val:
                min_val = current.data
            if current.data > max_val:
                max_val = current.data
            current = current.next

        return min_val, max_val

    def display(self):
        """Вывод списка"""
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# Пример использования
ll = LinkedList()
ll.append(5)
ll.append(2)
ll.append(8)
ll.append(1)
ll.append(9)

ll.display()  # Вывод списка

min_val, max_val = ll.find_min_max()
print(f"Минимальное значение: {min_val}")
print(f"Максимальное значение: {max_val}")
