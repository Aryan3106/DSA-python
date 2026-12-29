class Node: 
    def __init__(self,value=None):
        self.data = value 
        self.next = None 
        self.prev = None  # three class prev|data|next are created for doubly linkedlist

class doublyLinkedList: 
    def __init__(self , head=None):
        self.head = head 

    def insert_at_end(self,value): 
        temp = Node(value) #creating a new node with the given value
        if (self.head == None): #if head is None then make the new node as head
            self.head = temp
            return 

        t = self.head #pointing at first location
        while(t.next != None): #traversing to the end of the list
            t = t.next 

        t.next = temp #make the current node's next pointer point to the new node
        temp.prev = t #make the new node's prev pointer point to the current node

    def insert_at_beginning(self,value):
        temp = Node(value) #creating a new node with the given value
        if(self.head == None):
            self.head = temp #if head is None then make the new node as head
            return
        temp.next = self.head #make the new node's next pointer point to the current head
        self.head.prev = temp #make the new node as head
        self.head = temp #make the new node as head

    def insert_in_middle(self,value,x): #useful in searching as well as insertion at middle
        t = self.head #pointing at first location
        while(t.next != None): #traversing to the end of the list
            if (t.data == x):
                break
            else: 
                t = t.next #move to the next node
            temp = Node(value)
            temp.next = t.next #make the new node's next pointer point to the next node of the current node
            t.next.prev = temp 
            t.next = temp #make the current node's next pointer point to the new node
            temp.prev = t #make the new node's prev pointer point to the current node

    def deleteDLL(self,value):
        if (self.head == None): 
            print("List is empty") #if head is None then print List is empty
            return 

        t = self.head 
        if(t.data == value): 
            self.head = t.next #make the head point to the next node
            self.head.prev = None #make the new head's prev pointer point to None
            return 
        while (t.next != None):
            if (t.data == value):
                t.prev.next = t.next #make the previous node's next pointer point to the next node of the current node
                t.next.prev = t.prev #make the next node's prev pointer point to the previous node of the current node
                return
            else:
                t = t.next #move to the next node
        if (t.data == value): #if the value to be deleted is at the last node
            t.prev.next = None #make the previous node's next pointer point to None
            

    def printDLL(self): 
        t = self.head
        while(t.next != None): #traversing to the end of the list
            print(t.data , end = " <--> ") #printing the current node data
            t = t.next
        print(t.data) #printing the last node data



obj = doublyLinkedList()
obj.insert_at_end(30)
obj.insert_at_end(40)
obj.insert_at_end(50) 
obj.insert_at_beginning(20)    
obj.insert_in_middle(35,30) #inserting 35 after 30  
obj.deleteDLL(50) #deleting 50 from the list        
obj.printDLL()