class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        drawer = {5: 0, 10: 0, 20: 0}

        for bill in bills:
            drawer[bill] += 1

            if bill == 20:
                # Figure out how to return 15: (5 + 5 + 5) or (10 + 5)
                if drawer[10] >= 1 and drawer[5] >= 1:
                    drawer[10] -= 1
                    drawer[5] -= 1
                elif drawer[5] >= 3:
                    drawer[5] -= 3
                else:
                    return False
            elif bill == 10:
                # Return 5
                if drawer[5] >= 1:
                    drawer[5] -= 1
                else:
                    return False

            
        return True
