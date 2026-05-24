class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def insertion_sort(self):
        if not self.head or not self.head.next:
            return

        sorted_head = None
        current = self.head

        while current:
            next_node = current.next

            if sorted_head is None or current.data < sorted_head.data:
                current.next = sorted_head
                sorted_head = current
            else:
                search = sorted_head
                while search.next and search.next.data < current.data:
                    search = search.next

                current.next = search.next
                search.next = current

            current = next_node

        self.head = sorted_head

    @staticmethod
    def merge_sorted_lists(list1, list2):
        merged_list = LinkedList()

        current1 = list1.head
        current2 = list2.head

        while current1 and current2:
            if current1.data <= current2.data:
                merged_list.insert_at_end(current1.data)
                current1 = current1.next
            else:
                merged_list.insert_at_end(current2.data)
                current2 = current2.next

        while current1:
            merged_list.insert_at_end(current1.data)
            current1 = current1.next

        while current2:
            merged_list.insert_at_end(current2.data)
            current2 = current2.next

        return merged_list


if __name__ == '__main__':

    print("=" * 60)
    print("ПОВНЕ ТЕСТУВАННЯ ВСІХ ФУНКЦІЙ")
    print("=" * 60)

    print("\n1. ТЕСТ РЕВЕРСУВАННЯ:")
    ll1 = LinkedList()
    for num in [1, 2, 3]:
        ll1.insert_at_end(num)

    print("   Початковий:", ll1.display())
    ll1.reverse()
    print("   Після reverse:", ll1.display())

    print("\n2. ТЕСТ СОРТУВАННЯ:")
    ll2 = LinkedList()
    for num in [4, 2, 1, 3]:
        ll2.insert_at_end(num)

    print("   До сортування:", ll2.display())
    ll2.insertion_sort()
    print("   Після сортування:", ll2.display())

    print("\n3. ТЕСТ ОБ'ЄДНАННЯ:")
    list_a = LinkedList()
    list_b = LinkedList()

    for num in [1, 3, 5]:
        list_a.insert_at_end(num)

    for num in [2, 4, 6]:
        list_b.insert_at_end(num)

    print("   Список A:", list_a.display())
    print("   Список B:", list_b.display())

    merged = LinkedList.merge_sorted_lists(list_a, list_b)
    print("   Об'єднаний:", merged.display())

    print("\n4. ТЕСТ КРАЙОВИХ ВИПАДКІВ:")

    empty_list = LinkedList()

    print("   Об'єднання з пустим списком:")
    result1 = LinkedList.merge_sorted_lists(list_a, empty_list)
    print("   Результат:", result1.display())

    list_c = LinkedList()
    list_d = LinkedList()

    for num in [1, 2, 3]:
        list_c.insert_at_end(num)
    for num in [1, 2, 3]:
        list_d.insert_at_end(num)

    print("   Об'єднання з однаковими елементами:")
    result2 = LinkedList.merge_sorted_lists(list_c, list_d)
    print("   Результат:", result2.display())