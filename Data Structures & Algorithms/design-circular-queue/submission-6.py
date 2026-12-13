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
            self.rear.prev = new_node
            self.rear = new_node       
        
        self.utilization += 1
        return True
        
    def deQueue(self) -> bool:
        if self.isEmpty(): return False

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
        return self.front.val if not self.isEmpty() else -1

    def Rear(self) -> int:
        return self.rear.val if not self.isEmpty() else -1

    def isEmpty(self) -> bool:
        return self.utilization == 0
        
    def isFull(self) -> bool:
        return self.utilization >= self.limit
