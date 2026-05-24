class Node:

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:


    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_to_begin(self, value):

        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1
        return True

    def add_to_end(self, value):

        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return True

    def add_at_position(self, value, position):

        if position < 1 or position > self.size + 1:
            raise IndexError(f"Неверная позиция. Допустимо от 1 до {self.size + 1}")

        if position == 1:
            return self.add_to_begin(value)
        elif position == self.size + 1:
            return self.add_to_end(value)

        new_node = Node(value)
        current = self.head

        for _ in range(position - 1):
            current = current.next

        new_node.prev = current.prev
        new_node.next = current
        current.prev.next = new_node
        current.prev = new_node

        self.size += 1
        return True

    def remove_from_begin(self):

        if self.head is None:
            raise IndexError("Список пуст. Невозможно удалить элемент.")

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None

        self.size -= 1
        return True

    def remove_from_end(self):

        if self.tail is None:
            raise IndexError("Список пуст. Невозможно удалить элемент.")

        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None

        self.size -= 1
        return True

    def remove_at_position(self, position):

        if position < 1 or position > self.size:
            raise IndexError(f"Неверная позиция. Допустимо от 1 до {self.size}")

        if position == 1:
            return self.remove_from_begin()
        elif position == self.size:
            return self.remove_from_end()

        current = self.head
        for _ in range(position - 1):
            current = current.next

        current.prev.next = current.next
        current.next.prev = current.prev

        self.size -= 1
        return True

    def get_list(self):

        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def clear(self):

        self.head = None
        self.tail = None
        self.size = 0
        return True

    def __str__(self):
        if self.size == 0:
            return "Список пуст"

        elements = []
        current = self.head
        index = 1
        while current:
            elements.append(f"{index}. {current.data}")
            current = current.next
            index += 1
        return f"Список ({self.size} элементов):\n" + "\n".join(elements)