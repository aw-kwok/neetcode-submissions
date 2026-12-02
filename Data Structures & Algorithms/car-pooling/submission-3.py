class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda x: (x[1], x[2]))
        heap = [] # idx, passengers
        pos = 0
        passengers = 0
        for t in trips:
            while heap and t[1] >= heap[0][0]:
                _, dropoff = heapq.heappop(heap)
                passengers -= dropoff
            
            passengers += t[0]

            if passengers > capacity:
                return False
            
            heapq.heappush(heap, (t[2], t[0]))

        return True