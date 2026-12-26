# creating a new node
class Node:
    def __init__(self,value):
        self.value=value
        self.next=None


class LinkedList:
    def __init__(self,value):
        new_Node=Node(value)   #going to call the node class and pass the value here
        self.head= new_Node
        self.tail= new_Node
        self.length =1
        
my_linked_list = LinkedList(4)
print(my_linked_list.head.value)

#output 4
#But creating new_Node first makes the code easier to read and understand.

# explanation from 9 to 12 line
# new_Node = Node(10)
# self.head = new_Node
# self.tail = new_Node