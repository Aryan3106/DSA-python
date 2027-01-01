#  Queue is based on FIFO - First in First Out 
# we initalize front = rear = -1 
# to insert first element : front = 0 , rear = 0
# insert => rear = rear + 1 (overflow) => in python we use append()
# deletiom => front = front - 1 (underflow) => in python we use pop(0)

class Queue: 
    def __init__(self): 
        self.items = []

    def isEmpty(self): 
        return len(self.items) == 0 

    def insert(self , value):
        self.items.append(value)

    def delete(self): 
        if (self.isEmpty()):
            print("queue is empty")
        else:
            return self.items.pop(0)

q = Queue()
q.insert(10)
q.insert(20)
q.insert(30)

print(q.delete())

