from heapq import heapify, heappop, heappush

class Solution:
    """
    Complexity:
        - Time: O(N*log(N)) as we do N times log(N) push+pop operations
        - O(N) in space as we store the N elements in heaps.
    """
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        upcoming_trips = [(start, end, numPassengers) for numPassengers, start, end in trips]
        heapify(upcoming_trips)
        ongoing_trips = []

        current_capacity = capacity
        km = 0
        while upcoming_trips:
            # Which is the next stop? We jump there
            km = min(ongoing_trips[0][0], upcoming_trips[0][0]) if ongoing_trips else upcoming_trips[0][0]
            
            # Offload passengers who finished their ride
            while ongoing_trips and ongoing_trips[0][0] <= km:
                end, start, numPassengers = heappop(ongoing_trips)
                current_capacity += numPassengers

            # Onboard passengers who start their ride
            while upcoming_trips and upcoming_trips[0][0] <= km:
                start, end, numPassengers = heappop(upcoming_trips)
                heappush(ongoing_trips, (end, start, numPassengers))
                current_capacity -= numPassengers
            
            if current_capacity < 0:
                return False 

        return True
        