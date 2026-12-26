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

    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next
    
    def make_empty(self):
        self.head = None
        self.tail = None
        self.length = 0
        
    def append(self, value):
        # Adds a new node to the end of the list.

        # Make the new node from the value.
        new_node = Node(value)

        # An empty list has no tail to link from.
        # The new node becomes both head and tail.
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Link the old last node to the new node.
            self.tail.next = new_node

            # The new node is now the last node.
            self.tail = new_node

        # One more node in the list.
        self.length += 1

    def get(self,index):
        #write condition to check valid value for get
        if index<0 or index >= self.length:
            return None
        #mention initial position of temp
        temp=self.head      #temp points at the same head
        for i in range(index):
            temp = temp.next
        return temp


my_linked_list = LinkedList(10)
my_linked_list.append(20)
my_linked_list.append(30)
my_linked_list.append(40)
Node = my_linked_list.get(2)
print(Node.value)