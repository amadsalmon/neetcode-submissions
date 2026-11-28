from heapq import heapify, heappop, heappush

class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        return self.carPooling_minheaps(trips, capacity)  # O(N * log N) 
        return self.carPooling_linesweep(trips, capacity)  # O(N) 


    """
    Complexity:
        - Time: O(N*log(N)) as we do N times log(N) push+pop operations
        - Space: O(N) as we store the N elements in heaps.
    """
    def carPooling_minheaps(self, trips: List[List[int]], capacity: int) -> bool:
        upcoming_trips = [(start, end, numPassengers) for numPassengers, start, end in trips]
        heapify(upcoming_trips)
        ongoing_trips = []

        current_capacity = capacity
        while upcoming_trips:
            # Which is the next stop? We jump there
            km = min(ongoing_trips[0][0], upcoming_trips[0][0]) if ongoing_trips else upcoming_trips[0][0]
            
            # Offload passengers who finished their ride
            while ongoing_trips and ongoing_trips[0][0] <= km:
                _, _, numPassengers = heappop(ongoing_trips)
                current_capacity += numPassengers

            # Onboard passengers who start their ride
            while upcoming_trips and upcoming_trips[0][0] <= km:
                start, end, numPassengers = heappop(upcoming_trips)
                heappush(ongoing_trips, (end, start, numPassengers))
                current_capacity -= numPassengers
            
            if current_capacity < 0:
                return False 

        return True


    
    """
    Complexity:
        - Time: O(N) 
        - Space: O(N) 
    """
    def carPooling_linesweep(self, trips: List[List[int]], capacity: int) -> bool:
        maxDistance = 0
        for trip in trips:
            maxDistance = max(trip[2], maxDistance) 

        passengerChanges = [0] * maxDistance

        for trip in trips:
            passengerChanges[trip[1]] += trip[0]
            passengerChanges[trip[2]] -= trip[0]

        passengers = 0
        for change in passengerChanges:
            passengers += change
            if passengers >= capacity:
                return False
        
        return True










