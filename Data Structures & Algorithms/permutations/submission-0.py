class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        taken = set()
        path = []

        def dfs():
            if len(taken) == len(nums):
                res.append(path[:])
                return
            
            for i, n in enumerate(nums):
                if i in taken:
                    continue
                taken.add(i)
                path.append(n)
                dfs()
    
                taken.remove(i)
                path.pop()

        dfs()
        return res