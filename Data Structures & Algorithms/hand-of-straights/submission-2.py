from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        
        counts = Counter(hand)

        def find_first_card_available(from_number: int):
            n = from_number
            while n <= 1000:
                if n in counts and counts[n] > 0:
                    return n
                n += 1 
            return -1
        
        first_number = 0
        for group in range(len(hand) // groupSize):
            first_number = find_first_card_available(first_number)
            if first_number == -1: return False
            number = first_number

            for i in range(groupSize):
                if number in counts and counts[number] > 0:
                    counts[number] -= 1
                else:
                    return False
                number += 1
        
        return True
