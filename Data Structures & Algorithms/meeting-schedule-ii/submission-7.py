"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        if not intervals:
            return 0
        
        starts, ends = [], []

        for interval in intervals:

            starts.append(interval.start)

            ends.append(interval.end)

        starts.sort()

        ends.sort()

        maxx = 0

        cur = 0

        x = 0

        y = 0

        while x < len(intervals):

            if starts[x] < ends[y]:

                cur+=1

                maxx = max(cur, maxx)

                x+=1

            else:

                cur -= 1

                y+=1

            
        return maxx







