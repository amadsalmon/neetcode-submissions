import heapq

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        maxheap = [(abs(x-n), i) for i, n in enumerate(arr)]  # abs diff first, index second to allow sorting respecting the 'closer' definition 
        heapq.heapify_max(maxheap)
        
        while len(maxheap) > k:
            heapq.heappop_max(maxheap)

        return sorted([arr[i] for _, i in maxheap])
