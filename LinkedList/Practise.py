#CReate NOde
class Node:
    def __init__(self,value):
        self.value=value  #constructor
        self.next=None

#CReate Linked List
class LinkedList:
    def __init__(self,value):
        new_Node=Node(value)
        self.head=new_Node
        self.tail=new_Node
        self.length =1
myLinkedList = LinkedList(10)
print(myLinkedList.head.value)

#Print List
def printList(self):
    temp=self.head
    while temp is not None:
        print(temp.value)
        temp=temp.next

#Empty List
def emptyList(self):
    self.head=None
    self.tail=None
    self.length=0


def appendList(self,value):
    new_Node=Node(value)
    if self.head is None:
        self.head=None
        self.tail=None

    else:
        self.tail.next=new_Node
        self.tail=new_Node
    self.lenght+=1
    
    
def pop(self):
    if self.length ==0:
        return None
    #both temp and pre is pointing to head .
    
    temp=self.head
    pre =self.head

    while temp.next:
        pre=temp    #temp is local variable. Not an self created attribute. So we will not use self.temp
        temp=temp.next  #this will go to next node

    self.tail=pre   #here tail becomes the new pre 
    self.tail.next=None     #next points to None
    self.length -=1

    if self.length ==0:
        self.head=None
        self.tail=None
    return temp

def get(self,index):
    if index<0 or index>=self.length :
        return None   #because this condition is invalid

    temp=self.head
    for i in range(self.length):
        temp=temp.next
    return temp




