# head.info -> gives info of node 
# head.next -> gives next node address
class Node:
    def __init__(self,info,next=None): #__init__ method is used to initialize the data and next pointer of the node
        self.data = info
        self.next = next


class SinglyLinkedList:
    def __init__(self,head=None):
        self.head = head

    def insert_at_end(self,value):
        temp = Node(value) #creating a new node with the given value
        if (self.head != None): #if head is not None then traverse to the end of the list and insert the new node
            t1 = self.head
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp 
        else:
            self.head = temp #if head is None then make the new node as head

    def insert_at_beginning(self,value):
        temp = Node(value)
        temp.next = self.head #make the new node's next pointer point to the current head
        self.head = temp #make the new node as head

    def insert_in_middle(self,value,x): #useful in searching as well as insertion at middle
        temp = Node(value)
        t1 = self.head #pointing at first location

        while(t1.next != None):
            if (t1.data == x):
                temp.next = t1.next #make the new node's next pointer point to the next node of the current node
                t1.next = temp #make the current node's next pointer point to the new node
            t1 = t1.next #move to the next node

    def deleteLL(self,value):
        t1 = self.head
        prev = t1
        if(t1.data == value): #if the value to be deleted is at the head node
            self.head = t1.next #make the head point to the next node
        while(t1.next != None):
            if(t1.data == value):
                prev.next = t1.next
                break
            else:
                prev = t1
                t1 = t1.next
        if(t1.data == value): #if the value to be deleted is at the last node
            prev.next = None #make the previous node's next pointer point to None

    def printLL(self):
        t1 = self.head 
        while (t1.next != None):
            print(t1.data)
            t1 = t1.next
        print(t1.data) #printing the last node data


obj = SinglyLinkedList()
obj.insert_at_end(30)  
obj.insert_at_end(40)
obj.insert_at_end(50)
obj.insert_at_beginning(20)
obj.insert_in_middle(35,30)
obj.deleteLL(35)
obj.printLL()