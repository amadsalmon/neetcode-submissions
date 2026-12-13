class Node:
    def __init__(self, val: int, prev: Optional[Node] = None):
        self.val = val
        self.prev = prev

class MyCircularQueue:

    def __init__(self, k: int):
        self.limit = k
        self.utilization: int = 0
        self.front: Optional[Node] = None
        self.rear: Optional[Node] = None

    def enQueue(self, value: int) -> bool:
        if self.isFull(): return False

        new_node = Node(value, self.front)
        
        if self.isEmpty():
            self.front = new_node
            self.rear = new_node
            new_node.prev = new_node
        else:
            self.rear.prev = new_node  # Old rear points to the person behind it
            self.rear = new_node       # Update rear to the new node
        
        self.utilization += 1
        return True
        
    def deQueue(self) -> bool:
        if self.utilization == 0: return False


        self.utilization -= 1

        if self.isEmpty():
            self.front = None
            self.rear = None
        else:
            # Remove node at front of queue
            self.front = self.front.prev
            self.rear.prev = self.front

        return True  

    def Front(self) -> int:
        if self.utilization == 0: return -1
        return self.front.val

    def Rear(self) -> int:
        if self.utilization == 0: return -1
        return self.rear.val

    def isEmpty(self) -> bool:
        return self.utilization == 0
        
    def isFull(self) -> bool:
        return self.utilization >= self.limit
        

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()