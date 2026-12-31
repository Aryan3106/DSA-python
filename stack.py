# stack is based on LIFO - Last In First Out
class stack : 
    def __init__(self): 
        self.s = []

    def length(self): 
        return len(self.s)

    def push(self,value): 
        self.s.insert(0,value) #insert element 

    def peek(self): # to view element 
        if(len(self.s) == 0): 
            raise Exception("Stack is empty")
        else: 
            return self.s[0]

    def pop(self,):
        if(len(self.s) == 0): 
            raise Exception("Stack is empty")
        else: 
            return self.s.pop(0)

obj = stack()
obj.push(10)
obj.push(20)
obj.push(30)
print(obj.peek())
print(obj.pop())
print(obj.pop())
print(obj.pop())