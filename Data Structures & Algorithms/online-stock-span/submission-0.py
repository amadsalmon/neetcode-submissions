# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)

class StockSpanner:

    def __init__(self):
        self.stack = []
        
    def next(self, price: int) -> int:
        current_count = 1

        while self.stack and self.stack[-1][0] <= price:
            popped_price, popped_count = self.stack.pop()
            current_count += popped_count

        self.stack.append((price, current_count))

        return current_count
        

"""
[] null
[100] 1
[100] 80 : 1
[100 80] 60 : 1
[100 80 60] 70 : 2
[100 80 60 70] 60 : 1
[100 80 60 70 60] 75 : 4
[100 80 60 70 60 75] 85 : 6

## Naive solution
At each new input X, count how many items are <= X, return count+1. O(N^2) time solution.

## Better solution

The prroblem with the previous solution is that we're for each new X we're going over the whole array again. 
We need a solution where we can find out instantly what the answer for "", storing that information somewhere.

It kind of reminds me of the daily temperatures problem which is solved with a monotonic stack. Not sure.
Heap: definitely no.
Array: no.
Binary search tree would allow us to get the answer fast, e.g. we put each number in the BST along with the count info. So each node would answer the question "how many items are less or equal to node.val"? 

Oh but I need the days to be consecutive! That's important, then BST is out.  So I think I have to focus on the monotonic stack approach.

OK so the approach is pretty obvious to me: put on the stack each time (X, count) where X is today's current stock price and 'count' the number answer to the question ""how many consecutive stock prices are less or equal to X" including today. 
Before putting (X,c) on the stack, we keep popping the stack as long as the stack[-1][0] is <= X and add stack[-1][1] to our current count (+ 1 for today's price too). 
That's all! 
"""