from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        if len(hand) % groupSize != 0:
            return False
        
        hand.sort()

        counts = Counter(hand)

        def find_first_card_available(from_index: int):
            i = from_index + 1
            while i < len(hand):
                if hand[i] in counts and counts[hand[i]] > 0:
                    return i
                i += 1
                
            return -1
        
        for group in range(len(hand) // groupSize):
            
            first_index = find_first_card_available(-1)
            if first_index == -1: return False
            number = hand[first_index]

            for i in range(groupSize):
                if number in counts and counts[number] > 0:
                    counts[number] -= 1
                else:
                    return False
                number += 1
        
        return True


