class Node:
    def __init__(self, value):
        self.value=value
        self.next=None
        #                ✏️  WRITE YOUR CODE HERE ✏️
        # +=========================================================+
        # | Description:                                            |
        # | - Store value, and set next to None.                    |
        # |                                                         |
        # | Steps:                                                  |
        # | 1. Replace "pass" with your code.                       |
        # | 2. Keep your code indented under the def line.          |
        # | 3. Run the file and compare your output to              |
        # |    EXPECTED OUTPUT at the bottom of the file.           |
        # +=========================================================+
        pass


class LinkedList:
    def __init__(self, value):
        new_node=Node(value)
        
        self.head=new_node
        self.tail=new_node
        self.length=1 
        
        #                ✏️  WRITE YOUR CODE HERE ✏️
        # +=========================================================+
        # | Description:                                            |
        # | - Make a Node from value, point head and tail to that   |
        # |   same node, and set length to 1.                       |
        # |                                                         |
        # | Steps:                                                  |
        # | 1. Replace "pass" with your code.                       |
        # | 2. Keep your code indented under the def line.          |
        # | 3. Run the file and compare your output to              |
        # |    EXPECTED OUTPUT at the bottom of the file.           |
        # +=========================================================+
        pass



my_linked_list = LinkedList(4)

print('Head:', my_linked_list.head.value)
print('Tail:', my_linked_list.tail.value)
print('Length:', my_linked_list.length)
print('Head and tail are the same node:', my_linked_list.head is my_linked_list.tail)



"""
    EXPECTED OUTPUT:
    ----------------
    Head: 4
    Tail: 4
    Length: 1
    Head and tail are the same node: True

"""
