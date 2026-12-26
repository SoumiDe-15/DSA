#this is how pointers works

num1=11
num2=num1
print(id(num1))
print(id(num2))

print(num1)
print(num2)
num2=22
print(num2)

print("num2 id value is", id(num2))


dict1={'value':11}
dict2=dict1
print("before value is updated")
print("dict1 =", dict1)
print("dict2 =", dict2)

print("points to", id(dict1))
print("points to", id(dict2))

head={"value":11,
      "next":{
          "value":3,
          "next":{
              "value":23,
              "next":{
                  "value":7,
                  "next":None
                  
                    }
              }
        }
    }

print(head['next']['next']['value'])

#this will only run with a linked list
#print(my_linked_list.head.next.next.value)
#for dictionary format is little different