class Node:
    def __init__(self, val: int, prev: Optional[Node] = None, next: Optional[Node] = None):
        self.val = val
        self.prev = prev
        self.next = next

class MyCircularQueue:

    def __init__(self, k: int):
        self.limit = k
        self.utilization: int = 0
        self.front: Optional[Node] = None
        self.rear: Optional[Node] = None

    def enQueue(self, value: int) -> bool:
        if self.utilization >= self.limit: return False

        new_node = Node(value)

        if self.utilization == 0: 
            self.front = new_node
            self.rear = new_node
            self.front.next = self.rear
            self.rear.prev = self.front
        else:
            self.front.next = new_node
            new_node.prev = self.front
            self.rear.prev = new_node
            self.rear = new_node        
        
        self.utilization += 1
        return True
        

    def deQueue(self) -> bool:
        if self.utilization == 0: return False

        # Remove node at front of queue and link next one to rear.
        self.front = self.front.prev
        self.rear.prev = self.front
        self.front.next = self.rear

        self.utilization -= 1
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
        return self.utilization == self.limit
        

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()