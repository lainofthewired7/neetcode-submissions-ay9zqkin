import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        dist = [float('inf')] * n
        dist[k-1] = 0
        minHeap = [(0, k)]
        adj = defaultdict(list)
        
        for src, dst, wgt in times:
            adj[src].append((wgt, dst))

        while minHeap:
            curTime, cur = heapq.heappop(minHeap)
            for edgeTime, node in adj[cur]:
                if dist[node-1] > curTime+edgeTime:
                    dist[node-1] = curTime + edgeTime
                    heapq.heappush(minHeap, (curTime+edgeTime, node))


        ret = max(dist)

        return ret if ret != float('inf') else -1
