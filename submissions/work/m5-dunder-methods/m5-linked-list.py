
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Add a node at the end
    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node

    # Count the nodes
    def __len__(self):
        count = 0
        current = self.head

        while current is not None:
            count += 1
            current = current.next

        return count

    # Iterate through values
    def __iter__(self):
        current = self.head

        while current is not None:
            yield current.value
            current = current.next

    # Check whether a value exists
    def __contains__(self, value):
        for v in self:
            if v == value:
                return True
        return False

    # Display the linked list
    def __repr__(self):
        values = [str(v) for v in self]

        if not values:
            return "empty"

        return " -> ".join(values)


lst = LinkedList()

print(lst)

for v in [1, 2, 3]:
    lst.append(v)

print(lst)
print(len(lst), 2 in lst, 9 in lst)
print([v * 10 for v in lst])
