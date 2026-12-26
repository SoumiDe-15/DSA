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
        
    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        # Removes the last node and returns it.
        # An empty list has no node to remove, so return None.
        if self.length == 0:
            return None

        # temp walks to the last node. pre follows one step behind it.
        # Both start and points to head at head.
        temp = self.head
        pre = self.head

        # Keep going while temp has a node after it.
        # When the loop stops, temp is the last node
        # and pre is the node just before it.
        while(temp.next):      #while temp.next is not None:  both this is same
            pre = temp      #temp is local variable. Not an self created attribute. So we will not use self.temp
            temp = temp.next

        # pre becomes the new tail.
        self.tail = pre

        # Cut the old last node off. The new tail must point to None,
        # or the list would still reach the removed node.
        self.tail.next = None

        # One fewer node in the list.
        self.length -= 1

        # If that was the only node, temp and pre were the same node,
        # and head and tail still point to it. Set both to None,
        # so the list is empty.
        if self.length == 0:
            self.head = None
            self.tail = None

        # Return the removed node (the node, not its value).
        return temp

 


my_linked_list = LinkedList(1)
my_linked_list.append(2)

# (2) Items - Returns 2 Node
print(my_linked_list.pop().value)
# (1) Item -  Returns 1 Node
print(my_linked_list.pop().value)
# (0) Items - Returns None
print(my_linked_list.pop())


"""
    EXPECTED OUTPUT:
    ----------------
    2
    1
    None

"""  