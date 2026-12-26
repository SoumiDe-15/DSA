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

#The purpose of this method is to update the value of an existing node at a particular index.
    def set(self,index,value):
        #call the get method created above
        temp=self.get(index)  #get(index) searches for the node at the given index.
            #For example, if index = 2, it returns the node at index 2.
        
        if temp is not None:
            temp.value=value        #Updates the existing node's value with the new value.
            return True
        return False
    # if cond. Checks whether the node exists.
    # - If temp contains a node, the condition is TRUE.
    # - If temp is None, the condition is FALSE.
    
# for reversal LL, make head and tail interchange ie. make head ==teal and tail == head
    def reverse(self):  #index is not required for this
        temp=self.head
        self.head=self.tail
        self.tail=temp
        after = temp.next
        before=None   #initially there is no node
        for i in range(self.length):
            after=temp.next   ## Save the next node
            temp.next=before    # Reverse the link
            before = temp      # Move before forward
            temp = after      # Move temp forward
            

my_linked_list = LinkedList(10)
my_linked_list.append(20)
my_linked_list.append(30)
my_linked_list.append(40)
Node = my_linked_list.get(2)
print(Node.value)
print(my_linked_list.set(1, 500))  #true
my_linked_list.print_list()
