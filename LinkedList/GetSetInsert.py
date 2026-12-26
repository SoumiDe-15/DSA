class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    # Print linked list
    def print_list(self):
        temp = self.head

        while temp is not None:
            print(temp.value, end=" -> ")
            temp = temp.next

        print("None")

    # Add node at the end
    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.length += 1
        return True

    # Add node at the beginning
    def prepend(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self.length += 1
        return True

    # Get node at a particular index
    def get(self, index):
        if index < 0 or index >= self.length:  #this will check whether value is valid or not like -1 or greater than link
            return None

#         - range(index) generates numbers from 0 to index - 1.
#         - _ is a variable used when we don't need the actual loop value.
#         - The loop runs exactly index times.
#         For example, if index = 3, the loop runs 3 times.

        temp = self.head

        for _ in range(index):  #_ is used 
            temp = temp.next

        return temp

    # SET METHOD
    def set(self, index, value):
        temp = self.get(index)

        if temp is not None:
            temp.value = value
            return True

        return False
#my_linked_list.set(2, 99)

    # Insert node at a particular index
    def insert(self, index, value):

        if index < 0 or index > self.length:
            return False

        if index == 0:
            return self.prepend(value)

        if index == self.length:
            return self.append(value)

        new_node = Node(value)
        temp = self.get(index - 1)

        new_node.next = temp.next
        temp.next = new_node

        self.length += 1

        return True


# Create linked list
my_list = LinkedList(10)

my_list.append(20)
my_list.append(30)
my_list.append(40)

node = my_list.get(2)
print("get output for position 2 :", node.value)

# SET METHOD OUTPUT
# print("\nSET Method:")

# result = my_list.set(2, 100)

# print("Set successful:", result)

# print("Linked List after SET:")
# my_list.print_list()

print("Before insertion:")
my_list.print_list()

# Insert 100 at index 2
my_list.insert(2, 100)

print("After insertion:")
my_list.print_list()

