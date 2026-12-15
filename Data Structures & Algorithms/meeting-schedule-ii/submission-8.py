"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        minHeap = []

        ret = 0

        intervals.sort(key= lambda x : x.start)

        for interval in intervals:

            if minHeap and interval.start >= minHeap[0]:

                heapq.heappop(minHeap)

            heapq.heappush(minHeap, interval.end)

            ret = max(ret, len(minHeap))

        return ret




            


        