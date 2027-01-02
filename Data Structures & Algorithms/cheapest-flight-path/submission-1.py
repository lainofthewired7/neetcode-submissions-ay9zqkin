class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        stops = [float('inf')] * n

        minHeap = [(0, 0, src)]

        adj = defaultdict(list)

        for u, v, w in flights:
            adj[u].append((w, v))

        while minHeap:
            curCost, flight_count, node = heapq.heappop(minHeap)

            if node == dst:
                return curCost

            stops[node] = flight_count
            
            if flight_count > k:
                continue

            flight_count += 1
            
            for cost, nei in adj[node]:
                if stops[nei] > flight_count:
                    heapq.heappush(minHeap, (curCost+cost, flight_count, nei))

        return -1


                